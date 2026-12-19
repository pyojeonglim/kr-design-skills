---
name: Toss Clean UI
slug: toss-clean-ui
version: "1.2"
category: fintech-app
description: "A crisp Korean fintech app UI system (v1.2): cool-grey #F2F4F6 canvas, shadowless white 24px cards with generous 24px padding, plain header icons, underline tabs, 1,234,000원 Pretendard amounts, colorful emoji/3D category symbols on soft grey circles, slim capsule chart bars, friendly 해요체 microcopy, and a flat 54px blue CTA."
license: MIT
# Independent design interpretation. Not affiliated with, endorsed by, or copied from Toss.
colors:
  primary: "#3182F6"
  primary-pressed: "#1B64DA"
  primary-soft: "#E8F3FF"
  on-primary: "#FFFFFF"
  ink: "#191F28"
  ink-secondary: "#4E5968"
  ink-tertiary: "#6B7684"
  ink-disabled: "#B0B8C1"
  canvas: "#F2F4F6"
  card: "#FFFFFF"
  icon-circle: "#F2F4F6"
  fill: "#E5E8EB"
  divider: "#E5E8EB"
  success: "#00B87C"
  success-ink: "#00A56E"
  warning: "#FF9500"
  danger: "#F04452"

typography:
  font-sans: "Pretendard Variable, Pretendard, -apple-system, BlinkMacSystemFont, Apple SD Gothic Neo, Noto Sans KR, Malgun Gothic, sans-serif"
  font-numeric: "Pretendard Variable, Pretendard, Roboto, sans-serif"
  font-symbol: "Apple Color Emoji, Noto Color Emoji, Segoe UI Emoji, sans-serif"
  title:
    size: 24px
    lineHeight: 32px
    weight: 700
    tracking: -0.03em
  heading:
    size: 18px
    lineHeight: 26px
    weight: 700
    tracking: -0.02em
  subheading:
    size: 17px
    lineHeight: 22px
    weight: 600
    tracking: -0.01em
  body:
    size: 15px
    lineHeight: 22px
    weight: 500
    tracking: -0.01em
  body-sm:
    size: 14px
    lineHeight: 20px
    weight: 500
    tracking: -0.01em
  caption:
    size: 13px
    lineHeight: 18px
    weight: 500
    tracking: 0
  micro:
    size: 12px
    lineHeight: 16px
    weight: 600
    tracking: 0
  amount:
    size: 32px
    lineHeight: 40px
    weight: 700
    tracking: -0.03em
    numeric: tabular-nums
  amount-sm:
    size: 28px
    lineHeight: 36px
    weight: 700
    tracking: -0.03em
    numeric: tabular-nums
  amount-unit:
    size: 24px
    lineHeight: 36px
    weight: 700
    tracking: -0.02em

spacing:
  base: 8px
  "0": 0px
  "1": 4px
  "2": 8px
  "3": 12px
  "4": 16px
  "5": 20px
  "6": 24px
  "8": 32px
  "10": 40px
  "12": 48px
  "16": 64px
  screen-gutter: 20px
  card-padding: 24px
  card-gap: 12px
  section-gap: 24px
  list-row-min: 60px
  cta-height: 54px
  symbol-size: 44px

rounded:
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  card: 24px
  sheet: 28px
  full: 9999px

elevation:
  card: none
  button: none
  bar: none
  sheet: "0 -8px 24px rgba(0, 0, 0, 0.06)"
  dialog: "0 8px 24px rgba(25, 31, 40, 0.10)"
  toast: "0 4px 14px rgba(25, 31, 40, 0.12)"

motion:
  fast: 120ms
  base: 200ms
  slow: 320ms
  easing: "cubic-bezier(0.2, 0, 0, 1)"

breakpoints:
  mobile: 360px
  iphone-frame: 390px
  app-column: 480px
  tablet: 768px
  desktop: 1120px
---

