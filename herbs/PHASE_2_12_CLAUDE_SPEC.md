# Phase 2.12 Implementation Brief — IM8-Style Flip-Card `/pages/ingredients` (33 Herbs)

**Target Theme:** Clone live **Phase 2.11** → work in staging theme **`Phase 2.12 — Flip-Card Herb Explorer (33 Herbs)`** (do NOT publish live until owner approves preview).  
**Single Source of Truth Data File:** `herbs/ingredients_page_phase_2_12.json` (in this repository).  
**All 30 Macro Herb Photos:** Already uploaded to Shopify Files CDN (`shopify://shop_images/yk-herb-<slug>.jpg` & direct `cdnUrl` inside the JSON, plus local copies in `herbs/*.jpg`).

---

## 1. What's New in Phase 2.12
1. **IM8-Inspired Flip-Card Grid UX** (adapted to Yaokang's warm botanical `#F4F1EA` / `#21382A` design system):
   - Replaces the old accordion list with a sleek, scannable **full-bleed macro photo card grid** inspired by `im8health.com/pages/ingredients`.
   - **Desktop (`>= 1100px`):** 4 columns (`gap: 16px`, max container width ~1280px).
   - **Tablet (`700px–1099px`):** 2–3 columns.
   - **Mobile (`< 700px`):** 1 column (or compact 2-column if readable without cramping — test at `390×844` so zero text clips!).
2. **33 Total Herbs (`+9` New Real Macro Photos!):**
   - **Upgraded from pouch placeholder → real macro photo:** `當歸` (*Angelica Root*, `yk-herb-angelica-root.jpg`).
   - **8 brand-new catalog herbs added:** `長白山人蔘` (*Asian Ginseng*), `紅蔘` (*Red Ginseng*), `三七` (*Notoginseng*), `川貝母` (*Fritillaria Bulb*), `南杏仁` (*Sweet Apricot Kernel*), `北沙參` (*Glehnia Root*), `玉竹` (*Solomon's Seal*), `川芎` (*Szechuan Lovage*).
   - **Cleanly split the 2 legacy combined entries:** `土茯苓` (*Smilax Root*) and `杜仲` (*Eucommia Bark*) now match their exact photos 1:1.
   - **3 existing non-market photos kept:** `加拿大花旗蔘` (Canadian American Ginseng), `合歡花` (Albizia Flower), and `浙江義烏南棗` (Yiwu South Jujube) — keep the crisp images already used for those 3 on live `/pages/ingredients`.
3. **Functional-First Copy + Classical Heritage Touch (100% HK Cap. 231 & Google Ads Safe):**
   - Use the **exact EN and ZH-TW copy** from `herbs/ingredients_page_phase_2_12.json` verbatim — every entry has been compliance-audited (zero disease cures, zero hormone/immune/anti-ageing/detox claims).

---

## 2. Exact Card Anatomy & Flip Interaction

### Top Controls (Above the Grid)
- **Compact Editorial Header:** Keep Practitioner Tsui Yin-Yin's 40-year "Whole Herbs, Zero Mystery" / 「原粒真材實料・註冊中醫配方」 intro concise above the grid so the first row of herb cards is immediately visible above the fold on desktop.
- **Category Filter Pills (6 pills from JSON `categories`):**
  - `All Herbs (33)` / `全部本草 (33)`
  - `Qi & Vitality` / `補氣提神`
  - `Lung & Throat` / `潤肺護喉`
  - `Calm & Sleep` / `寧神安睡`
  - `Dampness & Digestion` / `祛濕健脾`
  - `Warmth & Glow` / `溫潤養顏`
  - Active pill in Yaokang deep forest green (`#21382A` fill, `#FAF8F4` text); inactive pills subtle parchment outline.
- **Optional Lightweight Search Input:** Instant client-side filter matching EN name, ZH name, Latin name, or product names (`Search 33 herbs...` / `搜尋 33 種本草...`).

### Card Front Face (Preview State)
- **Container:** Rounded rectangle (`border-radius: 16px`), soft warm parchment surface (`#F7F4ED`), subtle `1px solid rgba(33, 56, 42, 0.08)`, consistent height across cards in a row (e.g., `~395px–420px` on desktop).
- **Top Image (`~42%` height):** Full-bleed edge-to-edge macro photo (`width: 100%; height: 170px; object-fit: cover;`), lazy-loaded (`loading="lazy"` except first 4 cards).
- **Body (`padding: 18px 20px 56px`):**
  - **Title:** Yaokang serif (`Lora` EN / `LXGW WenKai TC` ZH-TW), `#21382A`, `1.15rem`, crisp single/two-line heading (`enName` / `zhName`).
  - **Sub-line:** Subtle muted sage (`#5A6B5E`, `0.78rem`), displaying `enMeta` (EN) or `zhMeta` (ZH-TW).
  - **Preview Text:** `enPreview` / `zhPreview` (`Inter` EN / `Noto Sans TC` ZH-TW, `0.9rem`, `line-height: 1.55`, 3–4 clean lines).
- **Flip Trigger (`+` button):** Bottom-right corner (`40px × 40px` crisp circle or octagon, `1.5px solid #21382A`, `#21382A` `+` icon, smooth hover fill). Make the **whole card clickable** (and keyboard-accessible via `button` / `aria-expanded`) to flip!

### Card Back Face (Flipped / Revealed State — In-Place!)
- **In-Place Flip / Toggle:** Flips smoothly in place within the exact same card bounds (3D CSS `rotateY(180deg)` with `prefers-reduced-motion` graceful cross-fade fallback — NO modal popups, NO layout jumps!).
- **Subtle Visual Distinction:** Slightly warmer sage-tinted parchment (`#EFECE3`) or crisp `#21382A` top accent border so flipped cards feel tactile and distinct.
- **Scrollable Inner Content Area** (handles longer text cleanly on smaller viewports without overlapping the bottom-right `×` button):
  - **Compact Header:** Herb name + italic Latin botanical name (`latin`).
  - **Paragraph 1 (Functional Wellness):** `enFlipFunctional` / `zhFlipFunctional`.
  - **Paragraph 2 (Taste & Classical Heritage):** `enFlipHeritage` / `zhFlipHeritage`.
  - **Shoppable Product Pills (`Found in:` / `相關配方：`):** Clickable pill links to `/products/<handle>` (EN) and `/zh/products/<handle>` (ZH-TW) using each item's `products[]` array! Clicking a product pill navigates cleanly (`event.stopPropagation()` so it doesn't flip the card instead of opening the product!).
- **Close / Flip-Back Button (`×`):** Same bottom-right position (`40px × 40px`, `#21382A` outline/fill) flips the card cleanly back to the front.

---

## 3. Verification Checklist Before Asking to Publish
- [ ] Both `/pages/ingredients` (EN) and `/zh/pages/ingredients` (ZH-TW) render all **33 cards** cleanly with zero broken images.
- [ ] Flip interaction works smoothly via tap/click on desktop (`1280px` & `1440px`) and mobile (`390×844`), and clicking any **"Found in"** product pill navigates cleanly to the live product page without accidentally flipping the card.
- [ ] Category filter pills filter accurately and update smoothly in both EN and ZH-TW.
- [ ] Mainland-safe font loading (self-hosted `Lora`/`Inter`, non-blocking CJK) remains intact.
- [ ] Zero medical/disease claims introduced; `Phase 2.11` remains untouched as the rollback theme.
