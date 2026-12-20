---
name: kr-saas-dashboard
description: "Design and build Korean B2B SaaS admin and dashboard screens (desktop 1440, responsive down to tablet/mobile) that do not break when Korean text, won amounts, and dates are dropped into a foreign Tailwind/Shadcn admin template. Applies Pretendard + word-break keep-all, tabular-nums right-aligned won columns, a neutral Slate palette with semantic emerald/amber/indigo accents (no political red/blue), 4-up KPI cards with month-over-month delta badges, a settlement/revenue trend chart, and a Korean data table (checkbox, business name + 사업자등록번호, settlement-status badge, won amount, processed datetime, row action). Use when asked to build a Korean admin, 백오피스, 정산 대시보드, SaaS console, or to fix Korean text and ₩ columns breaking in an existing admin template."
license: MIT
---

# Korean SaaS Admin & Dashboard (`kr-saas-dashboard`)

A design-engineering skill for building **Korean B2B / SaaS back-office dashboards** — 정산 관리,
매출 현황, 주문·결제 운영, 사업자 관리 — that keep the calm density of a Korean SaaS console
(Toss-style spacing, Notion-like tables, clean Korean enterprise UI) on top of a neutral Slate
palette.

It exists for one concrete reason: **foreign Tailwind / Shadcn / Tremor / Mantine admin templates
are engineered for English strings and Western number formats, and they visibly break the moment
Korean copy, won amounts, and Korean dates are rendered inside them.** This skill names every
failure mode and pins the exact CSS, tokens, and component dimensions that prevent it.

Reference render: [`examples/kr-saas-dashboard-demo.html`](../../examples/kr-saas-dashboard-demo.html)
→ [`examples/kr-saas-dashboard.png`](../../examples/kr-saas-dashboard.png) (1440 × 900 CSS px,
captured at 2× = 2880 × 1800). The demo company `정산허브` and every figure in it are fictional
sample data; this is an independent design interpretation, not affiliated with any brand.

---

## 1. When to use

- Korean **B2B SaaS admin / 백오피스**: 정산 대시보드, 매출 분석, 주문·결제 관리, 사업자(고객사)
  관리, 세금계산서 목록, 운영 콘솔.
- Starting from a **Shadcn / Tailwind / Tremor / Ant Design Pro** admin template and localizing it
  for Korean operators — and fixing the Hangul wrapping, ₩ column, badge, and date breakage.
- Building a Korean **internal tool** (운영팀·재무팀이 매일 쓰는 화면) with dense tables, KPI cards,
  and filters.
- Reviewing a Korean dashboard screenshot for typography, number alignment, contrast, or table
  collapse before shipping.

**Do not** use this skill for a consumer fintech phone screen (`toss-clean-ui`), an Instagram
card-news (`editorial-card-news`), a pop-up landing page (`seongsu-pop-landing`), a slide deck
(`kr-proposal-pptx`), or a mobile checkout/order/delivery screen (`kr-checkout-ui`).

Do not invent real company names, real business numbers, or real financial data — mark sample
rows as 가상 데이터 (`샘플 데이터`) in the UI footer or caption.

---

## 2. Why: what breaks in a foreign admin template

Every row below is a real failure seen when Korean copy and won amounts go into an English admin
kit. The right column is the enforced fix in this skill.

| # | What breaks | What you see | Root cause | Fix enforced here |
|---|---|---|---|---|
| 1 | **Hangul word-break collapse** | `정산 / 상태를 변 / 경했습니 / 다`, `사업자등 / 록번호` — words shredded mid-syllable | Browser default for Korean is `word-break: normal` with CJK line-breaking = break between any two syllables; English kits never set `keep-all` | `word-break: keep-all; overflow-wrap: anywhere;` on `body`, and `white-space: nowrap` for labels, badges, and buttons |
| 2 | **Won amount columns misalign** | `12,450,000원` rows don't line up under each other; column jumps when a value goes from `8,920,000원` to `1,150,000원` | Proportional (tabular-off) digits + left alignment + mixed `원` suffix styling | `font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1;` + `text-align: right; white-space: nowrap;` on every amount column, header included |
| 3 | **Status badge wraps to 2 lines** | `정산` / `완료` stacked inside a pill, or `검토 중` breaking into `검토` / `중` | Badge has a `max-width` from the kit, or sits in a narrow `auto` column that shrinks under long entity names | `display: inline-flex; white-space: nowrap;` badge, and a fixed-width status column (`112px`) in the table `<colgroup>` |
| 4 | **Table column collapse** | The entity column squeezes to 90px and truncates every company name while the action column balloons to 200px | `table-layout: auto` lets the widest cell (usually a date or a button) dictate widths | `table-layout: fixed` + explicit `<colgroup>` widths + `overflow-x: auto` wrapper with `min-width: 980px` |
| 5 | **Dates and business numbers look foreign** | `Dec 18, 2026 2:32 PM`, `2148601932` unformatted, `₩12,450,000`, `KRW` | Template's default `Intl` en-US formatting | Korean formatters (§6): `2026. 12. 18. 14:32`, `214-86-01932`, `12,450,000원` |
| 6 | **Red/blue status colors read as politics** | A red "위험" card beside a blue "진행" card | Template ships red/blue Tailwind defaults (`red-500`/`blue-500`) and saturated fills | Neutral Slate surfaces + one semantic family per meaning: emerald = positive/완료, indigo = in progress/예정, amber = hold/검토, red `#B91C1C` only for real failure. No political red/blue, no red-vs-blue split |
| 7 | **KPI delta badge is ambiguous** | `+12.4%` in green with no baseline, or only color to signal direction | No label, no period, no arrow, no unit | `▲ 12.4%` + `전월 대비` caption, period stated in the page header, sign + arrow + text label (never color alone) |

### The three-line baseline fix (put this first in every project)

```css
html { -webkit-text-size-adjust: 100%; }
body {
  font-family: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont,
    "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
  word-break: keep-all;          /* 1 — Korean breaks only at word boundaries */
  overflow-wrap: anywhere;       /*    …but never overflows a narrow box */
  font-variant-numeric: tabular-nums;   /* 2 — every digit same width */
  font-feature-settings: "tnum" 1;
  letter-spacing: -0.01em;
  -webkit-font-smoothing: antialiased;
}
.num, .amount, td.num, th.num {
  text-align: right;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
  font-feature-settings: "tnum" 1;
}
.badge, .btn, th, .nowrap { white-space: nowrap; }   /* 3 */
table { table-layout: fixed; }                       /* 4 */
```

