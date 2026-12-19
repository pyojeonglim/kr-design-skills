---
name: Toss Clean UI
slug: toss-clean-ui
version: "1.0"
category: fintech-app
description: "A clean, zero-clutter Korean fintech UI system: white canvas, cool grey surface steps, one crisp blue accent, Pretendard typography, 8px spacing grid, and mobile-first cards with a single obvious action."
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
  canvas: "#FFFFFF"
  surface: "#F9FAFB"
  surface-strong: "#F2F4F6"
  surface-inverse: "#191F28"
  border: "#E5E8EB"
  border-strong: "#D1D6DB"
  success: "#00B87C"
  warning: "#FF9500"
  danger: "#F04452"
  info: "#3182F6"

typography:
  font-sans: "Pretendard Variable, Pretendard, -apple-system, BlinkMacSystemFont, Apple SD Gothic Neo, Noto Sans KR, Malgun Gothic, sans-serif"
  font-numeric: "Pretendard Variable, Pretendard, Roboto, sans-serif"
  display:
    size: 28px
    lineHeight: 36px
    weight: 700
    tracking: -0.03em
  title:
    size: 24px
    lineHeight: 32px
    weight: 700
    tracking: -0.02em
  heading:
    size: 20px
    lineHeight: 28px
    weight: 700
    tracking: -0.02em
  subheading:
    size: 17px
    lineHeight: 24px
    weight: 600
    tracking: -0.01em
  body:
    size: 15px
    lineHeight: 22px
    weight: 400
    tracking: -0.01em
  body-sm:
    size: 14px
    lineHeight: 20px
    weight: 400
    tracking: -0.01em
  caption:
    size: 13px
    lineHeight: 18px
    weight: 400
    tracking: 0
  micro:
    size: 12px
    lineHeight: 16px
    weight: 500
    tracking: 0
  amount:
    size: 32px
    lineHeight: 40px
    weight: 700
    tracking: -0.03em
    numeric: tabular-nums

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
  card-padding: 20px
  section-gap: 32px
  list-row-min: 56px

rounded:
  xs: 6px
  sm: 10px
  md: 14px
  lg: 16px
  xl: 20px
  sheet: 24px
  full: 9999px

elevation:
  none: none
  sheet: "0 -8px 24px rgba(0, 0, 0, 0.08)"
  dialog: "0 8px 28px rgba(25, 31, 40, 0.12)"
  toast: "0 4px 16px rgba(25, 31, 40, 0.14)"

motion:
  fast: 120ms
  base: 200ms
  slow: 320ms
  easing: "cubic-bezier(0.2, 0, 0, 1)"

breakpoints:
  mobile: 360px
  app-column: 480px
  tablet: 768px
  desktop: 1120px
---

# Toss Clean UI — DESIGN.md

> An independent, drop-in design system for Korean fintech-style product UI.
> Not affiliated with Toss. It captures the public "clean Korean fintech" aesthetic:
> white canvas, quiet grey surfaces, one confident blue accent, and screens that answer
> one question at a time.

Coding agents (Codex, Claude Code, Cursor, ChatGPT) should read this whole file before
generating any UI. When a rule here conflicts with a generic template, **this file wins**.

---

## 1. Design Principles

1. **One screen, one decision.** Every view answers a single question ("How much did I spend?",
   "Do you want to send ₩50,000?"). Secondary options are text buttons, not extra primary buttons.
2. **Numbers first.** Korean finance users scan amounts before labels. Amounts get the largest
   type on the card and always use `font-variant-numeric: tabular-nums`.
3. **Surface over shadow.** Hierarchy comes from `canvas → surface → surface-strong` steps and
   1px hairlines, not from drop shadows or gradients.
4. **One accent only.** `#3182F6` is reserved for the single primary action, selected states, and
   focus rings. Everything else is ink or grey.
