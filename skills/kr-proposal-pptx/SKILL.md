---
name: kr-proposal-pptx
description: "Design and generate Korean corporate proposal, report, startup IR pitch-deck, and seminar slides (16:9, 1280×720 / 1920×1080). Applies Korean 장표 structure — conclusion action title at top, key-message callout bar, 2/3-up comparison cards, KPI number boxes, before/after tables, source and page footer — with Pretendard typography (keep-all, tabular-nums), a restrained navy/slate palette (#0F172A, #1E293B) plus one emerald, cyan, or indigo accent, and no saturated political red/blue. Delivers a self-contained HTML slide deck (print to PDF with Playwright) and/or an editable .pptx generated with python-pptx. Use when asked to make a Korean proposal, 보고서, IR 피치덱, 발표 장표, or to turn Korean content into PPT slides."
license: MIT
---

# Korean Proposal & Pitch Slides (`kr-proposal-pptx`)

A design-engineering skill for turning Korean proposal, report, IR, and seminar content into
**16:9 Korean 장표 (slides)** that look like a sharp consulting / in-house deck — not a stock
PowerPoint template with a topic title and a wall of bullets.

Every slide carries **one conclusion**, read in this order: action title → key-message callout →
cards / KPI boxes / table → source & page number.

Output options: a self-contained **HTML slide deck** (1280 × 720 per slide, print to PDF), an
editable **`.pptx`** generated with `python-pptx`, or both from the same content spec.

---

## 1. When to use

- Korean corporate **제안서**, 사업계획서, 보고서, 품의/중간보고 장표.
- Startup **IR 피치덱** (문제 → 솔루션 → 시장 → KPI → 로드맵 → 팀).
- 세미나·컨퍼런스 발표 슬라이드, 교육 교안, 투자·파트너십 미팅 자료.
- Rebuilding an existing PPT that is noun-titled ("현황", "추진 전략") and bullet-heavy into
  Korean action-title slides.
- Converting an outline / markdown / spreadsheet into HTML slides → PDF and/or `.pptx`.

**Do not** use this skill for 4:5 Instagram card news (that is `editorial-card-news`) or for a
marketing landing page (that is `seongsu-pop-landing`). Do not invent statistics, client names,
or logos — mark sample data as 가상/샘플.

---

## 2. Hard rules (never break)

1. **16:9 widescreen only.** 1280 × 720 CSS px = 13.333 × 7.5 in (or a 1920 × 1080 export at
   1.5×). In `python-pptx`, `Presentation()` defaults to 4:3 — always set slide width and height.
2. **Action title = one conclusion sentence, 24–28pt Bold**, at the top-left of every content
   slide. Write `6개월 뒤 최종 불량률을 1.4%에서 0.3%로 낮춥니다`, not `추진 성과`.
   One line preferred (≤ ~30 Korean characters at 28pt); two lines maximum.
3. **Key-message callout bar under the title.** One sentence, tinted `--pp-accent-soft` bar with
   a 4px accent rule on the left and a `핵심 요약` chip.
4. **One message per slide, structure over prose.** Bullets ≤ 3 per card/slide, each ≤ 2 lines;
   no paragraph over two lines; body text never below 9pt (12px) and bullets never below 12pt.
5. **Numbers are the hero.** KPI numbers 36–48pt Bold with `tabular-nums` (`font-variant-numeric`);
   always show the unit and the baseline/period next to the number.
6. **Korean typography.** Pretendard (or Noto Sans KR / 본고딕) everywhere, `word-break: keep-all`,
   tight Hangul tracking (`-0.02 ~ -0.03em` on headings), line-height 1.25–1.35 on titles and
   1.45–1.55 on body.
7. **Restrained palette.** White `#FFFFFF` or ultra-light grey `#F8FAFC` background, navy/slate
   ink (`#0F172A`, `#1E293B`), **one** accent chosen from emerald / cyan / indigo. Never use
   saturated political red/blue as large fills, and never stage a red-vs-blue comparison.
8. **Source + page number on every content slide.** Bottom hairline; `출처 · …` left, `03 / 12`
   right. No fabricated figures; mark assumptions with `※`.

---

## 3. Canvas & Korean slide anatomy

### 16:9 canvas conversions

| Design canvas | PowerPoint slide size | EMU | px → EMU |
|---|---|---|---|
| **1280 × 720 px** (canonical) | **13.333 × 7.5 in** | 12,192,000 × 6,858,000 | 1 px = 9,525 EMU |
| 1920 × 1080 px (1.5× export) | 13.333 × 7.5 in (same page) | same | divide px by 1.5 first |

Type units at 96 dpi: **1 pt = 1.333 px** (28pt = 37.3px, 36pt = 48px, 48pt = 64px).

### Slide anatomy (1280 × 720 px, single-line action title)

```text
┌──────────────────────────────────────────────────────────────────────┐  ← 1280 × 720 (16:9)
│  ▪ 02 · 추진 전략                                    제안 전략        │  y  44–64   kicker row
│                                                                      │
│  3단계 검증 체계로 라인별 리스크를 분리 대응합니다                    │  y  76–124  action title (28pt Bold)
│                                                                      │
│  ┌ [핵심 요약]  육안 검사를 유지하고 AI 비전을 얹어, 6개월 내 회수…  ┐  │  y 142–206  callout bar (64px)
│  └──────────────────────────────────────────────────────────────┘    │
│                                                                      │
│  ┌ STEP 01 ───┐   ┌ STEP 02 ───┐   ┌ STEP 03 ───┐                   │  y 228–592  3-up cards (364px)
│  │ heading    │   │ heading    │   │ heading    │                   │
│  │ • 3 bullets│   │ • 3 bullets│   │ • 3 bullets│                   │
│  │ 32% ↓      │   │ 99.2%      │   │ 24% ↓      │                   │
│  └────────────┘   └────────────┘   └────────────┘                   │
│  ※ footnote                                                          │  y 604–622  caption note
│  ────────────────────────────────────────────────────────────────    │  y 652      footer hairline
│  출처 · 2공장 2026년 1~11월 검사 로그(n=124,800건)           02 / 12  │  y 662–684  footer (13px)
└──────────────────────────────────────────────────────────────────────┘
```

**Geometry sheet (1280 × 720 px)**

