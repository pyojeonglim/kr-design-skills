---
name: figma-to-kr-ui
description: "Turn a Figma frame into production-quality Korean UI code. Reads designs through Figma MCP (official Dev Mode MCP, cursor-talk-to-figma-mcp, figwright), a Figma link, or node JSON, then maps Variables/Styles to --kr-* CSS custom properties, converts Auto Layout into responsive Flexbox/Grid instead of position:absolute, applies Korean typography (Pretendard / Noto Sans KR / Spoqa Han Sans, keep-all, tabular-nums, -0.02~-0.03em tracking), formats money/date/phone/empty-state copy the Korean way, and verifies the result at 390px. Use when asked to build a Korean screen, component, or page from a Figma design or Figma link."
license: MIT
---

# Figma → Korean UI (`figma-to-kr-ui`)

A design-engineering skill for converting a **Figma frame into real Korean product UI** — the
calm, fast, trustworthy kind of screen people expect from Toss, Karrot, or Naver, not a raw
dump of `position: absolute` divs and `₩1,234,000` text.

Input: a Figma frame (via MCP, link, or JSON) · Output: clean HTML/CSS (or JSX) that renders
at production quality on a 390px phone with Korean typography, tokens, and copy.

---

## 1. When to use

- "이 Figma 화면 코드로 만들어줘" / "Turn this Figma frame into a Korean mobile screen."
- Translating a Figma mock (Variables, Auto Layout, text styles) into a React/HTML/CSS component.
- Cleaning up a Figma-to-code export that came out with absolute positioning, hardcoded hex,
  `₩` amounts, and English placeholder copy.
- Building a Korean checkout, reservation, receipt, onboarding, or settings screen from a design.

**Do not** use this skill to copy proprietary brand assets, logos, or paid fonts you have no
right to ship. Screens are independent interpretations of public Korean UI patterns.

---

## 2. Reading the design: supported inputs

| Input | Tools | What to read first |
|---|---|---|
| Official Figma Dev Mode MCP | `get_variable_defs`, `get_code`, `get_image` | Variable defs → frame code → screenshot |
| `cursor-talk-to-figma-mcp` | `get_document_info`, `get_node_info`, `get_styles`, `read_my_design` | Styles/Variables list, then the selected node tree |
| `figwright` | node snapshot / tree of the frame | Node tree with layout, fills, children |
| Figma link | `https://www.figma.com/design/<fileKey>/<name>?node-id=12-482` | Link gives the node id; use MCP or export to fetch it |
| Node JSON export | Figma plugin "Copy as JSON" / REST `/files/:key/nodes` | `document` → `children`, `style`, `characters` |
| Screenshot only | Fallback when no API access | Reconstruct tokens by sampling; state that tokens are inferred |

Rules for reading:

1. **Variables and Styles first, pixels second.** Before looking at individual nodes, pull
   Figma Variables (`color/...`, `space/...`, `radius/...`) and Text Styles. They are the
   design's intent; raw node fills are just implementations of them.
2. **Read Auto Layout metadata**, not just coordinates: `layoutMode` (`VERTICAL` / `HORIZONTAL`),
   `itemSpacing`, `padding*`, `primaryAxisAlignItems`, `counterAxisAlignItems`, `layoutSizing*`
   (`FILL` / `HUG`). This is what becomes Flexbox/Grid.
3. **Record text styles** (`fontFamily`, `fontSize`, `lineHeight`, `letterSpacing`,
   `fontWeight`) for every text node — do not eyeball sizes from the screenshot.
4. **Note hidden layers and name prefixes** (`_`, `dev/`, `ignore/`). Skip layers the designer
   marked as drafts; never render `dev/` annotations.
5. **Ignore frame coordinates** (`absoluteBoundingBox`) for layout. They lie on mobile.

---

## 3. Workflow (six steps)

1. **Inspect the frame** — node id, width (treat mobile frames as 390px wide), Auto Layout
   direction/gap/padding per container, and constraints.
2. **Extract tokens** — map Figma Variables and Text Styles onto `--kr-*` CSS custom
   properties (§5). Resolve aliases and modes (light/dark) before generating code.
3. **Normalize the grid** — snap spacing to the 4/8px grid, round odd radii to the nearest
   token. Keep 1px hairlines and 2px focus rings exact.
