# Gemini • Yaokang launch film V3

**Current edit brief** · [Gemini V3.1 handoff](v3.1/README.md) includes the V3 review, priority fixes, ready-to-use captions and a local comparison viewer.

**Use Gemini's editable Hype V2 as the production master.** Duplicate it as V3. Preserve the camera, typography, rosette, phone, pack animation, herb carousel and interface sounds. Borrow Café's shopper question, herb cabinet, real quiz progression, local shop and coupon design. Finish with one memorable action, visiting **yaokanghealth.com/zh**.

**Deliver one 22-second, 1080 × 1920, 30 fps film for Hong Kong mobile viewers.** The timings are editorial recommendations. Keep V2 and the Café originals intact. Work in the existing Hype toolchain. This folder contains edit instructions and data. Gemini's project stays local.

[Timed cues and copy](timeline.json) · [Full review, scores and variants](REVIEW.md) · [Read-only preflight](preflight.py)

## Start here

For a fresh checkout, run the commands below outside your Hype project. If you already have this branch, fast-forward it and open `launch-video/gemini-v3/`.

```sh
git clone --single-branch --branch launch-video https://github.com/noobmaster29/yaokang-website-assets.git
cd yaokang-website-assets/launch-video/gemini-v3
```

1. In the separate Hype workspace, find the project that produced `yaokang_v2_launch_hype_9x16.mp4` and create a working copy. Check for missing fonts, pack cutouts, nested scenes, phone masks and audio before editing. If only the MP4 is available, prepare the source map and request the editable project before rendering.
2. Use the [Café source directory](../source/v/a) alongside the [full portrait reference](../launch-vertical-B-cafe.mp4). The [source notes](../source/README.md) cover Claude's render. Skip the preview MP4 in the final composition. Take original image files and rebuild the moves with Hype's layers.
3. Run the checks with Python 3.9+ from this folder. Replace `/path/to/Hype-V3` with the directory of the editable copy. The first two commands check timing and text. The third also checks the images.

```sh
python preflight.py
python preflight.py --evergreen
python preflight.py --assets
python preflight.py --hype "/path/to/Hype-V3"
python preflight.py --hype "/path/to/Hype-V3" --json
```

The last command writes a resolved edit plan to standard output. Use it as data for your scene definitions. If your renderer has its own structure, translate the cues and frame indices into that structure. Keep the machine-specific result local. Add `--cafe "/path/to/a"` if the 24 Café images are elsewhere. Add `--evergreen` for the alternate copy and cues. The checks cover continuous timing, tap and pack sync, required offer text, image headers, quiz screen sizes and the existence of a nonempty Hype directory. Inspect editable layers and picture content separately.

Implement the table below, using [timeline.json](timeline.json) for exact copy, cues and file IDs. Treat `zh` entries as lines. Use `en_alt` for alternate captions or an English version. Keep the Cantonese headline prominent. Export a review copy first and run the release checks below.

## Cut list

Times start at zero. End frames are exclusive. For example, the closing card is on screen from frame 540 through 659.

| Seconds | Frames | V3 picture and copy |
|---|---:|---|
| 0–2 | 0–60 | **咁多藥材，點揀好？** Start fully lit with both lines already visible. Cut rose → chrysanthemum → snow fungus → red dates every 15 frames. Keep the question still. |
| 2–3.5 | 60–105 | **成個藥材櫃，放入你手機。** Pull the last macro back into the middle drawer. Reveal a 3 × 5 cabinet, then mask it into Hype's phone. Keep the text above its top edge. |
| 3.5–5.5 | 105–165 | **耀康全新官網，正式上線！** Match the phone position. Reveal Hype's rosette and the new everyday homepage. Use a small push toward the quiz entry. |
| 5.5–9 | 165–270 | **3 下點選，20 秒搵到啱你嘅茶** Show the actual taps at 180, 198 and 216. Hold the recommended set and HK$180 from 225 to 269. |
| 9–12 | 270–360 | **自由配搭 4 包，自動享 9 折** Clear the set first. Place packs at 279, 294, 309 and 324. Show 1/4 → 4/4. Reveal the savings once at 330. |
| 12–14 | 360–420 | **25 款本草，逐味睇清楚** Hype's cards. Centre 菊花 for one second, then 玫瑰花. Keep the surrounding cards quiet. |
| 14–16 | 420–480 | **香港順豐直送｜元朗門市免費自取** Use Café's real Yuen Long shelves, lift the midtones and move slowly. |
| 16–18 | 480–540 | **40 包養生茶，首單 HK$150** Return to the same curated set. Show HK$180 at 480, WELCOME30 and −HK$30 at 495, HK$150 at 504. Hold the result. |
| 18–22 | 540–660 | **首次網購，滿 HK$180 即減 HK$30** Show the code, address and exclusions together, fully visible for all 120 frames. |