# Toss Clean UI — DESIGN.md (v1.2)

> An independent, drop-in design system for Korean fintech-style product UI.
> Not affiliated with Toss. It captures the public "clean Korean fintech" aesthetic:
> a cool-grey canvas, shadowless white cards with generous padding, plain header icons,
> underline tabs, `1,234,000원` numbers, colorful emoji/3D category symbols, slim capsule
> charts, friendly 해요체 copy, and one flat blue action at the bottom of the thumb zone.

Coding agents (Codex, Claude Code, Cursor, ChatGPT) should read this whole file before
generating any UI. When a rule here conflicts with a generic template, **this file wins**.

> **v1.2 — calibrated against real Toss app screenshots.** The look was matched
> proportion-by-proportion against official Toss App Store screenshots (Toss 홈, 토스증권 홈,
> 혜택, 토스페이, 대출; App Store id 839333328) and `examples/toss-clean-ui-demo.html`.
> What makes it "Toss" and not a generic budget-book app:
> - `#F2F4F6` canvas + **shadowless, borderless** white `24px` cards with **24px padding**
> - **plain** thin header icons directly on the canvas — no circular white buttons, no shadows
> - **underline tabs** (토스증권 홈 · 토스페이 style), not pill filter chips
> - **colorful emoji / 3D symbols** inside soft `#F2F4F6` circles; **no linear stroke icons**
>   and **no progress bars** under list rows
> - amounts `1,234,000원` at 32px/700 with an inline grey `›`; deltas as colored text
> - chart = **slim 8px capsule bars** (`#E5E8EB` idle, `#3182F6` current) + one clean value label
> - hierarchy from **whitespace and 700 vs 500 weight contrast**, not from shadows or lines

---

## 1. Design Principles

1. **One screen, one decision.** Every view answers a single question ("이번 달 얼마 썼지?").
   Secondary options are quiet text buttons, not extra primary buttons.
2. **Numbers first, in Korean.** Amounts are the largest type on the card and are always
   written `1,234,000원` — comma-grouped, tabular numerals, `원` attached to the number.
3. **Plane contrast, not shadows.** The page is `#F2F4F6`; cards are pure `#FFFFFF` with
   `24px` radius and **no border, no box-shadow**. Whitespace separates everything else.
4. **Whitespace is the layout.** 24px card padding, 60px+ list rows, no row dividers. When a
   screen feels crowded, remove an element — do not shrink the margins.
5. **Two weights carry the hierarchy.** 700 for amounts, titles and the active tab; 500 for
   labels, metadata and helper copy; 600 for list-row titles and button labels. Color changes
   are secondary to weight and size contrast.
6. **Alive symbols, not icon walls.** Use one colorful emoji / 3D-style symbol per category
   (on a soft grey circle) — never a column of linear stroke icons, never progress bars
   under every row.
7. **One accent for action.** `#3182F6` is the primary button, active chart bar and links.
   Positive saving copy uses `#00A56E`; everything else is ink or grey.
8. **Talk like a person.** Copy is friendly 해요체 ("지난달보다 120,000원 덜 썼어요",
   "가장 많이 쓴 날은 토요일이에요"), never stiff noun labels or hype.
9. **Thumb-first.** Design on a 390×844 column. The single CTA is a flat 54px blue button
   floating over a soft canvas gradient at the bottom, above the home indicator.

---

## 2. Color