In **Tailwind**, this is `break-keep` + `tabular-nums` + `whitespace-nowrap`; in **Shadcn**, wrap
`Table` in a `min-w-[980px]` container and give the badge `whitespace-nowrap`. The mapping table
is in §9.2.

---

## 3. Hard rules (never break)

1. **Korean first typography.** Pretendard (fallback Noto Sans KR / Apple SD Gothic Neo / Malgun
   Gothic), `word-break: keep-all`, tracking `-0.01em` body / `-0.02 ~ -0.03em` headings, line-height
   1.45–1.5 body and 1.25–1.3 headings. Sans only — no serif in an admin console.
2. **Numbers are fixed-width and right-aligned.** Every money, count, and percent uses
   `tabular-nums`; columns of amounts are right-aligned including the header; the unit is either in
   the header (`정산 금액 (원)`) or as a lighter suffix inside the cell (`12,450,000원`), never both
   inconsistently. Never put `₩` or `KRW` before Korean inline amounts.
3. **Format Korean, not en-US.** Amounts `12,450,000원`; dates `2026. 12. 18. 14:32`; periods
   `2026. 11. 1. – 11. 30.`; business numbers `214-86-01932`; phone `010-4821-7350`; percent
   `12.4%`; percentage points `+0.8%p`; negative with `−` (U+2212) and an explicit label.
4. **Status badges never wrap and never rely on color alone.** `white-space: nowrap`, fixed-width
   status column, dot + text label inside a tinted pill. Colors carry meaning only in one direction
   (§5.3).
5. **Table columns do not collapse.** `table-layout: fixed`, explicit `<colgroup>`, horizontal
   scroll under `min-width: 980px`, entity cell is two lines (상호 bold + 사업자등록번호 muted),
   money column fixed ≥ 140px, datetime and status columns `nowrap`.
6. **Neutral Slate + semantic accents only.** White cards on a cool grey canvas, Slate ink, hairline
   borders. Emerald / Amber / Indigo are semantic families, never decoration. Forbidden:
   saturated political red/blue as fills (`#E61E2B`, `#D32F2F`, `#FF0000`, `#004EA2`, `#0B4DA2`,
   `#1565C0`, `#0000FF`), red card next to blue card, purple gradients, glassmorphism, neumorphism.
7. **Fixed shell, generous hit targets.** Sidebar 240px, top bar 60px, content padding 28px,
   4/8px spacing grid, radius 16px cards / 10px controls / 9999px pills, button min-height 38px
   (primary 40px), table row 48–56px, checkbox hit area 40px.
8. **Every number has context.** KPI cards state period + baseline (`전월 대비`, `전월
   114,280,000원`); charts state period and unit (`최근 6개월, 단위: 백만 원`); tables state the
   total and the as-of time (`데이터 기준 2026. 12. 20. 14:30`).
9. **Honest data.** Fictional figures are labeled 샘플 데이터. No real brand logos or real business
   registrations.

---

## 4. Layout: app shell & grid

### 4.1 Shell geometry (1440 × 900 reference)

```text
┌──────────────┬──────────────────────────────────────────────────────────────────────┐
│ Sidebar      │ Top bar  h 60  ─ breadcrumb · search · period · bell · profile       │  y 0–60
│ w 240        ├──────────────────────────────────────────────────────────────────────┤
│              │  content padding 28                                                  │
│ brand  h 64  │  정산 대시보드  (24px/700)          [엑셀 다운로드] [＋ 정산 실행]      │  h 48
│              │  2026년 11월 정산 현황 · …                                           │
│ nav          │  ┌ KPI ──┐ ┌ KPI ──┐ ┌ KPI ──┐ ┌ KPI ──┐                         │  4 × 124, gap 16
│  • 대시보드   │  └───────┘ └───────┘ └───────┘ └───────┘                         │
│  • 정산 관리  │  ┌ 정산·매출 추이 (2fr) ─────────────────────┐ ┌ 정산 현황 (360) ─┐ │  252, gap 16
│  • 매출 분석  │  │ stacked bars + direct labels               │ │ segmented bar    │ │
│  • 사업자     │  └────────────────────────────────────────────┘ └──────────────────┘ │
│  …           │  ┌ 최근 정산 내역 ─────────────────────────────────────────────────┐ │  ~320
│              │  │ filter tabs · table (checkbox, entity, badge, amount, date, ⋯) │ │
│ support box  │  └────────────────────────────────────────────────────────────────┘ │
│ user         │  footer meta: 샘플 데이터 · 데이터 기준 2026. 12. 20. 14:30            │
└──────────────┴──────────────────────────────────────────────────────────────────────┘
```

| Zone | Size | Rule |
|---|---|---|
| Sidebar | w **240px**, full height, white, 1px right border `#E2E8F0` | Brand row 64px; 4px section labels (`13px`? no — 11px 700 `#64748B` tracking 0.06em); nav item 40px, radius 10px, icon 18px + label 14px/600; active = `#ECFDF5` bg + `#047857` text + emerald icon; optional count pill right |
| Top bar | h **60px**, sticky, white, 1px bottom border | Left breadcrumb `13px #64748B`; search field 320×38 (radius 10, `#F8FAFC` fill, 1px border); right cluster: period picker pill, bell icon button 36×36 with 6px notification dot, 1px divider, avatar 32px + name |
| Content | `flex: 1; min-width: 0; padding: 22px 28px 24px; overflow-y: auto;` | Canvas `#F1F5F9`; max-width 1600px centered on ultrawide |
| Page header | h **48px**, margin-bottom 16px | Title 24px/32 700 `-0.03em`; subtitle 13px/18 `#475569`; actions right-aligned, gap 8px |
| KPI grid | 4 cols, `repeat(4, minmax(0, 1fr))`, gap **16px**, card h **124px** | `minmax(0, 1fr)` stops long Korean numbers from pushing a card wider |
| Chart row | `grid-template-columns: minmax(0, 1fr) 360px`, gap **16px**, h **252px** | Chart card left, status summary right |
| Table card | full width, natural height | Toolbar → table → footer, all inside one white card radius 16px |
| Gaps | 16px between major blocks | 4/8px grid inside components |

### 4.2 Breakpoints