| Zone | y (px) | Size | Rule |
|---|---|---|---|
| Side margin | — | L/R **64px** | Content width **1152px**; 12 columns, 20px gutter (col 77.67px) |
| Kicker row | 44–64 | h 20 | Accent square (8×8, radius 2) + `02 · 추진 전략` 11pt Bold accent-strong; optional right tag 9.5pt caps |
| Action title | 76–124 | h 48 | 28pt (37px) Bold, line-height 1.3, tracking −0.03em, `white-space: nowrap` |
| 2-line title variant | 72–156 | h 84 | Drop to **24pt** (32px), line-height 1.3; shift callout to y=170 and body to y=256 |
| Callout bar | 142–206 | h 64 | bg `#F0FDFA`, left 4px `#0D9488` rule, radius 0 10 10 0; `핵심 요약` pill + 15pt SemiBold text, 1 line (2 max) |
| Body | 228–~620 | ~390 | Pick one: 2/3-up cards (364px), 4 KPI boxes (142px) + table, 2-up comparison, chart + insight |
| Note | 604–622 | h 18 | `※ …` 9.5pt `#64748B`; assumptions, simulation basis, footnotes |
| Footer | 652–684 | rule + 18 | 1px `#E2E8F0` hairline at 652; source left / `02 / 12` right, 9.75pt |

**Block widths (1152px content width)**

| Layout | Widths | Gap |
|---|---|---|
| 3-up cards | 3 × **370.7px** | 20px |
| 2-up comparison | 2 × **566px** | 20px |
| 4-up KPI boxes | 4 × **276px** | 16px |
| Full-width table | 1152px | colgroup e.g. 31 / 21 / 26 / 22% |

**Slide types to plan for (pick the right archetype per slide)**

| Slide | Content | Layout |
|---|---|---|
| 표지 Cover | 제안명, 발주처/대상, 제안팀, 날짜 | Dark `#0F172A`; big 2-line title + one-page summary card (3 rows) |
| 목차 Agenda | 3–5 sections | Numbered rows `01 / 02 / 03`, hairline dividers |
| Executive Summary | 3 key messages + 3 headline numbers | 3 KPI boxes + 3 one-line messages |
| 문제 정의 As-is → To-be | Current pain → target state | 2-up cards or 2-column table with arrow between |
| 추진 전략 | 2–3 strategy pillars / steps | 3-up comparison cards, recommended card highlighted |
| 기대 효과 · KPI | 3–4 headline metrics + before/after | 4 KPI boxes + comparison table (see §6.5–6.6) |
| 추진 일정 Roadmap | 3–4 phases over weeks/months | Timeline / Gantt table with accent bar for the active phase |
| 예산 · ROI | Cost lines, payback | Right-aligned table + one hero payback number |
| 팀 · 조직 | Roles, advisors | 3-up people cards, initials avatar (no stock photos) |
| Closing / Q&A | Thank you + contact | Dark cover mirror; 1 line + contact detail |

---

## 4. Korean typography & contrast

### Fonts

| Font | Web / HTML | PowerPoint | Notes |
|---|---|---|---|
| **Pretendard** (default) | `Pretendard Variable` via jsDelivr | Install Pretendard on the authoring machine; recipient needs it too (free, SIL OFL) | Korean + Latin + numerals in one family |
| Noto Sans KR / 본고딕 | Google Fonts `Noto Sans KR` | Substitute when Pretendard is unavailable | Keep as fallback |
| System fallback | `-apple-system`, `Apple SD Gothic Neo`, `Malgun Gothic` | `맑은 고딕` / `Apple SD Gothic Neo` | Never the only font for a client deliverable |

```html
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />
<link rel="stylesheet"
  href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
```

```css
--pp-font: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont,
  "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
```

- **PowerPoint font embedding**: Windows PowerPoint can embed fonts (File → Options → Save →
  *Embed fonts in the file*); macOS PowerPoint cannot. When sending `.pptx` to an unknown
  recipient, either ask them to install Pretendard or use `Noto Sans KR` / `맑은 고딕` as the
  declared fallback. Always set **both** Latin and East Asian typefaces (§9 `set_font`).
- Never mix more than two families in one deck (Pretendard + one mono for STEP labels is fine).

### Korean typesetting rules

| Rule | CSS | Why |
|---|---|---|
| Break only at word boundaries | `word-break: keep-all; overflow-wrap: anywhere;` | Stops "불량 검 / 출률" mid-word breaks |
| Tight Hangul tracking | `letter-spacing: -0.03em` titles, `-0.01 ~ -0.02em` body, `0.04–0.08em` kicker caps | Hangul looks loose at default 0 |
| Fixed-width digits | `font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1;` | KPI numbers and table columns align |
| Balanced titles | `text-wrap: balance;` (not on nowrap action title) | Avoids a single-syllable orphan |
| Line-height | title 1.25–1.3; body 1.45–1.5; caption 1.3 | Hangul needs more leading than Latin |
| No faux bold | Load 400/500/600/700/800; never synthesize bold | Korean strokes clog when faked |
| Explicit breaks in slides | Prefer manual line breaks at phrase boundaries in headings/cards | Slide text boxes have fixed height; explicit breaks prevent surprise wraps |

### Type scale (1280 × 720 px canvas; pt for PowerPoint, px for HTML)

| Role | pt | px @96dpi | Weight | Notes |
|---|---|---|---|---|
| Cover title | 40–54pt | 53–72px | 800 | Max 2 lines, tracking −0.035em |
| Action title | **24–28pt** | 32–37px | 700 | Conclusion sentence, 1 line preferred, 2 max |
| Big statement / quote | 20–24pt | 27–32px | 600–700 | One sentence |
| Callout text | 15–16pt | 20–21px | 600 | With `핵심 요약` pill |
| Card heading | 16–17pt | 21–23px | 700 | ≤ 1 line |
| Body / bullet | 12–13pt | 16–17px | 500 | ≤ 3 bullets, ≤ 2 lines each |
| KPI number | **36–48pt** | 48–64px | 700–800 | `tabular-nums`; unit 14–18pt |
| KPI label / delta chip | 10–11pt | 13–14.5px | 600–700 | Label under number; delta in tinted pill |
| Kicker / eyebrow | 10–11pt | 13–15px | 700 | `02 · 추진 전략`, tracking 0.03–0.08em |
| Table header / cell | 10–11.5pt | 13.5–15px | 700 / 500–600 | Numbers right-aligned, units in header |
| Caption / source / page | 9–10pt | 12–13px | 500 | Muted `#64748B` |

### Density limits (per slide)

- **One message.** If you need two conclusions, split into two slides.
- **Bullets ≤ 3** per card or column, ≤ 2 lines each, no trailing period.
- **Body copy ≤ ~60 Korean words** on the whole slide (excluding title/source).
- **At most 4 numbers** in the KPI layer; if more, move detail to the table.
- **Card body ≤ 1 heading + 3 bullets + 1 KPI**; anything more becomes its own slide.
- Keep **≥ 40% whitespace**; when in doubt, delete a bullet rather than shrink the font.

### Contrast (WCAG AA — measured)