4. **Rebuild layout** — every Auto Layout frame becomes a Flexbox or Grid container; never
   copy absolute coordinates (§6).
5. **Format Korean data and copy** — money, dates, phone numbers, counters, empty/error
   states, button labels in 해요체 (§7).
6. **Render and verify** — screenshot at 390×844 and run the checklist in §10; report what
   changed from the Figma values.

---

## 4. Korean typography mapping

### Fonts → web

| Figma font | Web equivalent | Load |
|---|---|---|
| `Pretendard` / `Pretendard Variable` | `Pretendard Variable` | `<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">` |
| `Noto Sans KR` | `Noto Sans KR` | `<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">` |
| `Spoqa Han Sans` / `Spoqa Han Sans Neo` | `Spoqa Han Sans Neo` | `<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/spoqa/spoqa-han-sans@latest/css/SpoqaHanSansNeo.css">` |
| `Apple SD Gothic Neo` | Keep in the stack only | System font — never the sole web font |
| `Gmarket Sans` / `Noto Serif KR` | Display only | Load only when the frame uses it for a headline/pull quote |

Add `preconnect` for `cdn.jsdelivr.net` (and `fonts.googleapis.com` + `fonts.gstatic.com` when
Noto Sans KR is used), and always keep a system fallback:

```css
:root {
  --kr-font-sans: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont,
    "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
  --kr-font-numeric: "Pretendard Variable", Pretendard, Roboto, sans-serif;
}
```

### Korean typesetting rules

| Rule | CSS | Why |
|---|---|---|
| Break only at word boundaries | `word-break: keep-all; overflow-wrap: anywhere;` on Korean text blocks | Stops "예약이 확 / 정됐어요" mid-word breaks |
| Tight Hangul tracking | Headings `letter-spacing: -0.03em`; body `-0.01em ~ -0.02em`; captions `-0.01em` | Hangul looks loose at Figma's default 0 |
| Fixed-width digits | `font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1;` on amounts, dates, counters, tables | Columns of numbers line up |
| Balanced headlines | `text-wrap: balance;` on titles ≤ 2 lines | Avoids a single trailing syllable |
| Line height | Display/headline `1.25–1.35`; body `1.45–1.55`; caption `1.38–1.5` | Hangul needs more leading than Latin |
| No faux bold | Use loaded weights (400/500/600/700); never `font-synthesis` fake bold | Korean strokes clog when synthesized |

**Type scale to map Figma text styles onto** (mobile, 390px):

| Role | Size / Line | Weight | Tracking |
|---|---|---|---|
| Title | 24 / 32 | 700 | -0.03em |
| Heading | 18 / 26 | 700 | -0.02em |
| Subheading | 17 / 22 | 600 | -0.01em |
| Body | 15 / 22 | 500 | -0.01em |
| Body-sm | 14 / 20 | 500 | -0.01em |
| Caption | 13 / 18 | 500 | -0.01em |
| Micro / label | 12 / 16 | 600 | 0 ~ -0.01em |

Never render Korean body copy below **12px**, and keep captions ≥ 13px on mobile.

---

## 5. Design token mapping: Figma Variables → CSS custom properties

| Figma Variable / Style | CSS custom property | Example | Role |
|---|---|---|---|
| `bg/canvas` | `--kr-bg-canvas` | `#F2F4F6` | Page / screen background |
| `surface/card` | `--kr-surface` | `#FFFFFF` | Cards, sheets, inputs |
| `surface/soft` | `--kr-surface-soft` | `#F7F8FA` | In-card blocks, chips, price summaries |
| `ink/primary` | `--kr-ink-primary` | `#191F28` | Headlines, amounts, active labels |
| `ink/secondary` | `--kr-ink-secondary` | `#4E5968` | Body copy, descriptions |
| `ink/tertiary` | `--kr-ink-tertiary` | `#6B7684` | Captions, metadata, placeholders |
| `ink/disabled` | `--kr-ink-disabled` | `#B0B8C1` | Disabled text and icons |
| `line/divider` | `--kr-line` | `#E5E8EB` | Hairlines, dividers, idle bars |
| `accent/primary` | `--kr-accent` | `#3182F6` | Brand highlight, icons, selection, large graphics |
| `accent/strong` | `--kr-accent-strong` | `#1B64DA` | Filled buttons with white text, small accent labels |
| `accent/pressed` | `--kr-accent-pressed` | `#1552B8` | Pressed / hover state |
| `accent/soft` | `--kr-accent-soft` | `#E8F3FF` | Tinted chips, badges, focus bg |
| `on/accent` | `--kr-on-accent` | `#FFFFFF` | Text on accent fills |
| `semantic/success` | `--kr-success` | `#00A56E` | Confirmed, positive delta |
| `semantic/warning` | `--kr-warning` | `#FF9500` | Caution |
| `semantic/danger` | `--kr-danger` | `#F04452` | Errors, destructive |
| `radius/card` | `--kr-radius-lg` | `24px` | Cards, sheets |
| `radius/control` | `--kr-radius-md` | `16px` | Inner blocks, inputs |
| `radius/pill` | `--kr-radius-full` | `9999px` | Pills, avatars, chips |