| Width | Behavior |
|---|---|
| **≥ 1280px** | Full shell: sidebar 240, 4-up KPI, chart + 360px summary, full table. The 1440×900 reference |
| **1024–1279px** | Sidebar 216px; KPI `2 × 2`; chart row stacks (summary becomes a 3-col row of stats); table scrolls horizontally |
| **768–1023px** | Sidebar collapses to a 64px icon rail (labels in `aria-label` + tooltip); KPI `2 × 2`; title actions wrap below title |
| **< 768px** | Sidebar becomes an off-canvas drawer behind a hamburger; KPI single column or 2-up compact; table keeps horizontal scroll — **never** hide money/status columns; checkbox column sticky left; primary action becomes a 56px bottom bar button |

Tables are the last thing to become responsive: **do not stack table rows into cards by default**
(operators scan columns). Keep `overflow-x: auto` with a sticky first column when `< 1024px`.

---

## 5. Color system & tokens

### 5.1 Core tokens (`--db-*`)

| Token | Hex | Role |
|---|---|---|
| `--db-ink-900` | `#0F172A` | Page title, KPI numbers, entity name, table strong |
| `--db-ink-800` | `#1E293B` | Card titles, headings |
| `--db-ink-700` | `#334155` | Body text, active table cell |
| `--db-ink-600` | `#475569` | Secondary labels, table header, KPI labels, captions on canvas |
| `--db-ink-500` | `#64748B` | Captions/meta **on white only** (4.76:1) |
| `--db-ink-400` | `#94A3B8` | Decorative icons, disabled glyphs, placeholder — never body text |
| `--db-line` | `#E2E8F0` | Hairlines, card borders, row dividers |
| `--db-line-strong` | `#CBD5E1` | Control borders on hover, checkbox border |
| `--db-surface` | `#FFFFFF` | Cards, sidebar, top bar |
| `--db-canvas` | `#F1F5F9` | App background behind cards |
| `--db-surface-2` | `#F8FAFC` | Table header, inputs, hover row, inner tiles |
| `--db-emerald` | `#059669` | Positive chart series, primary graphics (3.77:1 — graphics only) |
| `--db-emerald-strong` | `#047857` | White text on emerald fill, small accent text, active nav, links (5.48:1) |
| `--db-emerald-soft` | `#ECFDF5` | Active nav bg, soft positive banner |
| `--db-emerald-tint` | `#D1FAE5` | Positive delta badge bg, 완료 badge bg (`#065F46` text = 6.78:1) |
| `--db-amber` | `#D97706` | Warning graphics (3.19:1 — graphics only) |
| `--db-amber-strong` | `#B45309` | Amber small text/icons on white (5.02:1) |
| `--db-amber-soft` | `#FFFBEB` | Warning banner bg |
| `--db-amber-tint` | `#FEF3C7` | 검토·보류 badge bg (`#92400E` text = 6.37:1) |
| `--db-indigo` | `#4F46E5` | In-progress series, links, secondary accent graphics |
| `--db-indigo-strong` | `#4338CA` | White text on indigo fill, small indigo text (7.90:1) |
| `--db-indigo-soft` | `#EEF2FF` | Indigo banner bg |
| `--db-indigo-tint` | `#E0E7FF` | 예정 badge bg (`#3730A3` text = 8.06:1) |
| `--db-negative` | `#B91C1C` | Negative deltas and failed/취소 status only, always with text label (6.47:1) |
| `--db-negative-soft` | `#FEE2E2` | Failed badge bg (`#B91C1C` text = 5.30:1) |
| `--db-on-accent` | `#FFFFFF` | Text on emerald-strong / indigo-strong fills |

```css
:root {
  --db-ink-900: #0F172A; --db-ink-800: #1E293B; --db-ink-700: #334155;
  --db-ink-600: #475569; --db-ink-500: #64748B; --db-ink-400: #94A3B8;
  --db-line: #E2E8F0; --db-line-strong: #CBD5E1;
  --db-surface: #FFFFFF; --db-canvas: #F1F5F9; --db-surface-2: #F8FAFC;
  --db-emerald: #059669; --db-emerald-strong: #047857;
  --db-emerald-soft: #ECFDF5; --db-emerald-tint: #D1FAE5;
  --db-amber: #D97706; --db-amber-strong: #B45309;
  --db-amber-soft: #FFFBEB; --db-amber-tint: #FEF3C7;
  --db-indigo: #4F46E5; --db-indigo-strong: #4338CA;
  --db-indigo-soft: #EEF2FF; --db-indigo-tint: #E0E7FF;
  --db-negative: #B91C1C; --db-negative-soft: #FEE2E2;
  --db-on-accent: #FFFFFF;

  --db-radius-card: 16px; --db-radius-ctrl: 10px; --db-radius-pill: 9999px;
  --db-shadow-card: 0 1px 2px rgba(15, 23, 42, 0.04);   /* barely-there lift; borders do the work */
  --db-shadow-pop: 0 8px 24px rgba(15, 23, 42, 0.10);
  --db-font: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont,
    "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
  --db-font-mono: ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
}
```

### 5.2 Color proportions & neutrality

- **Target balance:** ~70% white/canvas, ~25% Slate ink & hairlines, ≤ 5–8% semantic color.
  Color appears only in badges, deltas, one chart series, the active nav item, and the primary
  button. Everything else is Slate.
- **Red and blue are not a pair.** Never stage a red status next to a blue status as a
  comparison. "In progress" is Indigo (course) or Emerald tint, "hold" is Amber, "failed" is red.
  Blue-vs-red comparison blocks (여/야, 찬/반) must not appear.
- Use **one accent family per meaning across the whole product** and document it:

| Meaning | Family | Badge text / bg | Chart |
|---|---|---|---|
| 완료 · 성공 · 증가(positive) · 활성 | Emerald | `#065F46` on `#D1FAE5` | `#059669` |
| 예정 · 진행 중 · 정보 | Indigo | `#3730A3` on `#E0E7FF` | `#4F46E5` |
| 검토 중 · 보류 · 주의 | Amber | `#92400E` on `#FEF3C7` | `#D97706` |
| 실패 · 취소 · 감소(negative) | Red (semantic) | `#B91C1C` on `#FEE2E2` | `#B91C1C` |
| 중립 · 초안 · 비활성 | Slate | `#475569` on `#E2E8F0` | `#94A3B8` |

### 5.3 Measured contrast (WCAG AA)