| Token | Hex | Use |
|---|---|---|
| `primary` | `#3182F6` | Primary button, active chart bar, links, focus ring |
| `primary-pressed` | `#1B64DA` | Pressed primary |
| `primary-soft` | `#E8F3FF` | Rare soft blue tile / info tint |
| `on-primary` | `#FFFFFF` | Text/icon on primary |
| `ink` | `#191F28` | Titles, amounts, primary text, active tab + underline |
| `ink-secondary` | `#4E5968` | Body copy, descriptions |
| `ink-tertiary` | `#6B7684` | Labels, metadata, inactive header icons, inactive tabs |
| `ink-disabled` | `#B0B8C1` | Faint chevrons, disabled text and icons |
| `canvas` | `#F2F4F6` | App page background (cool grey) |
| `card` | `#FFFFFF` | Cards, sheets — borderless, shadowless |
| `icon-circle` | `#F2F4F6` | Soft circle behind an emoji/3D category symbol |
| `fill` | `#E5E8EB` | Inactive chart bars, skeletons, inert fills |
| `divider` | `#E5E8EB` | Tab hairline, input hairline, rare separator |
| `success` / `success-ink` | `#00B87C` / `#00A56E` | Savings delta text ("120,000원 덜 썼어요") |
| `warning` | `#FF9500` | Pending, caution |
| `danger` | `#F04452` | Errors, destructive text, increase delta (text only) |

**Rules**

- No rainbow palettes, no gradients (except the bottom CTA fade), no glassmorphism, no neon.
- The only saturated color areas allowed are the emoji/3D category symbols (small, 24–28px)
  and the single `#3182F6` button or active bar.
- `danger` is for text, icons, and hairline borders; solid `danger` fills only inside a
  destructive confirmation modal.
- Contrast: `ink-tertiary` on `canvas`/`card` is the lightest allowed body text. Never put
  `ink-tertiary` below 13px.
- Dark mode is out of scope. If needed, invert surfaces to `#17171C / #202027` and keep the
  same blue accent.

---

## 3. Typography & Korean Number Format

**Family:** `Pretendard Variable` → `Pretendard` → `-apple-system` → `Apple SD Gothic Neo` →
`Noto Sans KR` → `Malgun Gothic`. **Pretendard must actually load** — add the variable web
font stylesheet in `<head>` before any other CSS:

```html
<link rel="stylesheet"
  href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
```

```css
font-family: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont,
  "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
word-break: keep-all;      /* never break a Korean word mid-syllable */
overflow-wrap: anywhere;   /* only for long URLs / emails */
text-wrap: balance;        /* headlines */
font-feature-settings: "tnum" 1;
```

**Scale (mobile default)**

| Style | Size / Line | Weight | Tracking | Use |
|---|---|---|---|---|
| Title | 24 / 32 | 700 | -0.03em | Screen title ("이번 달 소비") |
| Heading | 18 / 26 | 700 | -0.02em | Card heading ("카테고리별 소비") |
| Subheading | 17 / 22 | 600 | -0.01em | List item title, row amount 700 |
| Body | 15 / 22 | 500 | -0.01em | Tabs, body copy |
| Body-sm | 14 / 20 | 500 | -0.01em | Labels, "전체 보기", helper text |
| Caption | 13 / 18 | 500 | 0 | Metadata, chart caption |
| Micro | 12 / 16 | 600 | 0 | Chart value, chart labels, pill tags |
| **Amount** | **32 / 40** | **700** | **-0.03em** | **Hero currency value** |
| Amount-sm | 28 / 36 | 700 | -0.03em | Secondary hero amount |
| Amount-unit | 24 / 36 | 700 | -0.02em | The `원` suffix (≈ 0.75em of the number) |

**Korean money format (mandatory)**

- Write **`1,234,000원`** — comma separator, no decimals, `원` suffix. **Do not use the `₩`
  symbol** (`₩1,234,000` ❌) in Korean consumer UI.
- The number carries the weight: `font-size: 32px; font-weight: 700; letter-spacing: -0.03em;
  font-variant-numeric: tabular-nums;`. The `원` sits immediately after the last digit with no
  space, slightly smaller (`0.75em`, ~24px) and the same 700 weight, baseline-aligned:

```html
<p class="amount">1,234,000<span class="amount-unit">원</span></p>
```

