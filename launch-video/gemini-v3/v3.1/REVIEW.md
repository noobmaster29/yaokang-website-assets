# V3 review and V3.1 creative decisions

[Implementation checklist](README.md) · [Caption and artwork fields](copy.json) · [V3 render notes](../release/RENDER_NOTES.md) · [Original V2 and Café analysis](../REVIEW.md)

**Recommendation** — Lead with the standard 22-second Reel. Keep the music, the three real taps, the four-pack animation and the four-second closing card. Correct the pickup promise across the campaign before scheduling. Give the cabinet line one clean second. For Threads, use one real shop photo and an easy question.

Reviewed [social commit b1fe231](https://github.com/noobmaster29/yaokang-social-main/commit/b1fe231a98b1feb914f55ffa4c9e287cfbcde878) against the [original edit plan](https://github.com/noobmaster29/yaokang-website-assets/blob/a95e02feb0fed72351e395fb6ffada23f396ab0f/launch-video/gemini-v3/README.md). The [V3 release](https://github.com/noobmaster29/yaokang-website-assets/tree/f9e4c1c8bf757380098966af04ef62f81ff3c982/launch-video/gemini-v3/release) contains the same four MP4 blobs as the reviewed social commit. The scores below are editorial judgements. No ad performance data was used. Social source links require access to the separate working repo.

## Why V3 wins

The first image now asks a shopper's question. The phone answers it with a real recommendation, and that exact product returns with a price. That link between the quiz and the offer is the strongest V3 improvement. Keep the move from the ingredient close-ups to the local shop, the current homepage, the green and cream design, and the four-second coupon hold.

| Creative score out of 10 | Café V1 | Hype V2 | Hype V3 |
|---|---:|---:|---:|
| Opening hook | 9.0 | 7.5 | 9.5 |
| Originality | 9.5 | 7.5 | 9.5 |
| Premium brand perception | 8.0 | 9.0 | 9.2 |
| Launch excitement | 7.5 | 9.0 | 9.2 |
| Website demonstration | 9.0 | 7.5 | 9.5 |
| Typography and composition | 7.5 | 9.0 | 8.8 |
| Authenticity and local trust | 9.0 | 7.5 | 9.2 |
| Music and sound design | 8.5 | 8.0 | 9.0 |
| Promotional effectiveness | 9.0 | 8.0 | 9.5 |
| Mobile social suitability | 7.5 | 9.0 | 9.2 |
| **Overall launch fit, scored separately** | **8.3** | **8.7** | **9.2** |

## Before scheduling

1. **Correct pickup in the production assets.** The [shipping policy](https://yaokanghealth.com/zh/policies/shipping-policy), [contact page](https://yaokanghealth.com/zh/pages/contact) and [40-bag set](https://yaokanghealth.com/zh/products/daily-focus-vitality-recovery-tea-set) identify Yuen Long. The Reel at 14–16 s and [3:4 slide 4](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/v3-carousel/slide_04_herbs.jpg) already say “元朗門市免費自取”. Use that exact line. English replacement — “Free pickup at our Yuen Long shop.”
   - Correct “大埔・元朗門市免費自取” in the [4:5 slide generator](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/static-carousels/build_carousels.mjs#L3107), re-export [slide_4.jpg](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/slide_4.jpg), and correct [caption.md lines 23 and 37](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/caption.md#L23-L37).
   - Update both reply fields in the [Threads draft](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/threads/drafts/th_03_website_v2_launch.json#L10-L11). The separate [social copy document](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/v3-carousel/captions_threads_rednote.md) already uses Yuen Long.
   - The [approved IG/FB tracker](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/static-carousels/tracker_data.json#L74-L96) points to the **4:5** files. Update its notes, regenerate any cached dashboard copy and check the actual export. An edit solely inside `v3-carousel` will miss the default post.
2. **Give one shipping rule.** Remove “延續至 2027 新年” and “active through CNY 2027” from the captions and [4:5 slide 5 source](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/static-carousels/build_carousels.mjs#L3195-L3204). The [policy](https://yaokanghealth.com/policies/shipping-policy) sets the threshold after discounts. It specifies a curated-set exception when the customer applies WELCOME30 in the cart. The [queue note](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/threads/queue/threads_queue.json#L27-L31) mentions HK$210. That is the pre-code amount that leaves HK$180 on an ordinary basket after HK$30 off. The standard threshold remains HK$180 after discounts.
   - Short line — “香港順豐折後滿 HK$180 免運，未滿收 HK$30。精選套裝於購物車按「使用」套用 WELCOME30 後仍享免運。元朗門市免費自取。”
   - English — “Free SF delivery in Hong Kong from HK$180 after discounts. Otherwise, delivery is HK$30. Curated sets still ship free when you tap Apply for WELCOME30 in your cart. Free pickup in Yuen Long.”
3. **Choose one Threads post for the shared slot.** [The launch queue](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/threads/queue/threads_queue.json#L27-L31) and [the content calendar](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/scripts/build_social_command_center.mjs#L1056) place two different ideas at the same time. Keep the website launch if release checks pass and move the other idea in the plan. These planning files do not establish what is live. No scheduling action is part of this review.

## Reel • keep the standard mix

[Main export](../release/yaokang_v3_launch_hype_9x16.mp4) · [Dry alternative](../release/yaokang_v3_launch_hype_9x16_intimate_dry.mp4) · [Effects](../release/yaokang_v3_sfx_only_9x16.mp4) · [Phone preview](../release/yaokang_v3_phone_preview_390x694.mp4)

| Time | Review and implementation |
|---|---|
| 0–2 s | Keep. The rose photo and full question appear on frame zero. At 59 → 60 the red dates jump in size and brightness. If re-rendering, match the crop and carry the shading across the cut for a few frames. |
| 2–3.5 s | **Priority visual fix.** At 2.5–3.0 s the gold and white words cross the 黃芪 and 石斛 drawers. Only about 0.4 s remains when the letters finally clear the grid. In [the cabinet scene](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/scripts/build_launch_hype_v3.mjs#L1062-L1093), introduce a local dark-green gradient behind both lines by frame 70, keep the headline still at full opacity from frame 74, and fade the gradient as the phone clears the words around frame 93. Maintain separation to frame 104. Check 75, 84, 90 and 96 muted at phone width. Merely delaying the type will make the reading window shorter. |
| 3.5–5.5 s | Keep. “耀康全新網店，正式上線！” and the current homepage give the transition a clear destination. |
| 5.5–9 s | Keep the three real taps at 6.0, 6.6 and 7.2 s. The result holds from 7.5 to 9 s. The price is legible. For polish, enlarge the product card within the screen mask by about 10% and keep the image, title and price visible. Don't add extra badges. |
| 9–12 s | Keep all four landings. At 4/4 the headline and floating gold chip both say “自動享 9 折”. Keep one savings message. Use “毋須優惠碼” in the chip if the space needs a label. Only eligible items in the [box builder](https://yaokanghealth.com/zh/pages/build-your-box) qualify. |
| 12–14 s | [Four centre stops](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/scripts/build_launch_hype_v3.mjs#L1221-L1242) show 菊花 → 玫瑰花 → 廣陳皮 → 虎乳靈芝. At half a second each, the English names are difficult to finish. **Keep all four and their three ticks in the flagship** per [owner adjustments](../release/RENDER_NOTES.md). Only for a separate readability test, hold 菊花 then 玫瑰花 for one second each. Slide once at frame 390 and omit the extra ticks. Keep all four in the static post. |
| 14–16 s | Keep the real shelves and Yuen Long wording. This is the most personal moment in the film. |
| 16–18 s | The same 40-bag set returns, so the viewer can see what HK$150 buys. Keep the HK$180 → HK$150 calculation and the code. The four-pack selection has already cleared before this shot. Optional headline “精選花茶套裝・40 包” avoids repeating the price and separates this from the DIY route. |
| 18–22 s | Keep all 120 frames. The code, minimum spend, destination and exclusions stay together. Before boosting, preview the actual placements and check the right end of /zh against the interface. The review used the 390 × 694 export without platform overlays. |

**Audio.** Both full mixes have the same picture. My choice is the standard mix for launch. The dry version feels closer and suits a quieter organic edit. The standard mix feels a little warmer during the shop and closing shots. Its integrated level is −15.9 LUFS with a −3.7 dBTP peak. Dry measures −15.8 LUFS and −3.8 dBTP. The isolated effects confirm three taps at 6.0 / 6.6 / 7.2, four landings at 9.3 / 9.8 / 10.3 / 10.8 and the price accent at 16.8 s. Keep those timings. Export checks passed for 660 frames, 1080 × 1920, H.264, 30 fps and 48 kHz stereo AAC.

## Static post • adapt the cleaner 3:4 design to the 4:5 feed set

**Editorial scores** — 8.1/10 for the tracked 4:5 set, 9.1/10 for the alternate 3:4 set. The alternate has more room for the products, a stronger hierarchy, fewer navigation cues and the correct pickup wording. Recompose to the 4:5 canvas so the phone and footer fit without cropping. Keep the headline, ingredient texture and product photos consistent across both formats.

| Slide | Edit |
|---|---|
| 1 • [4:5](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/slide_1.jpg) / [3:4](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/v3-carousel/slide_01_hook.jpg) | The 3:4 version shows the tea, jar and cup. The 4:5 crop stops at the pouch tops. Keep the drawer and phone side by side. Remove the extra red launch label and duplicate swipe footer. Use one cue “下一張睇 20 秒小測驗 →”. If price is retained on the cover, include the minimum “首單滿 HK$180 減 HK$30”. |
| 2 • Quiz | Strongest proof slide. Keep the two screens and red arrow. Crop the left screen cleanly so the header icons are fully shown or completely hidden. Give the right-hand result enough room for its full button. Replace “Real Personalized Tea & Soup Match” with “Find your tea or soup in 3 taps”. |
| 3 • Box | The three teas and soup explain mixing well. Keep one 9 折 message. Bottom strip “指定茶包、養生湯包任你配搭，毋須優惠碼” and secondary text “不可與 WELCOME30 同用”. This answers a buying question before slide 5. |
| 4 • Herbs | Strongest still photography. Keep the ingredient grid. Use Yuen Long only. The red Siu Hong teaser in the 4:5 version shifts attention to the next campaign. Save it for a separate herb guessing post. |
| 5 • [4:5](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/slide_5.jpg) / [3:4](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/v3-carousel/slide_05_offer.jpg) | Keep the large price, code and URL. Prefer the 3:4 version's terms. Replace “結帳輸入優惠碼 · ENTER AT CHECKOUT” with “購物車按「使用」 · TAP APPLY IN CART” so set buyers take the path described in the shipping policy. Remove the extra feedback invitation. |

## Threads • proposed two-post version

Use the [queue draft](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/threads/drafts/th_03_website_v2_launch.json) as the working file. Its two-part structure matches the [Threads workspace](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/campaigns/threads/README.md). Use one genuine shelf or tea photo. The [alternate draft](https://github.com/noobmaster29/yaokang-social-main/blob/b1fe231a98b1feb914f55ffa4c9e287cfbcde878/assets/social/website-v2-launch-2027/v3-carousel/captions_threads_rednote.md) places a link and three features in the opening post. Let the film and carousel do that demonstration. The everyday choice of a cup of tea versus a pot of soup invites a reply without asking the reader to evaluate the website. Keep the product list and the Siu Hong teaser for other posts. The real second quiz question, “你平日鍾意點樣飲用？”, gives people something easy to answer.

### 1/2 · Main post

放工返到屋企，你仲有冇心機開火煲湯？😂

有時想慢慢煲，有時真係淨係想加熱水，沖杯茶就算。

耀康新網店開咗喇。入面有個 20 秒小測驗，其中一題就係問你平時鍾意點樣飲。撳 3 下，就有個茶湯配搭畀你參考。

今晚你係沖茶派，定煲湯派？🍵

### 2/2 · First reply

想試吓會配到邊款？👇
https://yaokanghealth.com/zh/pages/wellness-quiz?utm_source=threads&utm_medium=social&utm_campaign=website_v2_launch

首次網購滿 HK$180，用 WELCOME30 減 HK$30。元氣提神明目花茶套裝（40 包）就由 HK$180 減到 HK$150。喺購物車撳「使用」，呢款套裝仲享香港順豐免運。

元朗門市免費自取。迎新碼唔可以同自選養生盒 9 折一齊用，禮品卡除外。

### English reference for review

After work, do you still feel like putting a pot of soup on the stove? Some evenings are for a slow simmer. Others are for a cup of tea and a kettle. Our new online shop has a 20-second quiz that asks how you like to prepare your drink. Three taps and you have a suggestion. Tea or soup tonight?

Reply — Try the [quiz](https://yaokanghealth.com/zh/pages/wellness-quiz?utm_source=threads&utm_medium=social&utm_campaign=website_v2_launch). Get HK$30 off your first online order of HK$180 or more with WELCOME30. The 40-bag tea set goes from HK$180 to HK$150. Tap Apply in the cart to keep free Hong Kong SF delivery on this set. Free pickup in Yuen Long. Cannot be combined with the Build Your Box discount. Gift cards excluded.

## Instagram • separate the two captions

The shared draft repeats the full feature tour in two languages and asks Reel viewers to swipe. Let the Reel demonstrate the quiz, give the feed its own swipe cues and point Facebook readers straight to the quiz. Use [copy.json](copy.json) for the four platform-specific variants.

### Reel

咁多藥材，點揀好？🌿

耀康全新網店上線喇！撳 3 下，20 秒睇吓邊款花茶或者養生湯包啱你。

片入面嘅元氣提神明目花茶套裝有 40 包，首次網購用 WELCOME30，由 HK$180 減到 HK$150。喺購物車撳「使用」，呢款套裝仲享香港順豐免運。

想知你會配到邊款？去個人檔案嘅連結試吓 🍵

首次網購滿 HK$180 減 HK$30，優惠碼不可與自選養生盒 9 折同用，禮品卡除外。元朗門市免費自取。

### Feed carousel

咁多藥材，點揀好？🌿

耀康新網店開咗喇。向左掃，睇吓點樣由一個問題，揀到一款啱你嘅茶。

第 2 張｜撳 3 下，20 秒睇到你嘅茶湯配搭。
第 3 張｜想自己揀？指定茶包、養生湯包可以混搭，揀滿 4 包自動享 9 折。
第 4 張｜25 款本草有相有名，下次見到就識認。
第 5 張｜首次網購滿 HK$180，用 WELCOME30 減 HK$30。元氣提神明目花茶套裝（40 包）首單 HK$150。

去個人檔案嘅連結試做小測驗 🍵

香港順豐折後滿 HK$180 免運，未滿收 HK$30。精選套裝喺購物車撳「使用」套用 WELCOME30 後仍享免運。元朗門市免費自取。迎新碼不可與自選養生盒 9 折同用，禮品卡除外。

For Facebook, replace the profile-link line with “即刻試做 20 秒小測驗 👉 https://yaokanghealth.com/zh/pages/wellness-quiz”. For Instagram, verify where the bio link lands. Keep the uploaded video free of extra badges.

## Final check

- Compare the exported 4:5 fourth and fifth slides with the final captions, including any saved dashboard copy.
- Check [the set](https://yaokanghealth.com/zh/products/daily-focus-vitality-recovery-tea-set), [quiz](https://yaokanghealth.com/zh/pages/wellness-quiz), [library](https://yaokanghealth.com/zh/pages/ingredients) and [shipping terms](https://yaokanghealth.com/zh/policies/shipping-policy) on release day. The site lists HK$180 for the set. HK$150 assumes WELCOME30 is active for an eligible first order. This review did not repeat checkout, test live code redemption or verify an in-app schedule.
- Keep the four-pack discount and the curated offer separate. Resolve the Threads calendar clash before publishing. No changes to physical packaging are needed.
