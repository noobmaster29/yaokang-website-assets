"""Validate the V3 timeline and optionally bind it to local source files. Read only."""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def assemble(plan, evergreen):
    alternate = plan.pop("evergreen")
    fmt = plan["format"]
    require((fmt["fps"], fmt["frames"], fmt["width"], fmt["height"]) ==
            (30, 660, 1080, 1920), "Unexpected master format")
    plan["variant"] = "evergreen" if evergreen else "launch"
    if evergreen:
        plan["instructions"] += " " + alternate["instructions"]
        plan["sound"]["accent"] = alternate["sound_accent"]
    cursor = 0
    files, ids = set(), set()
    for shot in plan["scenes"]:
        key = shot["id"]
        require(key not in ids, "Repeated scene " + key)
        ids.add(key)
        if evergreen and key in alternate["replace"]:
            patch = alternate["replace"][key].copy()
            if "cues_last" in patch:
                shot["cues"][-1]["action"] = patch.pop("cues_last")
            shot.update(patch)
        require(shot["start"] == cursor < shot["end"], "Gap or overlap at " + key)
        require(shot["zh"] and all(shot["zh"]), "Missing copy in " + key)
        cursor = shot["end"]
        prev = shot["start"] - 1
        for cue in shot["cues"]:
            require(prev < cue["f"] < cursor, "Bad cue in " + key)
            prev = cue["f"]
            if "xy" in cue:
                x, y = cue["xy"]
                w, h = plan["quiz"]["source_viewport_css_px"]
                require(0 <= x < w and 0 <= y < h, "Tap outside capture")
        files.update(shot["use"])
    require(cursor == fmt["frames"], "Incorrect run time")
    require(files == set(plan["cafe_files"]), "Unmapped or unused Café asset")
    require(set(alternate["replace"]) <= ids, "Unknown evergreen scene")
    shots = {s["id"]: s for s in plan["scenes"]}
    require(shots["close"]["start"] == 540, "Keep the four-second hold")
    for scene, event, count in [("quiz", "tap", 3), ("box", "pack", 4)]:
        cues = [c["f"] for c in shots[scene]["cues"] if c["action"] == event]
        require(len(cues) == count and cues == plan["sound"][event + "s"],
                "Sound and picture disagree in " + scene)
    copy = json.dumps(plan["scenes"], ensure_ascii=False)
    if evergreen:
        for term in ("HK$", "WELCOME30", "9 折", "10%"):
            require(term not in copy, "Evergreen contains " + term)
    else:
        close = " ".join(shots["close"]["zh"])
        for term in ("HK$180", "HK$30", "WELCOME30", "yaokanghealth.com/zh",
                     "不可與自選養生盒", "禮品卡除外"):
            require(term in close, "Missing term on close " + term)
    return plan


def bind(plan, cafe, hype):
    require(cafe.is_dir(), "Point --cafe at the Café asset directory")
    if hype:
        require(hype.is_dir() and any(hype.iterdir()),
                "Point --hype at your nonempty editable Hype project folder")
    resolved, missing = {}, []
    for key, spec in plan["cafe_files"].items():
        names = spec if isinstance(spec, list) else [spec]
        paths = []
        for name in names:
            path = cafe / name
            if not path.is_file() or path.stat().st_size == 0:
                missing.append(name)
                continue
            with path.open("rb") as f:
                header = f.read(24)
            is_png = name.lower().endswith(".png")
            magic = b"\x89PNG\r\n\x1a\n" if is_png else b"\xff\xd8\xff"
            require(header.startswith(magic), "Check image or LFS pointer " + name)
            if key in ("q1", "q2", "q3") and is_png:
                size = [int.from_bytes(header[i:i+4], "big") for i in (16, 20)]
                require(size == plan["quiz"]["image_px"],
                        "Recheck tap positions for resized " + name)
            paths.append(str(path.resolve()))
        resolved[key] = paths if isinstance(spec, list) else next(iter(paths), None)
    require(not missing, "Missing Café files " + ", ".join(missing))
    plan["cafe_files"] = resolved
    if hype:
        plan["local_hype_folder"] = str(hype.resolve())


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--evergreen", action="store_true", help="Use offer-free edits")
    cli.add_argument("--assets", action="store_true", help="Check the Café images")
    cli.add_argument("--hype", type=Path, help="Local editable project directory")
    cli.add_argument("--cafe", type=Path, help="Directory containing m_rose.jpg")
    cli.add_argument("--json", action="store_true", help="Print resolved plan to stdout")
    args = cli.parse_args()
    source = json.loads((HERE / "timeline.json").read_text(encoding="utf-8"))
    plan = assemble(source, args.evergreen)
    if args.assets or args.hype or args.cafe:
        directory = args.cafe or HERE / source["cafe_relative_dir"]
        bind(plan, directory, args.hype)
    if args.json:
        print(json.dumps(plan, ensure_ascii=True, indent=2))
    else:
        scope = "timeline only"
        if args.assets or args.cafe or args.hype:
            scope = "timeline and Cafe assets"
        if args.hype:
            scope += " and Hype folder"
        print("OK", plan["variant"], len(plan["scenes"]), "scenes, 660 frames,", scope)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        sys.exit("Check failed - " + str(exc))