```css
:root {
  /* color */
  --kr-bg-canvas: #f2f4f6;
  --kr-surface: #ffffff;
  --kr-surface-soft: #f7f8fa;
  --kr-ink-primary: #191f28;
  --kr-ink-secondary: #4e5968;
  --kr-ink-tertiary: #6b7684;
  --kr-ink-disabled: #b0b8c1;
  --kr-line: #e5e8eb;
  --kr-accent: #3182f6;
  --kr-accent-strong: #1b64da;
  --kr-accent-pressed: #1552b8;
  --kr-accent-soft: #e8f3ff;
  --kr-on-accent: #ffffff;
  --kr-success: #00a56e;
  --kr-warning: #ff9500;
  --kr-danger: #f04452;

  /* spacing — 4/8px grid */
  --kr-space-1: 4px;
  --kr-space-2: 8px;
  --kr-space-3: 12px;
  --kr-space-4: 16px;
  --kr-space-5: 20px;
  --kr-space-6: 24px;
  --kr-space-8: 32px;
  --kr-space-10: 40px;
  --kr-space-12: 48px;

  /* radius */
  --kr-radius-sm: 8px;
  --kr-radius-md: 16px;
  --kr-radius-lg: 24px;
  --kr-radius-full: 9999px;
}
```

Mapping rules:

- **If the Figma variable name isn't semantic** (`gray/900`, `blue/500`), map it by role, not
  by name: the frame's background → `--kr-bg-canvas`, card fill → `--kr-surface`, main text →
  `--kr-ink-primary`, the single saturated brand color → `--kr-accent`.
- **One accent rule.** Korean product UI stays calm: one accent color for the primary action,
  selection, and links. Tinted background uses `--kr-accent-soft` at ≤ 10% of the screen.
- **Keep the brand blue, but meet AA with fills.** `#3182F6` with white text (or as small text
  on white) is only ~3.7:1 — it passes the 3:1 threshold for icons, large display type, and
  graphics, not for body-size labels. Use `--kr-accent-strong` (`#1B64DA`, ~5.4:1 with white)
  for filled buttons, badges, and small accent-colored text; keep `--kr-accent` for icons,
  highlights, and large numbers.
- **Snap spacing to 4/8px.** Any margin, padding, or gap in Figma rounds to the nearest 4 or
  8 (7 → 8, 13 → 12, 18 → 16/20, 30 → 32). Only `1px` hairlines and `2px` focus/indicator
  lines are exempt. Report every snapped value.
- **No raw hex in components.** Every `color`, `background`, and `border-color` references a
  `--kr-*` variable. If Figma has a dark mode variable mode, emit
  `@media (prefers-color-scheme: dark)` overrides on the same names.
- **Radii stay on the scale** — 4/8/12/16/24/9999px; 22px → 24px, 10px → 8px or 12px.

---

## 6. Layout: Auto Layout → Flexbox / Grid (no absolute soup)

**Hard rule: `position: absolute` is banned for normal layout flow.** It is allowed only for
true overlays that sit on top of content: status-bar/notch mockups in a device frame, a
floating badge on an icon, a toast/snackbar, a sticky bottom bar, a sheet handle or scrim,
decorative background shapes. Report every remaining absolute element in the output summary.