```css
.amount { font-size: 32px; line-height: 40px; font-weight: 700; letter-spacing: -0.03em;
  font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1; }
.amount-unit { font-size: 24px; line-height: 36px; font-weight: 700; letter-spacing: -0.02em; }
```

- Negative amounts: `-12,000원`. Deltas in copy: `120,000원 덜 썼어요` / `+90,432원 (7.2%)`.
- Dates: `12월 20일 (일)` or `2026. 12. 20.` — pick one style per product.
- **All** amounts, dates, counts, percentages and chart labels use `tabular-nums`.
- Body text is never smaller than 13px; weight 400 is used sparingly (long paragraphs).
- Line-height for Hangul body copy is 1.45–1.55. Never letter-space Korean positively;
  allowed range: `-0.03em` to `0`.

---

## 4. Surface & Elevation (the Toss core)

**Flat planes. No borders. No shadows.** This is what separates a real Toss screen from a
generic budget/ledger app.

- **Canvas:** the app/page background is always `#F2F4F6` (cool grey).
- **Card:** `#FFFFFF`, `border-radius: 24px`, **`padding: 24px`**, `border: none`,
  **`box-shadow: none`**. The white-on-grey plane contrast alone separates the card.
- **Never** draw a 1px grey outline around a card or list, and never add a drop shadow to a
  card, chip, tab, header icon or button. Shadows exist only for overlays (sheet, dialog, toast).
- **Dividers:** avoid them inside cards — rows are separated by whitespace (8–10px vertical
  padding plus a 44px symbol). A 1px `#E5E8EB` hairline is allowed only under underline tabs,
  under an input, or between major sections of a sheet.
- **Radii:** cards `24px`; primary button `16px`; nested blocks `16px`; inputs `14px`;
  icon circles `9999px` (44–48px); pill tags `9999px`; sheets `28px` top corners.
- **Nested blocks:** when a grey block is needed inside a white card (e.g. a preview or an
  input), use `#F2F4F6` with radius 16px and no border.
- **Padding discipline:** card padding is always 24px (sides and top), regardless of how much
  content is inside. If content no longer fits, remove an element — never cut padding.

```text
┌─────────────────────────────────────┐  ← canvas #F2F4F6
│ ‹            ⌕   ♧                 │  ← plain icons, no circle bg, no shadow
│ 이번 달 소비                         │  ← Title 24/700
│ 전체   카드   계좌   이체            │  ← underline tabs (2px ink bar)
│ ──────────────────────────────────  │
│ ╭─────────────────────────────────╮ │
│ │ (radius 24, no shadow, pad 24)  │ │  ← card #FFFFFF
│ │ 이번 달 카드값     ↓120,000원 …  │ │
│ │ 1,234,000원 ›                   │ │  ← 32/700 + faint chevron
│ │ 가장 많이 쓴 날은 토요일이에요    │ │
│ │                                 │ │
│ │ ▕ ▕ ▕ ▕ ▕ ▐  ← slim 8px bars    │ │
│ ╰─────────────────────────────────╯ │
│ ╭─────────────────────────────────╮ │
│ │ 카테고리별 소비          전체 보기 ›│
│ │ (🍔) 식비         482,000원 ›   │ │  ← 44px grey circle + emoji
│ │      14건 · 39%                 │ │
│ ╰─────────────────────────────────╯ │
│      ░░░ soft gradient fade ░░░     │
│  ┌───────────────────────────────┐  │
│  │        내역 확인하기           │  │  ← flat #3182F6, 54px, r16
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
```

---

## 5. Layout, Header & Navigation

- **8px grid.** Spacing is a multiple of 4px; rhythm is 4/8/12/16/20/24/32/40/48.
- **Reference frame:** 390×844 (iPhone 14 class). Status bar 48–54px, nav row 42–44px,
  home indicator zone 34px.