| Foreground / background | Ratio | Use |
|---|---|---|
| `#0F172A` on `#FFFFFF` | 17.85:1 | Titles, KPI numbers ✓ |
| `#1E293B` on `#FFFFFF` | 14.63:1 | Card headings ✓ |
| `#334155` on `#FFFFFF` | 10.35:1 | Strong body ✓ |
| `#475569` on `#FFFFFF` | 7.58:1 | Body, labels ✓ |
| `#64748B` on `#FFFFFF` / `#F8FAFC` | 4.76 / 4.55:1 | Captions ≥ 9pt ✓ |
| `#0F766E` on `#FFFFFF` / `#F0FDFA` | 5.47 / 5.25:1 | Small accent text, white text on accent fill ✓ |
| `#FFFFFF` on `#0F766E` | 5.47:1 | Filled badges, highlighted table header ✓ |
| `#0D9488` on `#FFFFFF` | 3.74:1 | **Graphics/large type only** — dots, 4px rules, big numbers; not small text |
| `#B91C1C` on `#FFFFFF` | 6.47:1 | Negative delta only, always with a label (−64%, 감소) ✓ |
| `#5EEAD4` on `#0F172A` | 12.07:1 | Dark cover accent ✓ |
| `#CBD5E1` on `#0F172A` | 12.02:1 | Cover deck text ✓ |
| `#94A3B8` on `#0F172A` | 6.96:1 | Cover caption ✓ |

Rule: body text ≥ 4.5:1; ≥ 24px (or ≥ 18.66px bold) text ≥ 3:1. On a white fill never put small
white text on `#0D9488` — use `#0F766E` (`--pp-accent-strong`). On `#F8FAFC`, `#64748B` only
barely passes at 4.55:1; use `#475569` for anything smaller than 11pt.

---

## 5. Color system

### Core tokens (navy / slate neutral + one accent)

| Token | Hex | Role |
|---|---|---|
| `--pp-ink-900` | `#0F172A` | Action title, cover bg, table header, KPI numbers |
| `--pp-ink-800` | `#1E293B` | Card headings, strong table cells |
| `--pp-ink-700` | `#334155` | Bullets, body strong |
| `--pp-ink-600` | `#475569` | Body, KPI labels, kicker tags |
| `--pp-ink-500` | `#64748B` | Captions, source, page numbers, notes |
| `--pp-line` | `#E2E8F0` | Hairlines, card borders, table rules |
| `--pp-surface` | `#FFFFFF` | Default slide background |
| `--pp-canvas` | `#F8FAFC` | KPI boxes, alternate slide background |
| `--pp-accent` | `#0D9488` | Emerald: dots, 4px rule, bullet dots, graphics (3.74:1) |
| `--pp-accent-strong` | `#0F766E` | White text on fill, small accent labels, KPI on recommended card (5.47:1) |
| `--pp-accent-soft` | `#F0FDFA` | Callout bar, highlighted table column, recommended card tint |
| `--pp-accent-tint` | `#CCFBF1` | Delta chips, soft badges |
| `--pp-on-accent` | `#FFFFFF` | Text on accent-strong fills |
| `--pp-negative` | `#B91C1C` | Real negative deltas only — pair with label/arrow |

### Pick ONE accent per deck

| Theme | Accent (graphics) | Strong (white text / small labels) | Soft tint | Chip tint |
|---|---|---|---|---|
| **Emerald (default)** | `#0D9488` | `#0F766E` | `#F0FDFA` | `#CCFBF1` |
| Cyan | `#0891B2` (3.68:1 — graphics only) | `#0E7490` (5.36:1) | `#ECFEFF` | `#A5F3FC` |
| Indigo | `#4F46E5` (6.29:1) | `#4338CA` (7.90:1) | `#EEF2FF` | `#C7D2FE` |

```css
:root {
  /* core */
  --pp-ink-900: #0F172A; --pp-ink-800: #1E293B; --pp-ink-700: #334155;
  --pp-ink-600: #475569; --pp-ink-500: #64748B;
  --pp-line: #E2E8F0; --pp-surface: #FFFFFF; --pp-canvas: #F8FAFC;
  /* one accent — Emerald default */
  --pp-accent: #0D9488; --pp-accent-strong: #0F766E;
  --pp-accent-soft: #F0FDFA; --pp-accent-tint: #CCFBF1;
  --pp-on-accent: #FFFFFF; --pp-negative: #B91C1C;
}
```

**Forbidden**

- Saturated political reds and blues as dominant fills: `#E61E2B`, `#D32F2F`, `#FF0000`,
  `#004EA2`, `#0B4DA2`, `#1565C0`, `#0000FF` — and never a red card beside a blue card
  (reads as 여야 대립 in Korea). Use labels, numbers, and neutral surfaces to compare.
- Office default theme look (`#4472C4` accent, Calibri, beveled blue table style).
- Pure `#000000` backgrounds; gradients on cards or text; 3D shapes, shadows on content
  cards, WordArt, clip art, emoji icons in headings.
- More than one accent family, or 4+ colors on a slide. Target proportions: **60% white/canvas,
  30% navy ink, ≤ 10% accent**.
- Red as a background block. Semantic red `#B91C1C` only on a delta with text/arrow and label.

---

## 6. Layout archetypes & component specs

Choose one archetype per slide and vary them across the deck. Full rendered reference:
[`examples/kr-proposal-pptx-demo.html`](../../examples/kr-proposal-pptx-demo.html) and
[`examples/kr-proposal-pptx.png`](../../examples/kr-proposal-pptx.png) (cover + summary · 3-up
comparison · KPI + table).

### 6.1 Cover + one-page summary (dark)

- Background `#0F172A`; optional subtle 64px grid at 3% white + a soft teal radial glow top-right.
- Top row (y≈40): brand mark (2 squares, 16px accent + 16px outline) + name 11.25pt Bold; right
  `PROPOSAL · 2026. 12` 8.6pt mono muted (`#94A3B8`).
- Left column (x=64, width ~704): kicker 11.25pt Bold `#5EEAD4`; 2-line title 40–50pt ExtraBold
  `#F8FAFC` with one number accented (`99.2%`); deck line 15pt `#CBD5E1`; hairline `#334155`
  with 3 meta columns (`제안 / 대상 / 일자`: label 8.6pt `#94A3B8`, value 10.5pt `#CBD5E1`).
- Right card (408px wide, x=808): `한 장 요약` + 3 rows divided by hairlines — label + caption on
  the left, **36pt** tabular value on the right (`99.2%`, `6개월`, `8주`). Use `#5EEAD4` for the
  single headline number, `#F8FAFC` for the rest.

### 6.2 Action header (content slides)