| Figma Auto Layout / node | CSS |
|---|---|
| `layoutMode: VERTICAL`, `itemSpacing: 12` | `display: flex; flex-direction: column; gap: 12px;` |
| `layoutMode: HORIZONTAL`, `itemSpacing: 8` | `display: flex; align-items: center; gap: 8px;` |
| `primaryAxisAlignItems: SPACE_BETWEEN` | `justify-content: space-between;` |
| `counterAxisAlignItems: CENTER` | `align-items: center;` |
| `paddingTop/Right/Bottom/Left: 24` | `padding: 24px;` (or the snapped token) |
| `layoutSizingHorizontal: FILL` | `flex: 1 1 0; min-width: 0;` (or `width: 100%` in a column) |
| `layoutSizingHorizontal: HUG` | `width: fit-content;` |
| `layoutWrap: WRAP` | `flex-wrap: wrap;` |
| Repeated rows / card grid | `display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px;` |
| Container with constraints left+right | `width: 100%; max-width: 430px; margin-inline: auto; padding-inline: 20px;` |

Responsive rules:

- **Mobile first.** Base styles target 390px; add `@media (min-width: 768px)` and `1024px`
  only when the design has desktop frames.
- **Fluid where it helps** — use `clamp()` for display titles and `minmax(0, 1fr)` for grids.
  Never fix a card width in px on mobile.
- **Touch targets ≥ 44 × 44px** even if the Figma icon is 24px (use padding or a pseudo-element
  hit area). Keep the visible icon at its design size.
- **Sticky bottom CTA**: `position: sticky; bottom: 0; padding-bottom: calc(16px + env(safe-area-inset-bottom));`
  with a canvas-colored backdrop — a sticky bar is an allowed absolute/sticky context.
- If a Figma frame is built from loose absolute positions with no Auto Layout, **reconstruct**
  the flow (infer rows/columns from alignment) and flag it rather than copying coordinates.

---

## 7. Korean formatting and copy rules

### Money

| Wrong | Right |
|---|---|
| `₩1,234,000` / `1,234,000 원` / `1,234,000KRW` | `1,234,000원` |
| `￦23,500` | `23,500원` |
| `-5000won` | `-5,000원` |

- **No ₩ / ￦ symbol** anywhere in product UI. Unit is `원`, attached with no space to the
  grouped number: `1,234,000원`.
- Always comma-group with `Intl.NumberFormat('ko-KR')`; combine with `tabular-nums`.
- Optional large-amount summary: `12만 3,400원` only when the design calls for a shortened
  label; keep the exact `123,400원` in detail rows.
- Percent, counts, durations: no space before the counter — `10%`, `3개`, `2명`, `5분`,
  `12월`, `1인`.

```js
export const formatWon = (n) => `${new Intl.NumberFormat("ko-KR").format(n)}원`;
```

### Dates and times

| Wrong | Right |
|---|---|
| `2026-12-20` in UI copy | `12월 20일 (일)` |
| `2026년 12월 20일 (Sun)` | `2026년 12월 20일 (일)` |
| `14:00 PM` / `2:00pm` | `오후 2:00` (prose, chips) or `14:00` (tables, receipts) |
| `Dec 20, 2026` | `2026년 12월 20일 (일)` |
| `일요일` in tight labels | `(일)` in parentheses, no space: `12월 20일 (일)` |

- Keep ISO `2026-12-20` only in `<time datetime="2026-12-20">` or machine-readable metadata.
- Relative labels: `오늘`, `내일`, `어제`; ranges use an en dash with a thin reading break:
  `오후 2:00 – 3:00`.
- Weekday letters: `일 월 화 수 목 금 토`.

### Phone numbers and IDs

- Mobile: `010-4821-7350` (3-4-4). Seoul landline: `02-123-4567` (2-3-4 or 2-4-4).
- Never `+82 10...` in UI copy; use it only inside `href="tel:+821048217350"`.
- Business number: `123-45-67890`. Reservation code: group with hyphens or keep 8 chars
  spaced — match the design, never a raw unbroken 11-digit string.
- Show `-` or `없음` for missing values instead of blank cells.

### Copy: empty states, errors, buttons

Default tone is **해요체** (polite, friendly, short). Avoid literal English→Korean
translations and stiff `~하시기 바랍니다` or `~됩니다` in customer-facing microcopy.