- **Screen padding:** side gutter **20px**; card padding **24px**; card gap **12px**.
- **Status bar:** time `9:41` left, signal/wifi/battery icons right, ink on canvas.
- **Header (app bar):** **plain icons only** — a thin dark back chevron (`#191F28`, 26px,
  ~2px stroke) at the left, and grey outline action icons (`#6B7684`, 24px, search / bell /
  menu) at the right. **Never** put circular white backgrounds or shadows behind header icons.
- **Screen title:** `24px / 700 / -0.03em`, left-aligned, 24px from the screen edge.
- **Category tabs:** use **underline tabs** — 15px text, inactive `#6B7684` weight 600,
  active `#191F28` weight 700 with a 2px `#191F28` underline sitting on a full-width
  1px `#E5E8EB` hairline; 24px gap between tabs. Do not use filled pill chips in the top bar.
  (A segmented toggle — `#E5E8EB` container, white active pill, height 44px, radius 14px —
  is reserved for switching a single setting, not for navigation.)
- **Sticky/floating footer CTA:** fixed to the bottom, full width minus 40px gutters,
  `height: 54px`, `border-radius: 16px`, flat `background: #3182F6`, no shadow, label
  17px/600 white. It sits above a **gradient fade dock** (`linear-gradient(180deg,
  rgba(242,244,246,0) 0%, rgba(242,244,246,.92) 34%, #F2F4F6 58%)`, ~22–28px fade) so
  content dissolves softly behind it. Reserve 34px home-indicator space below the button.
- **Touch targets:** minimum 44×44px for every tappable element; list rows are 60px minimum.
- **Desktop/web:** center the 390px app column as a rounded phone frame on a soft grey stage;
  for dashboards use a 12-column grid, 1120px max width, 24px gutters, left nav 240px.

---

## 6. Tone & Microcopy (토스 톤앤매너)

Write every label and insight in **friendly 해요체**, describing what the number *means* to
the person. Toss's screens feel human because sentences replace nouns.

| Stiff / wireframe ❌ | Friendly 해요체 ✅ |
|---|---|
| 지난달 대비 120,000원 절감 | 지난달보다 120,000원 덜 썼어요 |
| 주간 최다 지출 요일: 토요일 | 가장 많이 쓴 날은 토요일이에요 |
| 예산 소진율 82% | 이번 달 예산의 82%를 썼어요 |
| 거래 내역 없음 | 아직 쓴 내역이 없어요 |
| 월평균 대비 +8% | 지난달보다 조금 더 썼어요 |
| 구독 서비스 결제 5건 | 구독에 148,000원 썼어요 |

**Rules**

- Insight lines describe the person's month in one short sentence, 해요체, present tense.
- Numbers inside copy keep commas and `원` (`120,000원`), never `₩`.
- Button labels are short verb phrases: `내역 확인하기`, `리포트 받기`, `용돈 보내기`.
- Section headers may be concise nouns (`카테고리별 소비`, `최근 6개월 소비`).
- No emoji in copy sentences (emoji are reserved for category symbols), no exclamation
  stacks, no hype ("역대급", "충격", "미쳤다").
- One idea per line. If a sentence needs a comma to breathe, make it two lines.

---

## 7. Symbols & Data Visuals

### 7.1 Category symbol + list row (Toss 혜택 · 토스증권 style)

- **Symbol:** a **44–48px circle** in `#F2F4F6` holding a **colorful emoji or 3D-style glossy
  icon** at 24–28px (🍔 식비, 🛍️ 쇼핑, 🚌 교통, 🎬 구독, ...). Emoji stack:
  `"Apple Color Emoji", "Noto Color Emoji", "Segoe UI Emoji"`.
- **No linear stroke icons** for categories. No tinted square badges everywhere. If a product
  cannot use emoji, fall back to a clean pastel circle with a single solid color glyph — still
  one soft circle, not an outlined icon box.
- **No progress bars under list rows.** Bars under every category read as an old ledger app.
  (A progress bar/ring is allowed only on a dedicated goal or budget card.)