- Kicker: 8×8 accent square + `02 · 추진 전략` 11.25pt Bold `#0F766E`; right-aligned deck tag
  9.4pt `#64748B` tracking 0.08em (`제안 전략`, `정량 KPI`).
- Title: 28pt Bold `#0F172A`, 1 line, `letter-spacing: -0.03em`, 48px line box. **Never** use a
  noun label (`현황`, `전략`) as a title; write the conclusion the audience should remember.

### 6.3 Key-message callout bar

- Full content width (1152px), height 64px, y=142.
- Fill `#F0FDFA`, 4px left rule `#0D9488`, radius `0 10 10 0`.
- Left pill `핵심 요약`: white fill, 1px `#99F6E4` border, 10pt Bold `#0F766E`, pill radius.
- Message: 15pt SemiBold `#0F172A`, line-height 1.45, one line (≤ ~48 chars at 20px); two lines
  maximum. One sentence — the "so what" of the slide, not a repeat of the title.

### 6.4 Comparison cards (3-up / 2-up)

- 3-up: 370.7px wide × 364px, gap 20px, y=228. Padding 24px, radius 16px, 1px `#E2E8F0` border,
  white fill. 2-up: 566px wide, same token.
- Structure top → bottom: step label (`STEP 01`, 9.4pt Bold mono `#0F766E`, tracking 0.08em) +
  status pill (`기반 정비`, 8.6pt); heading 16.5pt Bold (1 line); 3 bullets 12pt with 6px accent
  dots; hairline divider; **KPI number 36pt ExtraBold** + label 10pt.
- **Recommended card**: 2px `#0D9488` border, top-tinted `#F0FDFA → #FFFFFF` gradient, solid
  `#0F766E` pill `권장안`, KPI number in `#0F766E`. Only one recommended card per slide.
- KPI block anchored to the bottom (`margin-top: auto`) so numbers line up across cards.

### 6.5 KPI number boxes

- 4-up: 276px wide × 142px, gap 16px. Fill `#F8FAFC`, 1px `#E2E8F0` border, radius 14px,
  padding 16–20px.
- Top row: label 10pt SemiBold `#475569` + delta chip (8.6pt Bold `#0F766E` on `#CCFBF1`, pill;
  `목표` as neutral white chip).
- Number: **36pt ExtraBold** `#0F172A` tabular-nums + unit 15.75pt SemiBold `#334155`
  (`4.2` + `억 원`). Below: baseline/context 9.4pt `#64748B` (`도입 전 87.5%`).
- Use `−` (U+2212) for minus, `+11.7%p` for percentage-point change, `−64%` for rate change.
- 3-up variant: 370.7px wide boxes for 3 metrics; 2-up for 2 hero metrics.

### 6.6 Tables (before/after, budget, comparison)

- Full content width; header row 42px, body rows 40px; font 10pt header / 11.25pt body.
- Header row fill `#0F172A` with white 700 text; **highlight column** header `#0F766E` and cells
  `#F0FDFA` with `#0F766E` 700 text (the "after / recommended" column).
- Rows: white fill, 1px bottom hairline `#E2E8F0`; no vertical gridlines, no zebra striping
  (optional ultra-light `#F8FAFC` banding for >6 rows).
- First column left-aligned 600 `#334155`; **numbers right-aligned with `tabular-nums`**;
  units in the cell or in the header (`단위: 원`), never repeated in every cell.
- Delta/improvement column 700 `#0F172A` (positive accent only if it is the key message).
- In PowerPoint, use table style **No Style, No Grid** and set every fill/border explicitly
  (§9 `_set_cell_border`).
- Footnote under the table: `※ …` 9pt `#64748B` — period, sample size, simulation basis.

### 6.7 Charts (if a slide needs one)

- 2D only; single accent series on `#E2E8F0` tracks/baseline. No 3D, no shadows, no gradient
  fills, no legends for a single series.
- Direct data labels on bars/points (11pt Bold `#0F172A`, tabular-nums); axis labels 9pt
  `#64748B`; remove gridlines except a 1px baseline.
- Bar charts: horizontal bars for Korean labels (long words), sorted descending; start at 0.
- Always state period + unit in the subtitle or footnote (`2026년 1~11월, 단위: 건`).

### 6.8 Roadmap / timeline

- 3–4 phases across a 1152px track; each phase = date range (10pt Bold accent-strong), phase
  name (14pt Bold navy), one-line deliverable (11pt body).
- Active/recommended phase: accent bar above the label + `#F0FDFA` tinted column; other phases
  neutral. Keep dates ISO-free in Korean style: `1~2월`, `2027년 상반기`, `8주차`.

### 6.9 Footer

- Rule: 1px `#E2E8F0` at y=652, full content width. Text y=662–684, 9.75pt `#64748B`.
- Left: `출처 · 2공장 2026년 1~11월 검사 로그(n=124,800건), 내부 시뮬레이션`.
- Right: `03 / 12` (600, `#475569`, tabular-nums, tracking 0.04em). Skip the page number only on
  the cover if the rest of the deck does; keep the cover source line.

---

## 7. Korean copy rules for 장표

- **Title = result + number + verb.** Good: `3단계 검증 체계로 라인별 리스크를 분리 대응합니다`,
  `6개월 뒤 최종 불량률을 1.4%에서 0.3%로 낮춥니다`. Bad: `추진 전략`, `기대 효과`, `개요`.
- **Endings:** 합니다체 (formal) for corporate proposals and reports; 해요체 only for internal
  culture decks or workshops. Keep verbs consistent across the deck.
- **Bullets:** noun/verb-stem phrases without trailing periods (`라인별 불량 유형 12종 코드화`),
  ≤ 2 lines each, parallel grammar. Start with the result or keyword, not "또한/그리고".
- **Numbers:** comma grouping (`1,234,000원`, no `₩`), percent without a space (`99.2%`),
  percentage points as `%p`, large units as `4.2억 원`, ranges `1.4% → 0.3%`, negative deltas
  with `−`. Every KPI shows **baseline + period** (`도입 전 87.5%`, `2026년 1~11월`).
- **English:** keep product/tech names as-is (`AI 비전`, `Baseline`, `KPI`); write Korean
  explanation first, English acronym in parentheses on first use.
- **No hype:** avoid `혁신적`, `압도적`, `최고`, `역대급`, exclamation marks, questions as
  titles. Let the numbers carry the claim.
- **Assumptions:** label simulations and estimates (`내부 시뮬레이션`, `사전 추정`) in the
  footnote and notes; never present a simulated value as a measured result.

---

## 8. HTML slide deck workflow (1280 × 720)

1. **Outline first.** Write every slide's action title as a full sentence, callout sentence,
   3 bullets max, and KPI list. If a slide cannot get a conclusion sentence, merge or drop it.