| Foreground / background | Ratio | Use |
|---|---|---|
| `#0F172A` on `#FFFFFF` / `#F1F5F9` | 17.85 / 16.30:1 | Titles, KPI numbers ✓ |
| `#334155` on `#FFFFFF` | 10.35:1 | Body, table cells ✓ |
| `#475569` on `#FFFFFF` / `#F1F5F9` | 7.58 / 6.92:1 | Labels, table header, captions on canvas ✓ |
| `#64748B` on `#FFFFFF` / `#F8FAFC` | 4.76 / 4.55:1 | Meta text on white or `#F8FAFC` ✓ |
| `#64748B` on `#F1F5F9` | 4.34:1 | ✗ — use `#475569` on the canvas |
| `#047857` on `#FFFFFF` / `#ECFDF5` | 5.48 / 5.21:1 | Active nav, links, small emerald text ✓ |
| `#065F46` on `#D1FAE5` | 6.78:1 | 완료 badge text ✓ |
| `#047857` on `#D1FAE5` | 4.84:1 | Delta badge text ✓ |
| `#FFFFFF` on `#047857` | 5.48:1 | Primary button ✓ |
| `#059669` on `#FFFFFF` | 3.77:1 | Chart bars, icons, large numerals only |
| `#92400E` on `#FEF3C7` | 6.37:1 | 보류 badge text ✓ |
| `#B45309` on `#FFFFFF` | 5.02:1 | Amber icon/label on white ✓ |
| `#3730A3` on `#E0E7FF` | 8.06:1 | 예정 badge text ✓ |
| `#4338CA` on `#FFFFFF` | 7.90:1 | Indigo links/labels ✓ |
| `#FFFFFF` on `#4338CA` | 7.90:1 | Indigo button ✓ |
| `#B91C1C` on `#FFFFFF` / `#FEE2E2` | 6.47 / 5.30:1 | Negative delta, failed badge ✓ |
| `#D97706`, `#94A3B8` on `#FFFFFF` | 3.19 / 2.56:1 | Graphics / icons only — never small text |

Rule: body text ≥ 4.5:1; text ≥ 24px (or ≥ 18.66px bold) ≥ 3:1.

---

## 6. Korean typography, numbers & dates

### 6.1 Type scale (desktop admin, px)

| Role | Size / line | Weight | Tracking | Color |
|---|---|---|---|---|
| Page title | 24 / 32 | 700 | −0.03em | `ink-900` |
| Page subtitle | 13 / 18 | 500 | −0.01em | `ink-600` |
| Card title | 16 / 24 | 700 | −0.02em | `ink-900` |
| Card subtitle / meta | 12 / 16 | 500 | 0 | `ink-500` on white |
| KPI label | 13 / 18 | 600 | −0.01em | `ink-600` |
| KPI number | **30 / 36** | 800 | −0.03em | `ink-900`, tabular |
| KPI unit | 15 / 22 | 700 | 0 | `ink-600` |
| KPI baseline | 12 / 16 | 500 | 0 | `ink-500` |
| Delta badge | 12 / 16 | 700 | 0 | semantic |
| Table header | 12 / 16 | 700 | −0.01em | `ink-600` |
| Table entity name | 14.5 / 20 | 700 | −0.015em | `ink-900` |
| Table cell / body | 14 / 20 | 500 | −0.01em | `ink-700` |
| Table amount | 14 / 20 | 700 | −0.01em | `ink-900`, tabular |
| Table meta (사업자번호) | 12 / 16 | 500 | 0 | `ink-500`, tabular |
| Badge | 12 / 16 | 700 | 0 | semantic |
| Button (md / primary) | 13.5–14 / 20 | 700 | −0.01em | — |
| Sidebar item | 14 / 20 | 600 | −0.01em | `ink-700` / active `#047857` |
| Nav section label | 11 / 16 | 700 | 0.04em | `ink-500` |
| Chart axis / legend | 11.5 / 16 | 500–600 | 0 | `ink-500` / `ink-600` |

Never set admin body text below **12px** (except chart axes at 11.5px) and never below 600 weight
for numbers that matter.

### 6.2 Formatting reference (apply in one `formatters.ts` / JS helper)

| Data | Korean format | Do not show |
|---|---|---|
| Currency (inline) | `12,450,000원`, `1,284,000원` — unit as lighter suffix or in header | `₩12,450,000`, `KRW 12,450,000`, `12.45M`, `12,450,000 원` (space) |
| Currency (negative) | `−1,284,000원` (U+2212), with label `환불` | `-1,284,000원` with red alone |
| Large chart numbers | axis unit in caption `단위: 백만 원`; label `128.5`; or `1억 2,845만 원` in prose | `128.5M` |
| Count | `1,248건`, `142개`, `24명` | `1,248` without unit |
| Percent / points | `12.4%`, `+0.8%p` | `12.4 %`, `+0.8%` for a difference in % |
| Delta | `▲ 12.4%` / `▼ 2.3%` + `전월 대비` | `+12.4%` with no baseline period |
| Date-time | `2026. 12. 18. 14:32` (24h) in tables; `12월 18일 (금) 오후 2:32` in prose | `2026-12-18T14:32:00`, `Dec 18, 2026 2:32 PM` |
| Date range | `2026. 11. 1. – 11. 30.` | `Nov 1 – Nov 30, 2026` |
| Month axis | `7월`, `8월` … `12월` | `Jul`, `Aug` |
| Business number | `214-86-01932` (3-2-5), tabular | `2148601932` |
| Phone | `010-4821-7350` | `+82 10-4821-7350` in domestic admin |
| Account | `110-482-918273` (bank format, tabular) | ungrouped digits |

Quick JS helper:

```js
const won = new Intl.NumberFormat('ko-KR');                    // won.format(12450000) → "12,450,000"
const krw = (n) => `${won.format(n)}원`;
const pct = (n) => `${n > 0 ? '+' : n < 0 ? '−' : ''}${Math.abs(n).toFixed(1)}%`;
const deltaLabel = (n) => `${n > 0 ? '▲' : n < 0 ? '▼' : '—'} ${Math.abs(n).toFixed(1)}%`;
const bizNo = (s) => s.replace(/\D/g, '').replace(/^(\d{3})(\d{2})(\d{5})$/, '$1-$2-$3');
const dt = (d) => `${d.getFullYear()}. ${d.getMonth() + 1}. ${d.getDate()}. ` +
  `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