- **Row anatomy** (60px min-height, 8px vertical padding, **no divider**):
  - `44px` circle symbol
  - `14px` gap
  - two-line text: name `17px / 600 / ink` · meta `13.5px / 500 / ink-tertiary` (`14건 · 39%`)
  - right-aligned amount `17px / 700 / ink / tabular-nums` (`482,000원`)
  - faint `›` chevron `16px`, `#B0B8C1`, at the far right
- Card header row: heading `18px/700` on the left, quiet `전체 보기 ›` (`14px/500`,
  `#6B7684`) on the right. No extra icons on the right of each row beyond the faint chevron.

### 7.2 Summary amount & delta

- Label (`14px/500`, `#6B7684`) top-left: `이번 달 카드값`.
- Amount `32px / 700 / -0.03em` with a faint inline `›` (22px, `#B0B8C1`) right after it —
  the Toss "내 투자 4,000,000원 ›" pattern.
- Delta as **colored text, not a badge**: green `#00A56E` with a small down arrow for savings
  (`↓ 120,000원 덜 썼어요`, 13px/600), or `#F04452` for an increase — placed top-right of the
  summary card or directly under the amount.
- One grey 해요체 insight line under the amount (`14px/500`, `#6B7684`):
  `가장 많이 쓴 날은 토요일이에요`.

### 7.3 Slim capsule chart (monthly/weekly)

- 6–7 bars, **8px wide**, `border-radius: 9999px`, centered in equal columns across the card
  width; max height 40–48px.
- Idle bars `#E5E8EB`; the current period `#3182F6`.
- **One clean value label** above the current bar — just text, `12px / 600 / ink`,
  `tabular-nums` (`1,234,000원`). **No dark speech-bubble callouts, no chunky square bars,
  no gridlines, no gradients.**
- Caption row above the chart: `최근 6개월 소비` left, `월평균 1,162,000원` right
  (`13px/500`, `#6B7684`).
- Month labels below (`12px/500`, `#6B7684`), current month `#191F28` weight 700.
- Animate bars from 0 with a 320ms ease-out; respect `prefers-reduced-motion`.

---

## 8. Components

### 8.1 Button

| Variant | Height | Radius | Background | Text | When |
|---|---|---|---|---|---|
| Primary (mobile, full-width) | **54px** | **16px** | `primary` (`#3182F6`) | 17px / 600 / white | One per screen, floating dock |
| Primary (inline) | 44px | 14px | `primary` | 16px / 600 / white | inline call to action |
| Secondary | 54px / 44px | 16px / 14px | `#F2F4F6` | 16px / 600 / `ink` or `ink-secondary` | alternative action |
| Text | 44px | 8px | transparent | 15px / 600 / `ink-secondary` | "나중에", "전체 보기" |
| Danger | 54px | 16px | `danger` | white | Confirmation modal only |

- **Flat**: no box-shadow on buttons. Disabled: `#E5E8EB` background, `#B0B8C1` text.
- Focus ring: `2px solid #3182F6`, `outline-offset: 2px`.

### 8.2 Floating bottom CTA dock

- Container across the bottom, background linear-gradient fade from transparent canvas to
  solid `#F2F4F6` over ~22–28px so scrolled content dissolves behind it. No top border, no
  white bar, no shadow.
- Inside: 20px side padding, 54px `#3182F6` button, radius 16px, label centered 17/600.
- Below the button: the 134×5px dark home-indicator pill centered in the bottom safe area.
- Content scroll container gets `padding-bottom: 112–120px` so the last row clears the dock.

### 8.3 Card

White container for one idea: `#FFFFFF`, radius `24px`, padding `24px`, **no border, no
shadow**. At most one primary action per card. Use whitespace between groups instead of
inner rules.

### 8.4 List row

See §7.1. 60px min-height, 44px circle symbol + two-line text + right bold amount + faint
chevron, 8px vertical padding, no dividers, whole row is a tap target.