5. **Mobile-first, thumb-first.** Layout is designed for a 360–480px column first. Primary CTAs
   sit at the bottom within thumb reach, 52px tall, above the safe area.
6. **Calm by default.** No decorative illustration, no emoji in product UI, no more than one
   badge per card. Empty space is a feature.

---

## 2. Color

| Token | Hex | Use |
|---|---|---|
| `primary` | `#3182F6` | Primary buttons, active tab, links, focus ring |
| `primary-pressed` | `#1B64DA` | Pressed/hover primary |
| `primary-soft` | `#E8F3FF` | Selected chip, info banner background |
| `on-primary` | `#FFFFFF` | Text/icon on primary |
| `ink` | `#191F28` | Headlines, amounts, primary text |
| `ink-secondary` | `#4E5968` | Body copy, descriptions |
| `ink-tertiary` | `#6B7684` | Labels, metadata, helper text |
| `ink-disabled` | `#B0B8C1` | Disabled text and icons |
| `canvas` | `#FFFFFF` | App background |
| `surface` | `#F9FAFB` | Card and section background |
| `surface-strong` | `#F2F4F6` | Secondary buttons, inputs, chips |
| `surface-inverse` | `#191F28` | Toast, dark tooltip |
| `border` | `#E5E8EB` | Hairline dividers, card outlines |
| `border-strong` | `#D1D6DB` | Input hover, emphasized outline |
| `success` | `#00B87C` | Positive delta, completed state |
| `warning` | `#FF9500` | Pending, caution |
| `danger` | `#F04452` | Errors, destructive text (never as a large fill) |

**Rules**

- Do not introduce any other hue. If a chart needs 4+ series, use `primary`, `ink`, `ink-tertiary`,
  and `border-strong` with patterns or labels — not a rainbow palette.
- `danger` is for text, icons, and 1px borders. Destructive confirmation buttons use a solid
  `danger` fill only inside a modal.
- Contrast: `ink-tertiary` on `canvas` is the lightest allowed body text. Never put `ink-tertiary`
  below 13px.
- Dark mode is out of scope for this starter. If needed, invert surfaces to `#17171C / #202027`
  and keep the same blue accent.

---

## 3. Typography

**Family:** `Pretendard Variable` → `Pretendard` → `-apple-system` → `Apple SD Gothic Neo` →
`Noto Sans KR` → `Malgun Gothic`.

```css
font-family: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont,
  "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
word-break: keep-all;      /* never break a Korean word mid-syllable */
overflow-wrap: anywhere;   /* only for long URLs / emails */
text-wrap: balance;        /* headlines */
```

**Scale (mobile default)**

| Style | Size / Line | Weight | Tracking | Use |
|---|---|---|---|---|
| Display | 28 / 36 | 700 | -0.03em | Page title, onboarding question |
| Title | 24 / 32 | 700 | -0.02em | Section heading |
| Heading | 20 / 28 | 700 | -0.02em | Card title, modal title |
| Subheading | 17 / 24 | 600 | -0.01em | List item title, tab label |
| Body | 15 / 22 | 400 | -0.01em | Paragraphs, descriptions |
| Body-sm | 14 / 20 | 400 | -0.01em | Helper text, dense rows |
| Caption | 13 / 18 | 400 | 0 | Timestamps, footnotes, legal |
| Micro | 12 / 16 | 500 | 0 | Badges, overline labels |
| Amount | 32 / 40 | 700 | -0.03em | Hero currency value |

**Korean typographic rules**

- Body text is never smaller than **14px**; legal footnotes may be 13px, never below.
- Line-height for Hangul body copy is **1.45–1.55** (e.g., 15/22, 17/24).
- Use `font-weight: 400` minimum for Korean — 300 thins the strokes on Windows.
- All amounts, dates, counts, and percentages: `font-variant-numeric: tabular-nums`.
- Currency format: `₩1,234,000` (won sign, comma separator, no decimals). Negative: `-₩12,000`.
- Dates: `2026. 12. 20.` or `12월 20일 (일)` — pick one style per product.
- Never letter-space Korean positively. Allowed range: `-0.03em` to `0`.