2. **HTML deck.** One `<section class="slide">` per slide, each exactly 1280 × 720, inside a
   plain document. Keep tokens in `:root` (use `--pp-*` names above).
3. **Preview board** (optional): stack slides on a neutral `#E8EDF3` board with a caption and
   render one PNG overview — that is how `examples/kr-proposal-pptx-demo.html` is built.
4. **Print CSS** for exact 16:9 PDF pages:

```css
@page { size: 13.333in 7.5in; margin: 0; }
@media print {
  html, body { background: #FFFFFF; }
  .slide { margin: 0; box-shadow: none; break-after: page; }
  .slide:last-child { break-after: auto; }
}
```

### Starter template (one content slide)

```html
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <link rel="stylesheet"
    href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
  <style>
    :root {
      --pp-ink-900:#0F172A; --pp-ink-700:#334155; --pp-ink-600:#475569; --pp-ink-500:#64748B;
      --pp-line:#E2E8F0; --pp-surface:#FFFFFF;
      --pp-accent:#0D9488; --pp-accent-strong:#0F766E; --pp-accent-soft:#F0FDFA;
      --pp-font:"Pretendard Variable",Pretendard,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;
    }
    @page { size: 13.333in 7.5in; margin: 0; }
    * { box-sizing: border-box; }
    html, body { margin: 0; padding: 0; background: #E8EDF3; }
    body { font-family: var(--pp-font); word-break: keep-all; overflow-wrap: anywhere;
           font-variant-numeric: tabular-nums; -webkit-font-smoothing: antialiased; }
    .slide { position: relative; width: 1280px; height: 720px; margin: 24px auto; overflow: hidden;
             background: var(--pp-surface); color: var(--pp-ink-900); letter-spacing: -0.01em; }
    .inner { position: absolute; inset: 0; padding: 44px 64px 36px; display: flex; flex-direction: column; }
    .kicker { display: inline-flex; align-items: center; gap: 10px; margin: 0;
              font-size: 15px; line-height: 20px; font-weight: 700; letter-spacing: 0.03em; color: var(--pp-accent-strong); }
    .kicker::before { content: ""; width: 8px; height: 8px; border-radius: 2px; background: var(--pp-accent); }
    h2 { margin: 12px 0 0; font-size: 37px; line-height: 48px; font-weight: 700;
         letter-spacing: -0.03em; color: var(--pp-ink-900); white-space: nowrap; }
    .callout { margin-top: 18px; min-height: 64px; padding: 13px 24px 13px 22px; display: flex; align-items: center; gap: 18px;
               background: var(--pp-accent-soft); border-left: 4px solid var(--pp-accent); border-radius: 0 10px 10px 0; }
    .callout b { flex: none; padding: 4px 11px; border-radius: 9999px; background: #FFFFFF; border: 1px solid #99F6E4;
                 font-size: 13.5px; line-height: 19px; font-weight: 700; color: var(--pp-accent-strong); }
    .callout p { margin: 0; font-size: 20px; line-height: 29px; font-weight: 600; color: var(--pp-ink-900); }
    .cards { margin-top: 22px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }
    .card { min-height: 364px; padding: 24px; display: flex; flex-direction: column;
            background: #FFFFFF; border: 1px solid var(--pp-line); border-radius: 16px; }
    .card.rec { border: 2px solid var(--pp-accent); background: linear-gradient(180deg, #F0FDFA, #FFFFFF 58%); padding: 23px; }
    .card h3 { margin: 12px 0 0; font-size: 22px; line-height: 30px; font-weight: 700; letter-spacing: -0.025em; }
    .card ul { margin: 13px 0 0; padding: 0; list-style: none; display: grid; gap: 9px; }
    .card li { position: relative; padding-left: 15px; font-size: 16px; line-height: 24px; font-weight: 500; color: var(--pp-ink-700); }
    .card li::before { content: ""; position: absolute; left: 2px; top: 9px; width: 6px; height: 6px; border-radius: 9999px; background: var(--pp-accent); }
    .card .kpi { margin-top: auto; padding-top: 15px; border-top: 1px solid var(--pp-line); }
    .card .kpi strong { display: block; font-size: 48px; line-height: 52px; font-weight: 800; letter-spacing: -0.03em; }
    .card .kpi span { display: block; font-size: 13.5px; line-height: 19px; font-weight: 600; color: var(--pp-ink-600); }
    .foot { margin-top: auto; padding-top: 13px; border-top: 1px solid var(--pp-line); display: flex; justify-content: space-between;
            font-size: 13px; line-height: 18px; font-weight: 500; color: var(--pp-ink-500); }
    .foot b { color: var(--pp-ink-600); letter-spacing: 0.04em; }
    @media print {
      html, body { background: #FFFFFF; }
      .slide { margin: 0; break-after: page; }
      .slide:last-child { break-after: auto; }
    }
  </style>
</head>
<body>
  <section class="slide">
    <div class="inner">
      <p class="kicker">02 · 추진 전략</p>
      <h2>3단계 검증 체계로 라인별 리스크를 분리 대응합니다</h2>
      <div class="callout">
        <b>핵심 요약</b>
        <p>육안 검사를 유지하고 AI 비전을 얹어, 초기 투자 부담을 낮추고 6개월 내 회수합니다.</p>
      </div>
      <div class="cards">
        <article class="card">
          <h3>검사 기준 표준화</h3>
          <ul><li>라인별 불량 유형 12종 코드화</li><li>육안 기준서·판정 편차 통일</li><li>8주간 기준선 측정</li></ul>
          <div class="kpi"><strong>32%↓</strong><span>판정 편차 감소</span></div>
        </article>
        <article class="card rec">
          <h3>AI 비전 검사 파일럿</h3>
          <ul><li>2공장 3개 라인 · 8주 병행</li><li>추론 0.2초 · 오검출률 1.8%</li><li>기존 육안 검사와 교차 검증</li></ul>
          <div class="kpi"><strong>99.2%</strong><span>불량 검출률 (목표)</span></div>
        </article>
        <article class="card">
          <h3>품질 대시보드 운영</h3>
          <ul><li>라인별 실시간 품질 지표</li><li>이상 징후 자동 알림·작업 지시</li><li>월간 품질 리뷰 자동화</li></ul>
          <div class="kpi"><strong>24%↓</strong><span>품질 리드타임 단축</span></div>
        </article>
      </div>
      <footer class="foot">
        <span>출처 · 2공장 2026년 1~11월 검사 로그(n=124,800건), 내부 시뮬레이션</span>
        <b>02 / 12</b>
      </footer>
    </div>
  </section>
</body>
</html>
```