| English placeholder in design | Korean production copy |
|---|---|
| `No data` / `No reservations yet` | `아직 예약 내역이 없어요` |
| `Error occurred` / `Failed to load` | `불러오지 못했어요. 잠시 후 다시 시도해 주세요.` |
| `Network error` | `인터넷 연결을 확인해 주세요` |
| `Empty cart` | `장바구니가 비어 있어요` |
| `Search` (placeholder) | `어떤 팝업을 찾고 있나요?` |
| `Submit` / `Confirm` | `확정하기` / `예약하기` / `결제하기` |
| `Cancel` (primary-styled in Figma) | `취소` as secondary text button, destructive only when it deletes |
| `Loading...` | `불러오는 중이에요` |
| `Success` toast | `예약이 확정됐어요` |

- Error copy: **what happened + what to do next**, one or two short sentences.
- Primary buttons: verb + 하기 (`예약하기`, `확정하기`) or a direct action (`현장에서 QR 보여주기`).
- Keep button labels ≤ 12 Korean characters on mobile; no exclamation marks in error states.

---

## 8. Output contract

Return the code with this structure (adapt extension to the stack you were asked for):

```text
src/
├── tokens.css          ← :root --kr-* variables (from Figma Variables)
├── <Screen>.{html|tsx} ← semantic markup, Flexbox/Grid only
└── <Screen>.css        ← component styles using var(--kr-*), no raw hex
```

Report back with:

1. **Source** — Figma file/node id, input method (MCP / link / JSON), frame size.
2. **Token map** — Figma Variables → `--kr-*` list (flag anything inferred or snapped).
3. **Layout notes** — Auto Layout → Flex/Grid changes; count of allowed `position: absolute`
   overlays and their purpose (target: 0 for flow).
4. **Formatting** — every money/date/phone value reformatted, plus copy changes.
5. **Checklist results** — the §10 checks, measured (e.g. `scrollWidth 390 / 390`).

---

## 9. Starter template

```html
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <link rel="stylesheet"
    href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
  <style>
    :root {
      --kr-bg-canvas: #f2f4f6;
      --kr-surface: #ffffff;
      --kr-ink-primary: #191f28;
      --kr-ink-secondary: #4e5968;
      --kr-line: #e5e8eb;
      --kr-accent: #3182f6;
      --kr-accent-strong: #1b64da;
      --kr-on-accent: #ffffff;
      --kr-radius-lg: 24px;
      --kr-radius-full: 9999px;
      --kr-font-sans: "Pretendard Variable", Pretendard, -apple-system,
        "Apple SD Gothic Neo", "Noto Sans KR", sans-serif;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0; background: var(--kr-bg-canvas); color: var(--kr-ink-primary);
      font-family: var(--kr-font-sans); font-size: 15px; line-height: 22px;
      letter-spacing: -0.01em; word-break: keep-all; overflow-wrap: anywhere;
      -webkit-font-smoothing: antialiased;
    }
    .screen { width: 100%; max-width: 430px; margin-inline: auto; padding: 0 20px 24px; }
    .card { background: var(--kr-surface); border-radius: var(--kr-radius-lg); padding: 24px; }
    .title { margin: 0; font-size: 24px; line-height: 32px; font-weight: 700;
             letter-spacing: -0.03em; text-wrap: balance; }
    .amount { font-size: 20px; line-height: 28px; font-weight: 700;
              font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1; }
    .cta {
      width: 100%; min-height: 54px; border: 0; border-radius: 16px;
      background: var(--kr-accent-strong); color: var(--kr-on-accent);
      font: inherit; font-size: 17px; font-weight: 600; cursor: pointer;
    }
  </style>
</head>
<body>
  <main class="screen">
    <section class="card">
      <h1 class="title">예약이 확정됐어요</h1>
      <p class="amount">24,000원</p>
    </section>
    <button class="cta" type="button">현장에서 QR 보여주기</button>
  </main>
</body>
</html>
```

---

## 10. Validation checklist (run before delivering)

- [ ] **390px, zero horizontal scroll** — render at 390×844 and check
      `document.documentElement.scrollWidth <= window.innerWidth` (no element exceeds 390px).
- [ ] **Pretendard (or the mapped font) actually loaded** —
      `document.fonts.check('700 24px "Pretendard Variable"')` is `true`, the `<link>` is in
      `<head>`, and `font-family` starts with the loaded family. If the CDN is blocked, self-host
      woff2 — never leave a Korean screen on a Latin-only fallback.