```

---

## 7. Component specs

### 7.1 Sidebar & top bar

- **Brand row** (64px): 28×28 rounded-8 emerald-strong square with a white geometric mark + name
  16px/800 `ink-900`; optional workspace switcher chip below (36px, `#F8FAFC`, radius 10) showing
  `운영 워크스페이스` + chevron.
- **Nav item** (40px, padding 0 12px, radius 10, gap 10): 18px stroke icon (`currentColor`,
  1.7px stroke) + 14px/600 label; right-aligned count pill (`24건` → just `24`, 11px/700 on
  `#E2E8F0`, radius 9999, padding 2px 7px). Hover `#F1F5F9`; active `#ECFDF5` bg, `#047857`
  text + icon, 3px emerald left bar (rounded) or inset ring — pick one and stay consistent.
- **Bottom block**: help card (`#F8FAFC`, radius 12, padding 12) with title `도움이 필요하신가요?`
  and muted line `운영팀 평일 09:00–18:00`; then divider; then user row: 32px avatar circle
  (`#E0E7FF` bg, `#3730A3` initials), name 13px/700 + role 11.5px `ink-500`.
- **Top bar**: breadcrumb `정산 관리 / 대시보드` (13px; current page `ink-800` 600, parent
  `ink-500`), search input (320×38, radius 10, `#F8FAFC`, border `#E2E8F0`, magnifier 16px,
  placeholder `사업자명, 주문번호 검색`), period pill (`2026년 11월 ▾`, 38px, white, border),
  icon button 36×36 (bell, 8px dot `#B91C1C` ringed white), divider, avatar 32px + `김도현` 13px/700.

### 7.2 Page header

- Left: title 24px/32 700 + subtitle 13px/18 `ink-600` (include period and as-of).
- Right: secondary button (white, 1px `line`, 38px, radius 10, icon + `엑셀 다운로드`, 13.5px/700
  `ink-700`) + primary button (`#047857` bg, white, 40px, radius 10, icon + `정산 실행`, shadow
  `0 1px 2px rgba(4,120,87,.25)`).
- Hover states: secondary bg `#F8FAFC`, border `#CBD5E1`; primary bg `#065F46`. Focus-visible:
  2px `#059669` ring offset 2px.

### 7.3 KPI card ×4 (with 전월 대비 delta)

- 4-up grid `repeat(4, minmax(0, 1fr))`, gap 16px; card h **124px**, padding **18px 20px**, white,
  1px `#E2E8F0`, radius 16px, subtle 1px shadow; optional 3px top accent is **not** used (keeps
  the row calm and neutral).
- Layout: row 1 = label (13px/600 `ink-600`) + delta badge right; row 2 = number (30px/800
  tabular `ink-900`) + unit (15px/700 `ink-600`, margin-left 2px); row 3 = baseline (12px/500
  `ink-500`, `전월 114,280,000원`).
- **Delta badge**: inline-flex, gap 4px, padding 3px 8px, radius 9999, 12px/700, nowrap.
  - positive: bg `#D1FAE5`, text `#047857`, `▲ 12.4%`
  - negative: bg `#FEE2E2`, text `#B91C1C`, `▼ 2.3%`
  - flat: bg `#E2E8F0`, text `#475569`, `— 0.0%`
  - Put `전월 대비` in the baseline line (`전월 대비 · 전월 18,850,000원`) or an
    `aria-label="전월 대비 2.3% 감소"` so direction is never color-only.
- Mixed units are fine (`원` vs `건`); keep exactly one currency family per card.

### 7.4 정산·매출 추이 chart

- Card: white, radius 16, border, padding 20px; header row = title (16px/700) + sub
  (`최근 6개월 · 단위: 백만 원`, 12px `ink-500`) left, legend right (two dots + 12px labels),
  segmented period control optional (`6개월 | 12개월`, 30px, active white pill).
- **2D SVG stacked bar chart only.** No 3D, no perspective, no gradient fills, no drop shadows,
  no chart-library default rainbow palette, no legend for a single series.
- Series: **정산 완료** `#059669` (bottom segment) + **정산 예정** `#A7F3D0` (top segment, emerald
  tint keeps one accent family; label text `#065F46`). Alternative single-series: completed only.
- Bars: max width 36px, gap ≥ 12px, radius 6px on the top corners, baseline at y=0; horizontal
  gridlines 1px `#E2E8F0` (dashed `4 4` optional), no vertical gridlines; y-axis ticks 6–8px
  rounded; labels 11.5px `ink-500` tabular (`0`, `40`, `80`, `120`, `160`).
- **Direct labels** above every bar (12px/700 `ink-900` tabular, total value); the current month
  label and bar get emphasis (value in `#047857`, small `12월` pill or dot).
- Tooltip/hover: white, radius 10, 1px border, `--db-shadow-pop`, rows `정산 완료 74.2백만 원` /
  `정산 예정 18.4백만 원` with 8px color dots, tabular numbers.
- A11y: `<svg role="img" aria-labelledby="…">` + `<title>` and `<desc>` summarizing the trend,
  or a visually hidden data table.
- **Summary card (right, 360px):** title `정산 현황`; big total `96,300,000원` (22px/800) +
  caption `이번 달 정산 대상 142건`; a 10px segmented bar (radius 9999) with three segments
  (완료 77% emerald, 예정 19% indigo, 보류 4% amber) — 2px white gaps; then 3 legend rows:
  dot + label left, `금액` right-aligned tabular (14px/700) + `건수` muted (12px), each row 36px
  with hairline divider; footer note `정산 예정일 12월 22일 (화)` with 16px calendar icon.

### 7.5 Korean data table

Card: white, radius 16, border. Toolbar row (padding 16px 20px 12px): title `최근 정산 내역`
(16px/700) + total (`총 142건 · 96,300,000원`, 12px `ink-500`); right: filter tabs (32px,
radius 9999, 12.5px/600; active `#0F172A` bg white text or `#ECFDF5`/`#047857` — pick neutral
`#0F172A` for active tab, counts muted) or search + filter buttons.

**Table** (`table-layout: fixed`, width 100%, min-width 980px inside `overflow-x: auto`):