---

## 4. Layout & Spacing

- **8px grid.** All spacing is a multiple of 4px; default rhythm is 8/12/16/20/24/32/40/48.
- **Mobile column:** full width up to 480px, side gutter **20px**, card padding **20px**, gap between
  cards **12px**, gap between sections **32px**.
- **Sticky footer CTA:** fixed to bottom, full width minus 20px gutters, `padding-bottom:
  calc(16px + env(safe-area-inset-bottom))`, background `canvas` with a top hairline when content
  scrolls behind it.
- **Header:** 56px tall, title centered or left-aligned with a 44px back button, no shadow; bottom
  hairline only when scrolled.
- **Touch targets:** minimum 44×44px for every tappable element; list rows are 56px minimum.
- **Desktop/web:** center the app column (480px) for consumer flows; for dashboards use a 12-column
  grid, 1120px max width, 24px gutters, left nav 240px.

---

## 5. Elevation, Shape & Motion

- Default elevation is **none**. Use surfaces and hairlines first.
- Shadows only for overlays: bottom sheet, dialog, toast (see front matter tokens).
- **Radius:** inputs/secondary buttons `14px`; cards `20px`; bottom sheet top corners `24px`;
  chips and avatars `9999px`; small badges `6px`.
- **Motion:** 120–200ms, `cubic-bezier(0.2, 0, 0, 1)`. Fade + 8px translate only. No bounce,
  no spring wobble, no parallax. Respect `prefers-reduced-motion`.

---

## 6. Components

### 6.1 Button

| Variant | Height | Radius | Background | Text | When |
|---|---|---|---|---|---|
| Primary | 52px (mobile, full-width) / 44px (inline) | 14px | `primary` | 17px / 600 / `on-primary` | One per screen |
| Secondary | 52px / 44px | 14px | `surface-strong` | 16px / 600 / `ink` | Alternative action |
| Text | 44px | 8px | transparent | 15px / 600 / `ink-secondary` | "나중에", "건너뛰기" |
| Danger | 52px | 14px | `danger` | `on-primary` | Confirmation modal only |

- Disabled: `surface-strong` background, `ink-disabled` text, `cursor: not-allowed`.
- Loading: keep width fixed, replace label with a 20px spinner, never collapse the button.

### 6.2 Card — zero-clutter rules

A card is a quiet container for **one idea**. Follow all five rules:

1. Background `surface` or `canvas` + 1px `border`; radius 20px; padding 20px; **no shadow**.
2. **At most one primary action** per card (usually the whole card is tappable, with a trailing
   `›` chevron). Never nest a primary button inside a tappable card.
3. **At most three data points** per card. More belongs on a detail page.
4. **No gradients, no stock illustrations, no emoji.** One 24px icon in `ink-tertiary` is enough.
5. Title uses `Heading` or `Subheading`; supporting text is `Body-sm` in `ink-tertiary`; the
   amount uses `Amount` with tabular numerals.

```text
┌─────────────────────────────────────┐
│ 이번 달 카드값              [배지]  │  ← Label 13px / ink-tertiary
│ ₩1,284,500                          │  ← Amount 32px / ink / tabular
│ 지난달보다 ₩120,000 적게 썼어요     │  ← Body-sm / success
│                              상세 ›  │  ← text-button / ink-tertiary
└─────────────────────────────────────┘
```

### 6.3 List row

- Min-height 56px, 16px horizontal padding, 17px/600 title, optional 15px/400 subtitle in
  `ink-tertiary`, trailing value right-aligned in `ink`, chevron or toggle.
- Dividers: 1px `border`, inset to align with text (16px), not full-bleed unless in a grouped list.

### 6.4 Input