### Print the deck to PDF (Playwright, headless Chromium)

```python
# pip install playwright && playwright install chromium
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 720})
    page.goto("file:///abs/path/deck.html", wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.pdf(
        path="deck.pdf",
        width="13.333in", height="7.5in",
        margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
        print_background=True,
        prefer_css_page_size=True,
    )
    browser.close()
```

- Verify: PDF page count == slide count and each page is 13.333 × 7.5 in (960 × 540 pt).
- `page.pdf()` works in headless Chromium only; `print_background=True` keeps fills.
- Chrome CLI alternative: `chrome --headless --print-to-pdf=deck.pdf --no-pdf-header-footer file:///…/deck.html`
  (requires the `@page` rule above).

---

## 9. Native editable `.pptx` with `python-pptx`

Use this path when the client or team must edit text in PowerPoint. Geometry uses the same
1280 × 720 px coordinates: `px(v) = Emu(round(v × 9525))`, type sizes in **pt** (not px).

### Setup & helpers

```python
# pip install python-pptx
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

EMU_PER_PX = 9525
px = lambda v: Emu(int(round(v * EMU_PER_PX)))          # 1280px → 13.333in

INK_900 = RGBColor.from_string("0F172A"); INK_800 = RGBColor.from_string("1E293B")
INK_700 = RGBColor.from_string("334155"); INK_600 = RGBColor.from_string("475569")
INK_500 = RGBColor.from_string("64748B"); LINE = RGBColor.from_string("E2E8F0")
SURFACE = RGBColor.from_string("FFFFFF"); CANVAS = RGBColor.from_string("F8FAFC")
ACCENT = RGBColor.from_string("0D9488"); ACCENT_STRONG = RGBColor.from_string("0F766E")
ACCENT_SOFT = RGBColor.from_string("F0FDFA"); ACCENT_TINT = RGBColor.from_string("CCFBF1")
ON_ACCENT = RGBColor.from_string("FFFFFF")
FONT = "Pretendard"                                      # or "Noto Sans KR" / "맑은 고딕"


def set_font(run, size, bold=False, color=INK_900, font=FONT, spc=None):
    """Font for Latin AND Korean: also set a:ea (East Asian) and a:cs."""
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", font)
    if spc is not None:                                  # letter-spacing, 1/100 pt (28pt × -0.03em → -84)
        rPr.set("spc", str(int(spc)))


def add_text(slide, x, y, w, h, paragraphs, size=12, bold=False, color=INK_900,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.2,
             space_after=0, font=FONT, spc=None):
    """paragraphs: str, or list of paragraphs; a paragraph is str or list of (text, overrides)."""
    box = slide.shapes.add_textbox(px(x), px(y), px(w), px(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    if isinstance(paragraphs, str):
        paragraphs = [paragraphs]
    for i, para in enumerate(paragraphs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after)
        runs = [(para, {})] if isinstance(para, str) else para
        for text, ov in runs:
            r = p.add_run(); r.text = text
            set_font(r, ov.get("size", size), ov.get("bold", bold),
                     ov.get("color", color), ov.get("font", font), ov.get("spc", spc))
    return box


def add_rect(slide, x, y, w, h, fill=None, line=None, line_w=0.75, radius=None):
    """Rectangle / rounded rectangle (radius in px), no inherited shadow, optional border."""
    shape = MSO_SHAPE.ROUNDED_RECTANGLE if radius is not None else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape, px(x), px(y), px(w), px(h))
    shp.shadow.inherit = False                           # removes theme shadow
    if fill is None: shp.fill.background()
    else: shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None: shp.line.fill.background()
    else: shp.line.color.rgb = line; shp.line.width = Pt(line_w)
    if radius is not None:
        shp.adjustments[0] = radius / min(w, h)          # corner radius / shorter side
    return shp


def new_deck():
    prs = Presentation()
    prs.slide_width, prs.slide_height = px(1280), px(720)   # 13.333 × 7.5 in — NOT the 4:3 default
    return prs


def blank(prs, bg=SURFACE):
    slide = prs.slides.add_slide(prs.slide_layouts[6])       # 6 = Blank
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = bg
    return slide


def add_action_header(slide, kicker, title, tag=""):
    add_rect(slide, 64, 50, 8, 8, fill=ACCENT, radius=2)
    add_text(slide, 82, 44, 700, 20, kicker, size=11.25, bold=True, color=ACCENT_STRONG, line_spacing=1.0)
    if tag:
        add_text(slide, 816, 44, 400, 20, tag, size=9.4, bold=True, color=INK_500,
                 align=PP_ALIGN.RIGHT, line_spacing=1.0, spc=75)
    add_text(slide, 64, 76, 1152, 48, title, size=28, bold=True, color=INK_900,
             line_spacing=1.25, spc=-84)


def add_callout(slide, text, y=142):
    add_rect(slide, 64, y, 1152, 64, fill=ACCENT_SOFT)
    add_rect(slide, 64, y, 4, 64, fill=ACCENT)
    add_rect(slide, 86, y + 18, 84, 28, fill=SURFACE, line=RGBColor.from_string("99F6E4"), radius=14)
    add_text(slide, 86, y + 22, 84, 20, "핵심 요약", size=10.1, bold=True, color=ACCENT_STRONG,
             align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_text(slide, 188, y, 1004, 64, text, size=15, bold=True, color=INK_900,
             anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.45, spc=-30)


def add_footer(slide, source, page):
    add_rect(slide, 64, 652, 1152, 1, fill=LINE)
    add_text(slide, 64, 662, 960, 22, source, size=9.75, color=INK_500, line_spacing=1.3)
    add_text(slide, 1016, 662, 200, 22, page, size=9.75, bold=True, color=INK_600,
             align=PP_ALIGN.RIGHT, line_spacing=1.3, spc=40)
```

### Example: 3-up strategy slide