- [ ] **Contrast (WCAG AA)** — body text ≥ 4.5:1; large text (≥ 24px, or ≥ 18.66px bold) and
      UI boundaries/icons ≥ 3:1. Check every muted caption on `--kr-bg-canvas` and inside soft
      blocks (`#6B7684` passes on white at 4.6:1 but drops to ~4.2:1 on `#F2F4F6` — use
      secondary there); bump tertiary text to secondary when it sits on canvas instead of white.
      White button text uses `--kr-accent-strong`, not `#3182F6`.
- [ ] **`word-break: keep-all`** on Korean text; no mid-word breaks; headlines don't leave a
      one-syllable orphan on line 2.
- [ ] **`tabular-nums`** on every amount, date, count, and table number.
- [ ] **Money `1,234,000원`** — no `₩`/`￦`, no space before `원`, comma grouping everywhere.
- [ ] **Dates `12월 20일 (일)`**, times `오후 2:00` or `14:00`; ISO only in `datetime`.
- [ ] **Phone numbers `010-XXXX-XXXX`**; `tel:` links use `+82` digits only.
- [ ] **Empty/error copy in 해요체**; no `No data`, `Error`, `Submit`, `Loading...` left over.
- [ ] **Zero `position: absolute` for layout** — only listed overlays remain (count reported).
- [ ] **Spacing on the 4/8px grid**; radii on the token scale.
- [ ] **All colors via `--kr-*`** variables; no raw hex in component rules.
- [ ] **Touch targets ≥ 44×44px**; `<html lang="ko">`; icons have Korean `aria-label`s.

---

## 11. Don'ts

- Don't paste `position: absolute` + pixel `left/top` from Figma node coordinates.
- Don't hardcode `#3182F6` or `13px` inside a component — map to `--kr-accent` / `--kr-accent-strong` / `--kr-space-3`.
- Don't use `₩`, `KRW`, or parenthesized negative money; it reads like a bank export, not a
  Korean app.
- Don't leave Figma lorem/English placeholders ("Lorem ipsum", "No data", "Button") in the UI.
- Don't set `word-break: break-all` (common in raw Figma-to-code exports) — it chops Hangul words.
- Don't load only `Noto Sans KR` when the design specifies Pretendard, or vice versa.
- Don't invent a second accent color for badges/alerts; use `--kr-accent-soft` or the semantic
  success/warning/danger token.
- Don't render multiple design system patterns at once (Toss cards + editorial hairlines +
  gradients) — pick the design's one language and keep it consistent.

---

## 12. Component upgrade workflow

Figma 컴포넌트를 코드로 옮길 때는 화면 모양만 복제하지 말고, 재사용 가능한 속성·상태·콘텐츠 계약까지 구현한다. 값은 source(원본), inferred(추론), snapped(4/8px 보정) 중 하나로 표시한다.

### 12.1 Component intake

| 기록 항목 | 확인할 내용 |
| --- | --- |
| Identity | 컴포넌트 세트, 이름, node ID, 프레임 크기 |
| Properties | variants, boolean, text, instance swap, slot |
| Layout | Auto Layout 방향, padding, gap, Fill/Hug/Fixed, constraints |
| States | default, hover, pressed, focus, disabled, loading, error, empty |
| Stress data | 긴 한글 제목, 긴 금액, 긴 버튼, 이미지 없음, 긴 오류 문구 |
| Dependencies | 아이콘·폰트·이미지·브랜드 자산의 출처와 라이선스 |

### 12.2 Component contract

시각적 variant와 의미론적 state를 분리한다. 카피만 달라졌다고 새 컴포넌트를 만들지 않는다. 구현 전에 다음 계약을 기록한다.

| 계약 | 기준 |
| --- | --- |
| Variant | primary, secondary, quiet, danger처럼 역할 중심 이름 사용 |
| State | 상태 변화가 색·텍스트·아이콘·동작·aria 의미를 함께 변경 |
| Size | 높이·padding·타이포·최소 터치 영역을 문서화 |
| Slot | 콘텐츠가 없을 때의 빈 상태와 레이아웃을 정의 |
| Token | Figma Variables를 의미 있는 --kr-* 토큰으로 매핑 |