### 8.5 Input

Height 52px, fill `#F2F4F6`, radius 14px, no border, 16px text in `ink`, placeholder
`#6B7684`. Focus: 2px `primary` ring. Error: 1.5px `danger` underline + 13px message.
Numeric inputs use `inputmode="decimal"` and comma format.

### 8.6 Bottom sheet / dialog

Sheet: `#FFFFFF`, top radius 28px, drag handle 36×4px `#D1D6DB`, title `18–20px/700`,
`padding-bottom: env(safe-area-inset-bottom)`. Dialog: 320px max width, radius 24px.
Backdrop `rgba(0,0,0,0.5)`, 200ms fade. These are the only surfaces allowed a shadow.

### 8.7 Tabs, segmented control, tags

- Underline tabs: see §5. Active = `ink` text 700 + 2px `ink` underline over a 1px `#E5E8EB`
  hairline; inactive = `#6B7684` 600.
- Segmented control (setting switch only): height 44px, container `#E5E8EB` radius 14px,
  padding 3px; active option `#FFFFFF` radius 11px `ink` 14/600; inactive `#6B7684` 14/500.
- Pill tag (rare, e.g. "방송중"): height 24px, padding 0 8px, radius 9999px, `#E5E8EB`
  background, `#4E5968` 12px/600. Not for deltas.

### 8.8 Feedback states

- Toast: above the CTA dock, `#191F28` bg, white 14px, radius 14px, 3s dismiss.
- Empty state: one emoji-free 48px line icon in `#D1D6DB`, one `18px/700` 해요체 sentence
  ("아직 쓴 내역이 없어요"), one Secondary button.
- Skeleton: `#E5E8EB` blocks, radius 12px, slow opacity pulse only.
- Error banner: `#FFF0F1` background, `danger` icon and text.

---

## 9. Ready-to-use CSS tokens

```css
:root {
  --color-primary: #3182F6;
  --color-primary-pressed: #1B64DA;
  --color-primary-soft: #E8F3FF;
  --color-on-primary: #FFFFFF;
  --color-ink: #191F28;
  --color-ink-secondary: #4E5968;
  --color-ink-tertiary: #6B7684;
  --color-ink-disabled: #B0B8C1;
  --color-canvas: #F2F4F6;
  --color-card: #FFFFFF;
  --color-icon-circle: #F2F4F6;
  --color-fill: #E5E8EB;
  --color-divider: #E5E8EB;
  --color-success: #00B87C;
  --color-success-ink: #00A56E;
  --color-warning: #FF9500;
  --color-danger: #F04452;

  --font-sans: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont,
    "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
  --font-symbol: "Apple Color Emoji", "Noto Color Emoji", "Segoe UI Emoji", sans-serif;

  --radius-md: 14px;
  --radius-lg: 16px;
  --radius-card: 24px;
  --radius-sheet: 28px;
  --radius-full: 9999px;

  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
}

.card {
  background: var(--color-card);
  border: 0;
  border-radius: var(--radius-card);
  padding: 24px;
  box-shadow: none;               /* plane contrast only */
}

.amount {
  font-size: 32px; line-height: 40px; font-weight: 700; letter-spacing: -0.03em;
  font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1;
  color: var(--color-ink);
}
.amount-unit { font-size: 24px; line-height: 36px; font-weight: 700; letter-spacing: -0.02em; }

.bar { width: 8px; border-radius: 9999px; background: var(--color-fill); }
.bar.is-current { background: var(--color-primary); }

.symbol-circle {
  width: 44px; height: 44px; border-radius: 9999px; background: var(--color-icon-circle);
  display: grid; place-items: center;
  font-family: var(--font-symbol); font-size: 24px; line-height: 1;
}

.cta-dock {
  position: fixed; left: 0; right: 0; bottom: 0; padding: 22px 20px 10px;
  background: linear-gradient(180deg, rgba(242, 244, 246, 0) 0%,
    rgba(242, 244, 246, 0.92) 34%, #F2F4F6 58%);
}
.btn-primary {
  width: 100%; height: 54px; border: 0; border-radius: 16px;
  background: var(--color-primary); color: var(--color-on-primary);
  font: 600 17px/24px var(--font-sans); letter-spacing: -0.01em; box-shadow: none;
}
```