```python
def slide_cards(prs):
    s = blank(prs)
    add_action_header(s, "02 · 추진 전략", "3단계 검증 체계로 라인별 리스크를 분리 대응합니다", "제안 전략")
    add_callout(s, "육안 검사를 유지하고 AI 비전을 얹어, 초기 투자 부담을 낮추고 6개월 내 회수합니다.")

    cards = [
        # step, tag, recommended, heading, bullets, number, unit, arrow, kpi label
        ("STEP 01", "기반 정비", False, "검사 기준 표준화",
         ["라인별 불량 유형 12종 코드화", "육안 기준서·판정 편차 통일", "8주간 기준선(Baseline) 측정"],
         "32", "%", "↓", "판정 편차 감소"),
        ("STEP 02", "권장안", True, "AI 비전 검사 파일럿",
         ["2공장 3개 라인 · 8주 병행", "추론 0.2초 · 오검출률 1.8%", "기존 육안 검사와 교차 검증"],
         "99.2", "%", "", "불량 검출률 (목표)"),
        ("STEP 03", "전사 확산", False, "품질 대시보드 운영",
         ["라인별 실시간 품질 지표", "이상 징후 자동 알림·작업 지시", "월간 품질 리뷰 리포트 자동화"],
         "24", "%", "↓", "품질 리드타임 단축"),
    ]
    cw, gap, top, ch = 370.67, 20, 228, 364
    for i, (step, tag, rec, heading, bullets, num, unit, direction, label) in enumerate(cards):
        x = 64 + i * (cw + gap)
        if rec:
            add_rect(s, x, top, cw, ch, fill=ACCENT_SOFT, line=ACCENT, line_w=1.5, radius=16)
            add_rect(s, x + 270, top + 24, 76, 24, fill=ACCENT_STRONG, radius=12)
            add_text(s, x + 270, top + 28, 76, 16, "권장안", size=8.6, bold=True, color=ON_ACCENT,
                     align=PP_ALIGN.CENTER, line_spacing=1.0)
        else:
            add_rect(s, x, top, cw, ch, fill=SURFACE, line=LINE, line_w=1, radius=16)
            add_rect(s, x + 280, top + 24, 66, 24, fill=CANVAS, line=LINE, line_w=0.75, radius=12)
            add_text(s, x + 280, top + 28, 66, 16, tag, size=8.6, bold=True, color=INK_600,
                     align=PP_ALIGN.CENTER, line_spacing=1.0)
        add_text(s, x + 24, top + 27, 200, 18, step, size=9.4, bold=True, color=ACCENT_STRONG,
                 line_spacing=1.0, spc=75)
        add_text(s, x + 24, top + 60, cw - 48, 30, heading, size=16.5, bold=True, color=INK_900,
                 line_spacing=1.3, spc=-41)
        paras = [[("•  ", {"color": ACCENT, "bold": True}), (b, {})] for b in bullets]
        add_text(s, x + 24, top + 102, cw - 48, 96, paras, size=12, color=INK_700,
                 line_spacing=1.45, space_after=5)
        add_rect(s, x + 24, top + 258, cw - 48, 1, fill=ACCENT_TINT if rec else LINE)
        num_color = ACCENT_STRONG if rec else INK_900
        runs = [(num, {"size": 36, "color": num_color}), (unit, {"size": 17.25, "color": num_color})]
        if direction:
            runs.append((f" {direction}", {"size": 21, "color": ACCENT_STRONG}))
        add_text(s, x + 24, top + 270, cw - 48, 46, [runs], bold=True, color=num_color,
                 line_spacing=1.05, spc=-60)
        add_text(s, x + 24, top + 318, cw - 48, 20, label, size=10.1, bold=True, color=INK_600,
                 line_spacing=1.2)

    add_text(s, 64, 604, 1000, 20, "※ STEP 02는 8주 파일럿에서 KPI 달성 시 STEP 03으로 확산합니다.",
             size=9.4, color=INK_500, line_spacing=1.3)
    add_footer(s, "출처 · 2026년 2공장 파일럿 사전 시뮬레이션(내부), 검사 로그 n=124,800건", "02 / 12")
    s.notes_slide.notes_text_frame.text = "추진 전략 · 핵심 메시지: 3단계 검증 체계로 리스크 분리. 권장안은 STEP 02."
```

For the cover and KPI+table slides, reuse the same helpers; the table uses the cell-border
helper below and table style **No Style, No Grid** (so PowerPoint does not paint its blue
default banding).

```python
NO_STYLE_NO_GRID = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"


def set_cell_border(cell, edges="B", color="E2E8F0", width=9525):
    """Explicit cell borders (width in EMU, 9525 = 0.75pt). Insert at index 0 to keep schema order."""
    tcPr = cell._tc.get_or_add_tcPr()
    for edge in ("L", "R", "T", "B"):
        for el in tcPr.findall(qn(f"a:ln{edge}")):
            tcPr.remove(el)
    for edge in ("B", "T", "R", "L"):                    # reverse insert → L, R, T, B
        if edge not in edges:
            continue
        ln = etree.Element(qn(f"a:ln{edge}"))
        ln.set("w", str(width)); ln.set("cap", "flat"); ln.set("cmpd", "sng"); ln.set("algn", "ctr")
        fill = etree.SubElement(ln, qn("a:solidFill"))
        etree.SubElement(fill, qn("a:srgbClr")).set("val", color)
        etree.SubElement(ln, qn("a:prstDash")).set("val", "solid")
        tcPr.insert(0, ln)


def add_table(slide, rows, col_widths, x=64, y=388, header_h=42, row_h=40, hl_col=2):
    shape = slide.shapes.add_table(len(rows), len(col_widths), px(x), px(y),
                                   px(sum(col_widths)), px(header_h + (len(rows) - 1) * row_h))
    tbl = shape.table
    tbl.first_row = True
    tbl.horz_banding = False
    style = tbl._tbl.tblPr.find(qn("a:tableStyleId"))
    if style is not None:
        style.text = NO_STYLE_NO_GRID
    for c, w in enumerate(col_widths):
        tbl.columns[c].width = px(w)
    tbl.rows[0].height = px(header_h)
    for r in range(1, len(rows)):
        tbl.rows[r].height = px(row_h)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = px(20)
            cell.margin_top = cell.margin_bottom = px(0)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r == 0:
                cell.fill.fore_color.rgb = ACCENT_STRONG if c == hl_col else INK_900
            else:
                cell.fill.fore_color.rgb = ACCENT_SOFT if c == hl_col else SURFACE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT if c > 0 else PP_ALIGN.LEFT
            p.line_spacing = 1.2
            run = p.add_run(); run.text = val
            if r == 0:
                set_font(run, 10.1, True, ON_ACCENT)
            elif c == hl_col:
                set_font(run, 11.25, True, ACCENT_STRONG)
            elif c == 3:
                set_font(run, 11.25, True, INK_900)
            elif c == 0:
                set_font(run, 11.25, True, INK_700)
            else:
                set_font(run, 11.25, False, INK_800)
            if r > 0:
                set_cell_border(cell, "B", "E2E8F0")
    return tbl
```

**python-pptx gotchas**

- `Presentation()` is 4:3 by default — set `slide_width` / `slide_height` first.
- `run.font.name` sets only the Latin typeface; Korean text needs `a:ea` (and `a:cs`) — use
  `set_font()` or Hangul renders in the theme font.
- Shapes inherit theme shadows; set `shp.shadow.inherit = False`, and `shp.line.fill.background()`
  for borderless fills.