| Column | Width | Alignment | Content |
|---|---|---|---|
| Checkbox | 44px | center | 16px checkbox, radius 5, border `#CBD5E1`; header = select-all; hit area 40px |
| 사업자 / 서비스명 | flexible (min 260px) | left | Line 1: 상호 `14.5px/700 ink-900` (one line, ellipsis if longer; `keep-all`); Line 2: `사업자 214-86-01932` `12px/500 ink-500` tabular |
| 정산 상태 | 112px | left | Status badge, nowrap (§7.6) |
| 정산 금액 | 148px | **right** | `12,450,000` 14px/700 tabular + `원` 12.5px/600 `ink-600`; header right-aligned `정산 금액 (원)` |
| 처리일시 | 168px | left | `2026. 12. 18. 14:32` 13.5px/500 `ink-600` tabular, nowrap |
| 액션 | 72px | right | 32×32 ghost icon button `⋯` (or `상세` text button) with `aria-label` |

- Header row h **40px**, bg `#F8FAFC`, 1px bottom `#E2E8F0`, text 12px/700 `ink-600` nowrap,
  top corners none (inside card); no vertical gridlines.
- Body row h **52px** (two-line entity 56px), border-bottom 1px `#E2E8F0`, last row none; hover
  `#F8FAFC`; selected row `#ECFDF5` with emerald checkbox; no zebra by default (optional
  `#F8FAFC` banding only for > 8 rows).
- Row action: `⋯` ghost 32×32 (hover `#F1F5F9`), opens menu: `상세 보기`, `정산 명세서`, `메모 추가`
  (danger `정산 취소` in `#B91C1C` at the bottom, separated by hairline).
- **Empty state:** centered, 48px outline icon circle `#F1F5F9`, title 15px/700 `표시할 정산 내역이
  없습니다`, body 13px `ink-500` `기간이나 상태 필터를 바꿔 다시 확인해 주세요`, secondary button
  `필터 초기화`. Never an empty white box.
- **Loading:** skeleton rows (same heights) with `#E2E8F0`→`#F1F5F9` shimmer; keep column widths
  fixed so nothing jumps.
- **Footer** (h 44px, padding 0 20px, border-top 1px `#E2E8F0`): left `1–5 / 142건` 12.5px
  `ink-500`, right pagination (32×32 buttons radius 8; current `#0F172A` white text; prev/next
  icons disabled `#CBD5E1`).

### 7.6 Status badges

```css
.badge {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 4px 10px 4px 8px; border-radius: 9999px;
  font-size: 12px; line-height: 16px; font-weight: 700; letter-spacing: -0.01em;
  white-space: nowrap;             /* never wraps — the #3 failure in foreign kits */
}
.badge::before { content: ""; width: 6px; height: 6px; border-radius: 9999px; background: currentColor; }
.badge-done   { background: #D1FAE5; color: #065F46; }   /* 정산 완료 */
.badge-sched  { background: #E0E7FF; color: #3730A3; }   /* 정산 예정 */
.badge-review { background: #FEF3C7; color: #92400E; }   /* 검토 중 / 보류 */
.badge-fail   { background: #FEE2E2; color: #B91C1C; }   /* 실패 / 취소 */
.badge-draft  { background: #E2E8F0; color: #475569; }   /* 초안 / 비활성 */
```

Label vocabulary: `정산 완료`, `정산 예정`, `검토 중`, `보류`, `취소`, `초안`. Keep each label
1–4 syllables + space; never put a date or amount inside a badge.

### 7.7 Buttons, inputs, filters, pagination

| Control | Height | Radius | Style |
|---|---|---|---|
| Primary button | 40px (header) / 38px | 10px | bg `#047857`, white 13.5px/700, padding 0 16px, icon 16px; hover `#065F46` |
| Secondary button | 38px | 10px | white bg, 1px `#E2E8F0`, `ink-700` 13.5px/700; hover `#F8FAFC` + border `#CBD5E1` |
| Ghost icon button | 32–36px square | 8–10px | transparent, icon `ink-500`; hover `#F1F5F9` |
| Text link | — | — | `#047857` 13px/700, underline on hover only |
| Input / search | 38px | 10px | `#F8FAFC` bg (or white in forms), 1px `#E2E8F0`, padding 0 12px, 13.5px/500; placeholder `#94A3B8`; focus border `#059669` + 3px `rgba(5,150,105,.15)` ring |
| Filter tab | 32px | 9999px | 12.5px/600 `ink-600`, transparent; active `#0F172A` bg white text (or `#ECFDF5` / `#047857`) |
| Checkbox | 16px (40px hit) | 5px | border `#CBD5E1`, checked `#047857` with white tick |
| Pagination | 32px | 8px | active `#0F172A` white; hover `#F1F5F9` |

Stacking: sidebar (`z 20`) < sticky top bar (`z 30`) < dropdown/menu (`z 40`) < modal (`z 50`) <
toast (`z 60`). Toasts: bottom-right, white, radius 12, `--db-shadow-pop`, emerald check icon for
success.

---

## 8. Dashboard anatomy & geometry sheet (1440 × 900)

| Zone | Rect (x, y, w, h) | Notes |
|---|---|---|
| Sidebar | 0, 0, 240, 900 | own scroll if > 12 nav items |
| Main column | 240, 0, 1200, 900 | column flex |
| Top bar | 240, 0, 1200, 60 | sticky, white, bottom hairline |
| Content padding | 28 L/R, 22 top, 24 bottom | content width **1144px** |
| Page header | 268, 82, 1144, 48 | margin-bottom 16 |
| KPI row | 268, 146, 1144, 124 | 4 cards: (1144 − 48) / 4 = **274px**, gap 16 |
| Chart row | 268, 286, 1144, 252 | chart 768 + gap 16 + summary **360** |
| Table card | 268, 554, 1144, ≤ 322 | toolbar 52 + head 40 + rows 52 × n + footer 44 |
| Meta line | 268, 878, 1144, 18 | `샘플 데이터 · 데이터 기준 2026. 12. 20. 14:30` 12px `ink-500` |

With 4 body rows the table card is ~ 52 + 40 + 208 + 44 = 344px; use 4 rows for the 900px
screenshot or let the table card end at 900 and cut more rows — the page should **not** scroll
vertically in the reference render.

---

## 9. Code

### 9.1 Starter template (self-contained HTML, one screen)