### 12.3 Auto Layout reconstruction

부모 Auto Layout부터 읽고 자식 제약을 해석한다. 한 방향 목록은 Flexbox, 반복되는 2차원 목록은 Grid로 재구성한다. absoluteBoundingBox와 픽셀 좌표는 검사 자료일 뿐 CSS 레이아웃으로 복사하지 않는다. 일반 흐름의 position:absolute는 금지하고, 토스트·스크림·배지·디바이스 장식처럼 실제 overlay인 경우만 예외로 기록한다.

### 12.4 State matrix

| 상태 | 시각 검수 | 동작·접근성 검수 |
| --- | --- | --- |
| Default | 위계·대비·간격 | 이름과 role 노출 |
| Focus | 2px 이상 식별 가능한 focus ring | 키보드 순서가 논리적 |
| Disabled | 색상만으로 구분하지 않음 | 비활성 사유 또는 대체 행동 제공 |
| Loading | 레이아웃이 흔들리지 않음 | 중복 제출 차단, 진행 문구 제공 |
| Error | 입력 또는 행동 가까이에 표시 | 원인과 복구 행동 제공 |
| Empty | 설명과 다음 행동 제공 | 가짜 데이터로 채우지 않음 |
| Long content | 잘림·겹침 없음 | 텍스트 선택과 읽기 가능 |

지원하지 않는 상태는 누락하지 말고 이유를 기록한다.

### 12.5 Anti-AI-slop component gate

첫 구현 후 anti-ai-slop-guard를 실행한다. 다음 신호가 있으면 REVISE한다.

| 발견 신호 | 수정 방향 |
| --- | --- |
| 브랜드 근거 없는 보라-파랑 그라디언트 | 제거하거나 사용 목적과 근거 기록 |
| 모든 섹션의 동일 카드·배지·글로우 반복 | 장식을 줄이고 정보 위계 회복 |
| Figma 레이어명이 의미 없는 div로 변환 | 역할 기반 이름과 시맨틱 HTML 사용 |
| 영문 placeholder·가짜 지표·무단 testimonial | 검증된 한국어 또는 명시적 더미로 교체 |
| 아이콘만 있는 버튼에 한국어 accessible name 없음 | 보이는 레이블 또는 aria-label 추가 |
| 긴 데이터에서 컴포넌트가 깨짐 | 320, 390, 768, 1280px fixture로 재검수 |

### 12.6 Visual regression fixture

컴포넌트의 모든 상태를 한 페이지에 배치하고 다음 실제형 데이터로 캡처한다.

예약이 확정됐어요 / 1,234,567원 결제하기 / 2026년 12월 25일 (금) 오후 2:00 / 아직 예약 내역이 없어요 / 불러오지 못했어요. 인터넷 연결을 확인해 주세요.

픽셀 차이보다 구조를 비교한다. 폰트·브라우저·asset 차이로 pixel-perfect가 불가능하면 그 차이를 보고서에 쓴다.

### 12.7 Component handoff report

| 보고 항목 | 내용 |
| --- | --- |
| Source | Figma URL, node ID, 입력 방식, 프레임 크기 |
| Mapping | Variables/Styles → --kr-* 토큰, 추론·보정 값 |
| API | properties, variants, slots, 지원 상태 |
| Responsive | 390px 기준과 768/1024px 확장 규칙 |
| Validation | scrollWidth, 폰트, 대비, focus, touch target, slop 판정 |
| Differences | Figma와 다른 점 및 이유 |

## 13. Upgrade acceptance gate

| Gate | 통과 조건 |
| --- | --- |
| Source fidelity | node·Variables·Styles·추론값이 모두 기록됨 |
| Component API | variant·state·slot 계약이 명시됨 |
| Korean quality | 긴 한글·금액·날짜·오류 문구가 유지됨 |
| Responsive | 390px 가로 스크롤 없음, 큰 화면 확장 규칙 존재 |
| Accessibility | semantic HTML, focus, label, contrast, 44px target 확인 |
| Slop control | 장식의 역할·출처·권리가 설명됨 |
| Handoff | fixture, 캡처, token map, known differences 제공 |

검증하지 못한 게이트는 PASS로 처리하지 말고 확인 필요로 남긴다.