## Reuse the right assets

The 24 required photos and screen captures match [Café commit aceb88e](https://github.com/noobmaster29/yaokang-website-assets/commit/aceb88e4597b6c23d9782782f32d3524ed3ac474). The source folder is `launch-video/source/v/a/`. Use [film.html](../source/v/film.html) as the motion reference for `#cab`, `#clip`, `#ph` and `const taps`. The [capture script](../source/cap2.mjs) records the quiz sequence. Neither script needs to run to use these images.

| Operation | Source within the Café image directory | How to integrate |
|---|---|---|
| Opening | `m_rose.jpg`, `m_chrys.jpg`, `m_snow.jpg`, `m_reddate.jpg` | Portrait photos. Reuse the red-date crop in the centre of the cabinet for continuity. |
| Cabinet | The 14 `h_*.jpg` files listed under `cafe_files.drawers` | Fill row by row, skipping the centre. Animate scale and clipping in the Hype scene. No repeated tiles or full-frame flash. |
| Phone | `w_home.jpg` | Use the new tea and ginseng photo. Crop out date-sensitive announcements. Keep the quiz entry and hero visible. |
| Quiz | `w_quiz0.png` → `w_quiz1.png` → `w_quiz2.png` → `w_quizres.jpg` | Use three screenshots and the long results page. Start with the result scrolled about 300 CSS px, then frame its card tightly. Reuse this photo at 16 s. |
| Local shop | `m_yl.jpg` | Preserve credible shelf detail. Keep any pickup caption on this shot. `m_tp.jpg` depicts a different site. |

**Quiz registration.** Original screen captures are 1170 × 2400, representing 390 × 800 CSS pixels at 3×. On each corresponding screenshot the target centres are (278, 605) 元氣提神明目 → (195, 404) 熱水快速沖泡 → (195, 586) 平和／唔肯定. Multiply each coordinate by three for original image pixels. Apply the same crop, scale, perspective and phone motion to the taps and the screen. Recheck if the capture changes. Resolve to **元氣提神明目花茶套裝（40包）**. Use the 1170 × 7800 long result to frame the product, name and price. A looping first question won't show what the quiz does.

**Offer continuity.** The DIY box and the curated set are separate shopping routes. End the 4/4 tray before the library. Bring back the quiz image at 16 s. Its four teas are 西洋蔘活力補氣飲、西洋蔘潤喉茶、杞子明目茶、合歡花安睡茶. The box demo has a different mix. Use a price graphic in Hype's type and colours. If a genuine, clean drawer recording is available, a tap on 使用 can replace the discount graphic. Never draw a fictional checkout or relabel the box as the set.

## Picture and sound

- Follow Hype's forest green, cream, gold, rosette, restrained background character and product shadows. Preserve its type family, weight and easing. Keep the original packaging. Retire the recurring feature labels, side pills and duplicate captions.
- Use **one dominant line or action per beat**. Start with a working text area of x 90–900 and y 240–1500 on the 1080 × 1920 master. These are editing guides. Check actual placement overlays. Aim for 80–100 px Chinese headlines, 110–136 px for the code, 54–60 px for the URL and at least 42 px for terms. Fit text by reflowing lines first.
- Hold this entire end card still. Use a small rosette, gold HK$30, one cream coupon with green WELCOME and a contrasting 30, and a clear URL. Keep WELCOME30 as a single string. Set the URL line to fit the guide width, starting at 58 px. No second logo slate.

```text
首次網購，滿 HK$180
即減 HK$30
WELCOME30
即上 yaokanghealth.com/zh
不可與自選養生盒 9 折同用
禮品卡除外
```

- Use one cleared instrumental backing with warm keys and light percussion. Keep Hype's clean clicks on the three answer taps, four softer pack landings, one price accent at 504 and a musical resolution at 540. Let the tail end cleanly by frame 659. No narration in the master.
- The reviewed Café `m_cafe.py` calls `sfx(.6,False)`. Treat `cafe.wav` as a mix with effects timed for a 32-second cut. Obtain a clean music-only source or use Hype's cleared bed. Layering the full Café mix under fresh clicks will double the gestures. Avoid stretching the whole 18-second Hype mix to 22 seconds.

## Release checks

The public Chinese product listing, quiz, box, library and shipping policy were checked on 1 January 2027. The checkout example comes from the 31 December storefront review. Reconfirm launch eligibility before export.

- [ ] **Story.** At 390 × 844, watch muted at normal speed with social interface overlays. Confirm the question on frame zero, the phone by 3.5 s, the real quiz match by 7.5 s and a distinct return to the same set at 16 s. Check frames 59/60, 104/105, 224/225 and 539/540 individually. No flash, incorrect tap, clipped type or placeholder.
- [ ] **Site.** Compare the [homepage](https://yaokanghealth.com/zh), [quiz](https://yaokanghealth.com/zh/pages/wellness-quiz), [box](https://yaokanghealth.com/zh/pages/build-your-box) and [25-herb library](https://yaokanghealth.com/zh/pages/ingredients) to the footage. Crop stale holiday copy. Match all Traditional Chinese labels and product photos. Keep experience claims brand-level. Omit practitioner endorsements, certificates, treatment promises and promotion of 將軍止咳茶.
- [ ] **Price.** Check the [40-bag set](https://yaokanghealth.com/zh/products/daily-focus-vitality-recovery-tea-set) and cart offer. HK$201 is the comparison total. HK$180 is the set price. HK$180 − HK$30 = HK$150 for an eligible first online order using WELCOME30. That is HK$3.75 per bag. Keep the extra arithmetic off the master. Check minimum spend, exclusions and validity. The automatic 4-pack 9 折 cannot stack with the code.
- [ ] **Delivery.** Check the [shipping policy](https://yaokanghealth.com/zh/policies/shipping-policy). Standard Hong Kong SF delivery is free from HK$180 after discounts, otherwise HK$30. The curated set retains free delivery when the shopper taps 使用 for WELCOME30. Avoid a universal HK$150 free-shipping claim. Only show free pickup in Yuen Long. If testing the flow, stop before payment, enter no personal details and clear the test cart.
- [ ] **Fallback.** If eligibility is uncertain, run `python preflight.py --evergreen --json` and use the replacement scenes. Remove promotional text baked into the screenshots, including any struck prices or sale badges. The fallback retains the question, quiz, four-pack interaction, shop and quiz CTA with the same timing.
- [ ] **Finish.** Watch once on a phone speaker. Listen for clean transitions, single clicks, undistorted peaks and a natural ending. Test the actual [landing link](https://yaokanghealth.com/zh). For the launch offer, hold the code and URL together through the final frame and confirm a viewer can repeat the code and its condition after one watch. For evergreen, check that only the quiz invitation and URL remain with the brand.
- [ ] **Return for review.** Supply the editable V3 project in Gemini's workspace, `yaokang_v3_launch_hype_9x16.mp4` (H.264, 1080 × 1920, 30 fps constant, 660 frames, 48 kHz stereo AAC), a phone-sized preview and stills at frames 0, 96, 135, 246, 345, 510 and 600. Include the asset commit, variant and any substitutions. Keep the originals and release files separate.

See [REVIEW.md](REVIEW.md) for the creative trade-offs, both original timecodes, the revised Café spot-check, cutdowns and an A/B plan.