```html
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />
  <link rel="stylesheet"
    href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
  <style>
    :root {
      --db-ink-900:#0F172A; --db-ink-700:#334155; --db-ink-600:#475569; --db-ink-500:#64748B;
      --db-line:#E2E8F0; --db-surface:#FFFFFF; --db-canvas:#F1F5F9; --db-surface-2:#F8FAFC;
      --db-emerald:#059669; --db-emerald-strong:#047857; --db-emerald-tint:#D1FAE5;
      --db-indigo-strong:#4338CA; --db-indigo-tint:#E0E7FF;
      --db-amber-strong:#B45309; --db-amber-tint:#FEF3C7; --db-negative:#B91C1C;
      --db-font:"Pretendard Variable",Pretendard,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;
    }
    * { box-sizing: border-box; }
    html, body { margin: 0; height: 100%; }
    body { font-family: var(--db-font); word-break: keep-all; overflow-wrap: anywhere;
           font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1;
           letter-spacing: -0.01em; color: var(--db-ink-900); background: var(--db-canvas);
           -webkit-font-smoothing: antialiased; }
    .app { display: grid; grid-template-columns: 240px minmax(0, 1fr); height: 100vh; }
    .side { background: var(--db-surface); border-right: 1px solid var(--db-line); display: flex; flex-direction: column; }
    .main { min-width: 0; display: flex; flex-direction: column; overflow: hidden; }
    .top { height: 60px; flex: none; background: var(--db-surface); border-bottom: 1px solid var(--db-line);
           display: flex; align-items: center; gap: 16px; padding: 0 28px; }
    .content { flex: 1; overflow-y: auto; padding: 22px 28px 24px; }
    .kpis { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-bottom: 16px; }
    .card { background: var(--db-surface); border: 1px solid var(--db-line); border-radius: 16px; }
    .kpi { height: 124px; padding: 18px 20px; display: flex; flex-direction: column; gap: 6px; }
    .kpi-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .kpi-label { font-size: 13px; line-height: 18px; font-weight: 600; color: var(--db-ink-600); }
    .kpi-num { font-size: 30px; line-height: 36px; font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
    .kpi-num small { font-size: 15px; font-weight: 700; color: var(--db-ink-600); margin-left: 2px; letter-spacing: 0; }
    .kpi-base { font-size: 12px; line-height: 16px; font-weight: 500; color: var(--db-ink-500); }
    .delta { display: inline-flex; align-items: center; gap: 4px; padding: 3px 8px; border-radius: 9999px;
             font-size: 12px; line-height: 16px; font-weight: 700; white-space: nowrap; }
    .delta.up { background: var(--db-emerald-tint); color: var(--db-emerald-strong); }
    .delta.down { background: #FEE2E2; color: var(--db-negative); }
    table { width: 100%; min-width: 980px; table-layout: fixed; border-collapse: collapse; }
    th { height: 40px; padding: 0 12px; text-align: left; font-size: 12px; font-weight: 700;
         color: var(--db-ink-600); background: var(--db-surface-2); white-space: nowrap;
         border-bottom: 1px solid var(--db-line); }
    td { height: 52px; padding: 0 12px; font-size: 14px; font-weight: 500; color: var(--db-ink-700);
         border-bottom: 1px solid var(--db-line); }
    th.num, td.num { text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
    td.num strong { font-weight: 700; color: var(--db-ink-900); }
    td.num .unit { font-size: 12.5px; font-weight: 600; color: var(--db-ink-600); margin-left: 1px; }
    .badge { display: inline-flex; align-items: center; gap: 6px; padding: 4px 10px 4px 8px;
             border-radius: 9999px; font-size: 12px; line-height: 16px; font-weight: 700;
             white-space: nowrap; }
    .badge::before { content: ""; width: 6px; height: 6px; border-radius: 9999px; background: currentColor; }
    .b-done { background: #D1FAE5; color: #065F46; }
    .b-sched { background: #E0E7FF; color: #3730A3; }
    .b-hold { background: #FEF3C7; color: #92400E; }
    .ent-name { display: block; font-size: 14.5px; font-weight: 700; color: var(--db-ink-900);
                white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .ent-no { display: block; font-size: 12px; font-weight: 500; color: var(--db-ink-500); }
    @media (max-width: 1023px) {
      .app { grid-template-columns: 64px minmax(0, 1fr); }
      .kpis { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
  </style>
</head>
<body>
  <div class="app">
    <aside class="side"><!-- 240px nav: brand, section labels, items with 18px icons --></aside>
    <div class="main">
      <header class="top"><!-- breadcrumb · search · period · bell · profile --></header>
      <main class="content">
        <section class="kpis">
          <article class="card kpi">
            <div class="kpi-head">
              <span class="kpi-label">이번 달 총 매출</span>
              <span class="delta up" aria-label="전월 대비 12.4% 증가">▲ 12.4%</span>
            </div>
            <div class="kpi-num">128,450,000<small>원</small></div>
            <div class="kpi-base">전월 대비 · 전월 114,280,000원</div>
          </article>
          <!-- × 3 more KPI cards -->
        </section>
        <section class="card"><!-- chart: stacked bars + direct labels --></section>
        <section class="card">
          <div style="overflow-x:auto">
            <table>
              <colgroup>
                <col style="width:44px" /><col /><col style="width:112px" />
                <col style="width:148px" /><col style="width:168px" /><col style="width:72px" />
              </colgroup>
              <thead>
                <tr>
                  <th><input type="checkbox" aria-label="전체 선택" /></th>
                  <th>사업자 / 서비스명</th><th>정산 상태</th>
                  <th class="num">정산 금액 (원)</th><th>처리일시</th><th style="text-align:right">관리</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><input type="checkbox" aria-label="한결커머스 선택" /></td>
                  <td><span class="ent-name">㈜한결커머스</span><span class="ent-no">사업자 214-86-01932</span></td>
                  <td><span class="badge b-done">정산 완료</span></td>
                  <td class="num"><strong>12,450,000</strong><span class="unit">원</span></td>
                  <td>2026. 12. 18. 14:32</td>
                  <td style="text-align:right"><button class="ghost" aria-label="한결커머스 상세 메뉴">⋯</button></td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>
      </main>
    </div>
  </div>
</body>
</html>
```

### 9.2 Tailwind / Shadcn mapping (fixing an existing template)