---

## 10. Do's and Don'ts

**Do**

- Put every screen on a `#F2F4F6` canvas with **shadowless, borderless** `#FFFFFF` cards
  (`radius 24px`, `padding 24px`).
- Keep header icons **plain** (thin dark back chevron, grey outline actions) directly on the
  canvas.
- Use **underline tabs** for top-level categories.
- Write every amount as `1,234,000원` at 28–32px/700/-0.03em with `tabular-nums` and a
  slightly smaller, same-weight `원`, with an inline faint `›` after the hero amount.
- Show deltas as colored text (green `#00A56E` / red `#F04452`), not heavy badges.
- Give each category row a 44px `#F2F4F6` circle with a colorful emoji/3D symbol, a two-line
  text block (`17px/600` + `13.5px/500`), a right-aligned bold amount and a faint `›`.
- Keep one slim capsule chart (8px bars, `#E5E8EB` / `#3182F6`) with a single clean value
  label.
- Build hierarchy from whitespace and **700 vs 500** weight contrast.
- Write copy in friendly 해요체 ("지난달보다 120,000원 덜 썼어요").
- Include status bar (`9:41`, signal, wifi, battery) + header + tabs to reach real
  app-screenshot completeness.

**Don't**

- Don't use `box-shadow` on cards, chips, tabs, header icons or buttons.
- Don't draw 1px grey outlines around cards or list containers.
- Don't put circular white backgrounds behind header icons.
- Don't use linear stroke icons as category icons, and don't put progress bars under every
  list row (it reads like an old 가계부 app).
- Don't use pill filter chips in the top bar, `₩1,234,000`, or tiny grey `원`.
- Don't use chunky square chart bars, dark speech-bubble callouts, gridlines, or gradients
  inside charts.
- Don't cram; if it doesn't fit with 24px padding, remove an element.
- Don't use emoji inside copy sentences, light weights (300), or body text under 13px.
- Don't write stiff noun labels ("지출 절감액", "최다 소비 요일") where a 해요체 sentence fits.

---

## 11. Reference & Verification

`examples/toss-clean-ui-demo.html` is the reference rendering of this file
(390×844 @2x → `examples/toss-clean-ui.png`). Its proportions were calibrated against these
public official Toss App Store screenshots (App Store KR, 앱 id `839333328`):

| Official screenshot | What was matched |
|---|---|
| Toss 홈 (cards on cool-grey canvas) | `#F2F4F6` canvas, shadowless white `24px` cards, generous inner padding, plain grey bell icon, 17–19px bold row titles with 14px grey subtitles, `1,315,750원` won format |
| 토스증권 홈 (holdings) | Underline tabs with 2px ink bar, `4,000,000원 ›` amount with inline chevron, colored delta text (`+90,432원 (7.2%)`), 44px circle emoji icons (🍎·💊), right-aligned bold amounts, `보기 ›` group link |
| 혜택 (benefit list) | 44–52px neutral grey circles holding colorful 3D symbols, 17px titles, roomy divider-free rows, single-quiet-tag pattern |
| 토스페이 (shopping) | Plain grey outline header icons, underline category tabs, clean product price hierarchy |
| 대출 (loan) | Flat `#3182F6` full-width CTA (54px, radius 16) at the bottom of a white sheet, grey segmented toggle |

Rule of thumb when extending this skill: before adding a border, shadow, stroke icon or
progress bar, check whether real Toss puts whitespace, weight contrast or a colorful symbol
there instead.