- Height 52px, fill `surface-strong`, radius 14px, 16px text in `ink`, placeholder `ink-tertiary`.
- Label above (14px, `ink-secondary`), helper/error below (13px, `ink-tertiary` / `danger`).
- Focus: 2px `primary` ring with 2px offset; error: 1px `danger` border + message.
- Numeric inputs open the numeric keypad (`inputmode="decimal"`) and format with commas on blur.

### 6.5 Bottom sheet / dialog

- Sheet: `canvas`, top radius 24px, drag handle 36×4px `border-strong`, title `Heading`,
  `padding-bottom: env(safe-area-inset-bottom)`.
- Dialog: 320px max width, radius 20px, one-sentence title + one-sentence body, two buttons
  stacked full-width ("확인" primary on top or bottom, "취소" text button).
- Backdrop: `rgba(0, 0, 0, 0.5)`, fade 200ms.

### 6.6 Tabs, chips, badges

- Tabs: underline 2px `ink` for active, text `ink-tertiary` inactive; no pill tabs in the top bar.
- Chip: height 36px, radius 999px, `surface-strong` bg, active = `primary-soft` bg + `primary` text.
- Badge: 12px/500, radius 6px, `primary-soft`/`primary` or `surface-strong`/`ink-secondary`.

### 6.7 Feedback states

- Toast: bottom above CTA, `surface-inverse` bg, white 14px text, radius 14px, 3s auto-dismiss.
- Empty state: one 48px line icon in `border-strong`, one `Heading` sentence, one Secondary button.
- Skeleton: `surface-strong` blocks, radius 8px, no shimmer gradient — a slow opacity pulse only.
- Error banner: `primary-soft` is for info; errors use `#FFF0F1` background with `danger` icon.

---

## 7. Ready-to-use CSS tokens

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
  --color-canvas: #FFFFFF;
  --color-surface: #F9FAFB;
  --color-surface-strong: #F2F4F6;
  --color-border: #E5E8EB;
  --color-border-strong: #D1D6DB;
  --color-success: #00B87C;
  --color-warning: #FF9500;
  --color-danger: #F04452;

  --font-sans: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont,
    "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;

  --text-display: 28px/36px var(--font-sans);
  --text-title: 24px/32px var(--font-sans);
  --text-heading: 20px/28px var(--font-sans);
  --text-subheading: 17px/24px var(--font-sans);
  --text-body: 15px/22px var(--font-sans);
  --text-body-sm: 14px/20px var(--font-sans);
  --text-caption: 13px/18px var(--font-sans);
  --text-amount: 32px/40px var(--font-sans);

  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;

  --radius-sm: 10px;
  --radius-md: 14px;
  --radius-lg: 16px;
  --radius-card: 20px;
  --radius-sheet: 24px;
  --radius-full: 9999px;

  --shadow-sheet: 0 -8px 24px rgba(0, 0, 0, 0.08);
  --shadow-dialog: 0 8px 28px rgba(25, 31, 40, 0.12);
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
}
```

---

## 8. Do's and Don'ts

**Do**

- Lead each screen with the number or the question the user came for.
- Use `surface` cards on a `canvas` page with a single 20px gutter.
- Keep one blue button per screen and put it in the bottom thumb zone.
- Format every amount as `₩1,234,000` with `tabular-nums`.
- Use `word-break: keep-all` and `text-wrap: balance` for Korean headlines.
- Give every interactive element a visible 44px+ target and focus ring.

**Don't**

- Don't add gradients, glassmorphism, neon glows, or purple AI-style accents.
- Don't use more than one accent color or more than one badge per card.
- Don't put two primary buttons side by side; make the secondary a `surface-strong` or text button.
- Don't center long Korean paragraphs; left-align body copy.
- Don't use 12px for body text or light weights (300) for Korean.
- Don't use emoji as product icons or write hype copy ("역대급", "충격") in UI strings.