| Problem | Tailwind class / config | Shadcn / Radix note |
|---|---|---|
| Hangul mid-word breaks | `break-keep` on `body` (Tailwind `word-break: keep-all`) + `break-words` fallback → `[overflow-wrap:anywhere]` | Add to `globals.css` `body`, not per component |
| Digits misaligned | `tabular-nums` on every amount cell | Shadcn `Table` cells don't set it — add to the money cell and header |
| Badge wrapping | `whitespace-nowrap inline-flex items-center gap-1.5 rounded-full px-2.5 py-1 text-xs font-bold` | Shadcn `Badge` has `whitespace-nowrap` but a parent grid can still squeeze it — fix the column width |
| Table collapse | `table-fixed` + `<colgroup>`; wrapper `overflow-x-auto` + inner `min-w-[980px]` | Shadcn `Table` wrapper is `w-full overflow-auto`; add `min-w-[980px]` to `<Table>` |
| Font | `fontFamily.sans: ['"Pretendard Variable"', 'Pretendard', '-apple-system', '"Apple SD Gothic Neo"', '"Noto Sans KR"', 'sans-serif']` in `tailwind.config` | Load the Pretendard dynamic-subset CSS in the root layout |
| Letter-spacing | `tracking-[-0.01em]` body, `tracking-[-0.03em]` page title | Remove `tracking-tight` defaults that only suit Latin |
| Canvas & cards | `bg-slate-100` canvas, `bg-white border border-slate-200 rounded-2xl` | Shadcn `Card` uses `shadow-sm` + small radius — override to `rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,.04)]` |
| Semantic accents | Use tokens above, not `red-500`/`blue-500` | Map `Badge` variants to emerald/indigo/amber/red-700 families; ban `bg-blue-*` status badges |
| Charts | Tremor/Recharts: stack bars for 완료/예정, `CartesianGrid strokeDasharray="4 4" stroke="#E2E8F0"`, `tick={{ fontSize: 11.5, fill: '#64748B' }}`, `LabelList` direct labels | Remove gradients, hide default legend when one series, keep 2D |

### 9.3 Render & capture (Playwright)

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
    page = ctx.new_page()
    page.goto("file:///abs/path/kr-saas-dashboard-demo.html", wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.screenshot(path="examples/kr-saas-dashboard.png")   # 2880 × 1800
    b.close()
```

Validate before shipping: `document.documentElement.scrollWidth === 1440`,
`scrollHeight <= 900`, `document.fonts.check('700 16px "Pretendard Variable"')`, no element whose
`scrollWidth > clientWidth` inside the table except the intended horizontal scroll wrapper, and
no badge with height > 26px (a wrapped badge).

---

## 10. Output contract

```text
dashboard/
├── index.html (or app route)   ← tokens in :root, shell + components
├── dashboard.png               ← 1440×900 @2× (2880×1800) reference capture
└── notes.md                    ← sample-data notice, semantic color map, formatters, breakpoints
```

Report back with:

1. **Screen & shell** — sidebar/top bar/content widths, KPI count, chart type, table columns.
2. **Palette** — which semantic families are used for 완료/예정/보류/실패; confirm no political red/blue.
3. **Korean formatting** — sample of money, date-time, business number, delta badge strings.
4. **Checks** — §11 checklist results measured in the browser (scroll sizes, font loaded, badge
   heights, contrast pairs).
5. **Files & paths** — HTML, PNG, and any component code.

---

## 11. Validation checklist (run before delivering)

- [ ] **Viewport fits**: at 1440×900 the page has no vertical overflow in the reference render
      (`scrollHeight <= 900`); horizontal table scroll is contained in its wrapper.
- [ ] **Pretendard loaded**: `document.fonts.check('700 16px "Pretendard Variable"') === true`;
      fallback stack includes Noto Sans KR / Apple SD Gothic Neo / Malgun Gothic.
- [ ] `word-break: keep-all` on `body`; no Korean word breaks mid-word; captions/subtitles wrap at
      spaces.
- [ ] Every money/number cell and its header is **right-aligned** and `tabular-nums`; amounts
      show `원` suffix or `(원)` in the header, never `₩` or `KRW`.
- [ ] `table-layout: fixed` + `<colgroup>`; status column fixed width; status badge is a single
      line (height ≤ 26px) with `white-space: nowrap`.
- [ ] 4 KPI cards equal height (124px) and width; each has label, 30px number + unit, baseline line
      with `전월 대비`, and a delta badge with arrow + sign (not color alone).
- [ ] Chart is 2D, single accent family, has title + period + unit, direct labels, and an
      accessible `<title>`/`<desc>`.
- [ ] Dates `2026. 12. 18. 14:32`, business numbers `214-86-01932`, counts `1,248건`, deltas
      `▲ 12.4%` / `▼ 2.3%` with `−` for minus.
- [ ] **Contrast AA**: body ≥ 4.5:1; no `#64748B` on `#F1F5F9`; no white on `#059669` for small
      text; `#D97706` and `#94A3B8` never used for text.
- [ ] **Palette**: Slate neutral + semantic emerald/indigo/amber (+ red only for failure/negative);
      no political red/blue fills, no red-vs-blue split, no purple gradients or heavy shadows.
- [ ] Sample data labeled (`샘플 데이터` + as-of timestamp); fictional company names only.
- [ ] Focus-visible rings on buttons, tabs, checkboxes, row actions; icon-only buttons have
      `aria-label`; checkbox has a 40px hit area.
- [ ] Empty, loading, and error states specified (not just the happy path).

---

## 12. Don'ts

- Don't drop Korean text into a template without `word-break: keep-all` — "정산 / 상태" shredding
  is the #1 tell of a localized foreign admin kit.
- Don't use proportional numerals or left-aligned amounts for money columns; don't mix `₩`,
  `원`, and `KRW` in the same table.
- Don't let a status badge wrap, truncate, or be sized by content in an `auto` table column.
- Don't use `table-layout: auto` with long Korean entity names — the money column collapses first.
- Don't hide columns on mobile instead of scrolling; never turn a dense operator table into cards
  by default.
- Don't use saturated political red/blue as fills (`#E61E2B`, `#D32F2F`, `#FF0000`, `#004EA2`,
  `#0B4DA2`, `#1565C0`, `#0000FF`) or place a red card beside a blue card.
- Don't use purple gradients, glassmorphism, colored shadows, 3D charts, rainbow chart palettes,
  emoji as icons, or dark-mode-only dashboards without a light default.
- Don't style delta badges with color only — always arrow + signed number + `전월 대비` baseline.
- Don't put fake real-brand logos, real 사업자등록번호, or real financial figures in a demo; label
  samples as 가상/샘플 데이터.
- Don't shrink body text below 12px or table text below 13.5px to fit more rows; raise density
  with tighter row height (48px) instead.
