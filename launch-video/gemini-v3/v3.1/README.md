# Yaokang launch V3.1 • Gemini implementation handoff

**Lead with the standard V3 Reel.** Make the cabinet headline readable throughout the pullback, fix pickup and shipping copy across all publishing surfaces, and adapt the cleaner static design for the 4:5 feed. Keep the 22-second story and the existing sound design.

[Complete review and copy](REVIEW.md) · [Ready-to-use caption fields](copy.json) · [Local visual comparison](review.html) · [V3 release notes](../release/RENDER_NOTES.md) · [Original cut list](../timeline.json)

## Start here

1. In the assets checkout, switch to `launch-video` and pull with `git pull --ff-only origin launch-video`. For a fresh checkout, run `git clone --single-branch --branch launch-video https://github.com/noobmaster29/yaokang-website-assets.git`. Open `launch-video/gemini-v3/v3.1/README.md`.
2. Use the original [V3 master](../release/yaokang_v3_launch_hype_9x16.mp4) as the visual baseline. Open `review.html` locally after pulling for timestamped playback. The Reel loads from the adjacent release folder. The slide comparison accepts the two sets of five JPGs from the social checkout, selected in two batches. It stores no slides in this repository.
3. Make the production edits in an authorized working copy of [yaokang-social-main](https://github.com/noobmaster29/yaokang-social-main/tree/b1fe231a98b1feb914f55ffa4c9e287cfbcde878). The links below point at the reviewed revision `b1fe231`. Check for later edits before applying the recommendations. Preserve V3 and use a separate V3.1 output directory or working branch. The video builder reads the assets checkout at `out/yaokang-website-assets-repo/launch-video/source/v/a` from the social root. Point that input at your existing checkout if it lives elsewhere.
4. Use [copy.json](copy.json) as source material. Merge only the named fields into existing records. The file contains caption strings, artwork text and a four-field Threads draft. The [detailed review](REVIEW.md) gives the reasons, evidence, and optional alternatives. Return draft exports and the QA results for review. Publishing and scheduler changes are separate decisions.

## P0 • Correct the customer promise before release

| Where to edit in the social project | Required outcome |
|---|---|
| [4:5 generator](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/static-carousels/build_carousels.mjs#L3107), [IG/FB captions](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/caption.md#L14-L40), [Threads draft](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/threads/drafts/th_03_website_v2_launch.json#L7-L11) | Match the 14–16 s video and the [shipping policy](https://yaokanghealth.com/zh/policies/shipping-policy). Use **元朗門市免費自取** and **Free pickup at our Yuen Long shop.** Correct both languages. Keep clinic locations separate from pickup claims. |
| [Offer slide](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/static-carousels/build_carousels.mjs#L3195-L3204), [Threads queue notes](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/threads/queue/threads_queue.json#L27-L31) | State HK$180 **after discounts** for free HK SF delivery and HK$30 below that. Curated sets retain free delivery when shoppers tap 使用 for WELCOME30 in the cart. Remove conflicting seasonal expiry language and the HK$210 shipping shorthand. |
| [Static tracker](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/static-carousels/tracker_data.json#L74-L96), [dashboard generator](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/static-carousels/build_dashboard.mjs) | The tracked campaign is `website-v2-launch-2027`. Its selected files are `slide_1.jpg` through `slide_5.jpg`. Regenerate the actual feed exports, update the tracker notes and refresh cached dashboard content. Verify slide 4 and both captions from the final selection. |
| [Threads queue](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/threads/queue/threads_queue.json#L27-L31), [command center calendar](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/scripts/build_social_command_center.mjs#L1053-L1057) | Two different posts share a slot. Prefer the launch after the checkout checks clear. Flag the other idea for another time in the plan. Confirm the draft mapping without assuming either post has gone live. |

## P1 • Make these edits

### Film

- **Fix 2.5–3.1 s first.** Compare 2.8 s with 3.2 s. In [`#cabHead`](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/scripts/build_launch_hype_v3.mjs#L378-L389) and [the cabinet animation](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/scripts/build_launch_hype_v3.mjs#L1062-L1093), place a feathered forest-green backing behind both headline lines, above the moving drawers. Start it by frame 70. Hold full-opacity, stationary type from frame 74 through 104. Fade the backing as the phone clears the words around frame 93. Preserve the red-date centre and phone landing. No flash. Test frames **75, 84, 90 and 96** at phone size.
- **Preserve the owner's V3 adjustments.** Keep “耀康全新網店，正式上線！”, the live palette and type, one-word Yaokang, crisp dry taps, plain 石斛 and the four-herb showcase with three ticks. The original V3 plan proposed two stops. The delivered [owner adjustments](../release/RENDER_NOTES.md) specify four. Keep the two-stop suggestion as an optional separate experiment.
- Keep the [existing audio design](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/scripts/generate_launch_audio_v3.mjs), including the standard mix. Preserve the quiz, the DIY animation and the later return to the same curated set. Keep the code off the box. Hold the full offer card from frame 540 through 659. The side-by-side comparison and scores are in [REVIEW.md](REVIEW.md).

### Five-slide feed post

Start with the [tracked 4:5 generator](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/static-carousels/build_carousels.mjs#L2848-L3204). Borrow the [3:4 version's composition](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/scripts/build_launch_v3_carousel.mjs). Use `feed_slides` in [copy.json](copy.json). Recompose to **1080 × 1350** and keep the 1080 × 1440 set for comparison.

| Slide | Change |
|---|---|
| 1 | Show the full tea photo inside the phone. One launch line, one swipe cue. Remove the extra red label and duplicate footer. If the offer appears here, include the HK$180 minimum. |
| 2 | Keep question → result. Fix the clipped navigation and button. Use “Find your tea or soup in 3 taps.” |
| 3 | Keep the three teas and one soup. Explain eligibility and non-stacking in the space used for a repeated discount label. |
| 4 | Preserve all four ingredient cards. Use Yuen Long pickup only. Save the red mascot teaser for a later post. |
| 5 | Keep the 40-bag set, HK$180 → HK$150, WELCOME30, exclusions and URL. Use “購物車按「使用」 · TAP APPLY IN CART”. Remove the seasonal deadline and feedback prompt. |

Both the HTML builder and the JPG renderer set an absolute `REPO_ROOT`. Set each to the intended staging checkout before running either script. The HTML builder writes multiple campaigns, so limit its target list to `website-v2-launch-2027` in staging or isolate its output. Build the campaign HTML with the existing [builder](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/static-carousels/build_carousels.mjs) and use `node campaigns/static-carousels/render_carousels.mjs website-v2-launch-2027` from the social root for the selected export. The tracker dashboard embeds the caption file. Make each variant easy to copy on its own and check that a Reel cannot inherit the carousel swipe prompt. Check generated changes before promoting the five JPGs.

### Captions and Threads

- In [caption.md](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/caption.md), split the shared caption into `instagram.reel`, `instagram.carousel`, `facebook.reel` and `facebook.carousel`. Check the [other caption source](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/v3-carousel/captions_threads_rednote.md) for conflicting launch copy. Only the carousel asks readers to swipe. Verify the Instagram bio destination. Facebook links straight to the quiz.
- For [the queued Threads record](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/threads/drafts/th_03_website_v2_launch.json), copy `threads.text`, `threads.reply`, `threads.text_en` and `threads.reply_en`. Preserve the ID and operational metadata. Use one real shop or tea photo. Put the tea-versus-soup question in the first post, with the offer and tracked quiz link in reply 2/2. Keep English as a review reference.

## P2 • Polish if time permits

Match red-date brightness and scale at 59 → 60. Try a 10% enlargement of the result inside the phone. Replace the second box savings label with “毋須優惠碼”. If the price feels repetitive, use “精選花茶套裝・40 包” above the price graphic. Keep the first-order condition adjacent to HK$150. Preserve the existing package photography and avoid adding practitioner endorsements, certificates or treatment claims.

## Return and acceptance checks

- [ ] Deliver the V3.1 master and phone preview with distinct filenames. H.264, 1080 × 1920, 30 fps constant, **660 frames**, 22.000 s, stereo AAC at 48 kHz. Supply the five 4:5 exports, the four captions, Threads post and reply, and a list of changes and unresolved items.
- [ ] Review muted at phone width and in a 390 × 844 placement preview. Check the right edge of `/zh`, platform controls, the cabinet text and all offer conditions. The original review used a 390 × 694 preview without platform overlays.
- [ ] Check taps on frames 180, 198 and 216, result held at 225–269, packs at 279, 294, 309 and 324, four herbs at 360–419, Yuen Long at 420–479, the returning set at 480, the code at 495, price at 504 and the closing hold at 540–659. Confirm audio sync and a natural tail.
- [ ] Check final exported JPGs, captions, both Threads languages and cached previews for pickup, dated shipping text, minimum spend and non-stacking. Confirm the [40-bag set](https://yaokanghealth.com/zh/products/daily-focus-vitality-recovery-tea-set), [quiz](https://yaokanghealth.com/zh/pages/wellness-quiz) and [box](https://yaokanghealth.com/zh/pages/build-your-box) still match. Verify the actual welcome offer and curated shipping exception before publishing. If the promotion is unconfirmed, use the [evergreen plan](../timeline.json) and remove price and coupon claims from every channel.
- [ ] Preserve the originals. Share a review build, no live post or schedule change.