- Rounded-rectangle radius is a fraction of the shorter side (`shp.adjustments[0] = radius / min(w, h)`).
- Tables inherit the default "Medium Style 2 – Accent 1" blue style; switch to
  "No Style, No Grid" and set fills + borders explicitly.
- PowerPoint has no `word-break: keep-all`; keep text short and insert explicit line breaks
  (`add_paragraph`) at phrase boundaries. Keep boxes generously wide (≥ 1.5× the longest phrase).
- Put speaker notes (`slide.notes_slide.notes_text_frame.text`) with the slide's core message
  and source — useful for review and for anyone rebuilding the deck.

### Embedding the HTML deck into `.pptx` (pixel-perfect fallback)

When the recipient needs a `.pptx` file but not editability:

```python
# 1) per-slide PNGs from the HTML deck (device_scale_factor=2 → 2560 × 1440 each)
ctx = browser.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=2)
page = ctx.new_page()
page.goto("file:///abs/path/deck.html", wait_until="networkidle")
page.evaluate("document.fonts.ready")
for i, el in enumerate(page.query_selector_all(".slide"), 1):
    el.screenshot(path=f"slides/slide-{i:02d}.png")

# 2) one full-bleed picture per slide + speaker notes
from pptx import Presentation
from pptx.util import Emu
prs = Presentation()
prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)   # 13.333 × 7.5 in
for i in range(1, 13):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.shapes.add_picture(f"slides/slide-{i:02d}.png", 0, 0, prs.slide_width, prs.slide_height)
    s.notes_slide.notes_text_frame.text = notes[i - 1]     # title + source
prs.save("deck.pptx")
```

- Pros: exact typography, gradients and shadows preserved on every machine.
- Cons: text is not editable. For hybrid, add editable text boxes on top of a background image
  without the text layer — only when the client explicitly asks for editing.
- PowerPoint does not natively convert PDF into editable slides; third-party converters
  (e.g., Acrobat "Export PDF to PowerPoint") only approximate layouts. Prefer §9 native
  generation when editability matters.

---

## 10. Output contract

Deliver the files plus a short report:

```text
deck/
├── slides.html (or index.html)   ← 1280 × 720 HTML slides, tokens in :root
├── deck.pdf                      ← 16:9 PDF, one slide per page (13.333 × 7.5 in)
├── deck.pptx                     ← editable python-pptx deck (or picture-embedded), 16:9
├── preview.png                   ← 2x overview of the slides (optional)
└── notes.md                      ← per-slide title, callout, KPI, source, assumptions
```

Report back with:

1. **Slide count & structure** — slide number → archetype → action title.
2. **Palette & accent** — which accent theme was chosen; fonts used; fallback named.
3. **Data basis** — which numbers are measured vs simulated/estimated; sources.
4. **Checks** — the §12 checklist measured (slide 1280×720, overflow 0, contrast minimum,
   PDF page count, PPTX reopened with N slides).
5. **Files & paths** — HTML, PDF, PPTX, preview PNG; what is editable and what is not.

---

## 11. Validation checklist (run before delivering)

**HTML / PDF**

- [ ] Every `.slide` is exactly **1280 × 720**; `scrollWidth == 1280`, `scrollHeight == 720`;
      no child extends past the slide bounds.
- [ ] **Pretendard loaded** — `document.fonts.check('700 37px "Pretendard Variable"')` is true;
      fallback stack present.
- [ ] **No overflow/clipping** — no clipped text, no overlapping text leaves, no `nowrap` title
      wider than its box (measure with Playwright `getBoundingClientRect`).
- [ ] Action title is a conclusion sentence, 24–28pt Bold, ≤ 2 lines; no noun-phrase titles.
- [ ] Callout bar present under the title; one sentence.
- [ ] **Bullets ≤ 3** per card/slide; no paragraph > 2 lines; KPI numbers 36–48pt tabular-nums.
- [ ] Korean typography: `word-break: keep-all`, tracking `-0.02 ~ -0.03em` on headings, no
      mid-word breaks, no one-syllable orphans.
- [ ] **Contrast WCAG AA** — body ≥ 4.5:1, large text ≥ 3:1; white on accent uses `#0F766E`
      (not `#0D9488`); `#64748B` captions ≥ 9pt on white or `#F8FAFC`.
- [ ] **ONE accent** (emerald / cyan / indigo); no saturated political red/blue; no red-vs-blue
      card split; background `#FFFFFF` or `#F8FAFC` (dark cover `#0F172A` allowed).
- [ ] Every content slide has source line (`출처 · …`) and page number (`03 / 12`); cover has
      date, client, team.
- [ ] Numbers formatted the Korean way: `99.2%`, `1,200건`, `4.2억 원`, `1,234,000원` (no ₩),
      `+11.7%p`, `−64%`, baselines and periods stated.
- [ ] PDF: page count == slide count; each page 13.333 × 7.5 in (960 × 540 pt); backgrounds
      printed (`print_background=True`).

**PPTX**

- [ ] Slide size is 16:9 (12,192,000 × 6,858,000 EMU) — not the 4:3 default.
- [ ] Every run has `a:latin` **and** `a:ea` typefaces set; no Hangul falling back to the theme
      font.
- [ ] Tables use No Style, No Grid with explicit fills and hairlines; numbers right-aligned.
- [ ] Text boxes do not overflow in PowerPoint: preview-export PDF/PNG if possible, or keep
      generous margins (2 lines of slack in every heading/body box).
- [ ] Speaker notes carry the slide's core message + source.
- [ ] File reopens cleanly with `Presentation(path)` — slide count and shape count match.

---

## 12. Don'ts

- Don't use **4:3** or forget to set slide size in `python-pptx`.
- Don't title slides with nouns (`현황`, `전략`, `기대 효과`) — write the conclusion sentence.
- Don't paste paragraphs or 5+ bullets; don't shrink body text below 12pt (16px) to fit.
- Don't put two conclusions on one slide; split it.
- Don't use Office default blue (`#4472C4`), Calibri, beveled table styles, 3D charts, shadows,
  gradients on content cards, WordArt, clip art, or emoji in headings.
- Don't use saturated political red/blue as dominant colors or stage red-vs-blue comparisons;
  red `#B91C1C` only for a labelled negative delta.
- Don't mix two accents (e.g., emerald and indigo) or 4+ colors on a slide.
- Don't set `word-break: break-all` or justify Korean text; don't rely on default font metrics
  for Hangul.
- Don't put `₩` / `KRW` before amounts; don't leave units off KPI numbers; don't present
  simulated values as measured.
- Don't hand over a `.pptx` without East Asian fonts set, and don't claim a PDF→PPTX conversion
  is lossless.
