---
name: kr-checkout-ui
description: "Design and build Korean checkout, order-form (주문서), payment, and delivery-tracking (배송조회) screens in the clean Naver Shopping / Naver Pay style — white cards on a soft #F5F6F8 canvas with Naver green (#03C75A / #00DE5A) as the single point color. Covers the Korean order flow: product summary, shipping address and delivery-request select (배송 요청사항), discount / coupon / point row (할인·포인트·적립금), simplified payment methods (간편결제·카드·계좌이체) as selected-tint radio rows, a final payment summary with right-aligned tabular-nums won amounts, a fixed bottom 'N원 결제하기' CTA with safe-area, and a real-time delivery timeline. Mobile 390–430px single-column order sheet and desktop 2-column layout (main form + sticky summary). Use when asked to make a Korean 주문서, 결제 화면, 배송조회, checkout page, or Naver Pay-style payment UI."
license: MIT
---

# Korean Checkout, Payment & Delivery Tracking (`kr-checkout-ui`)

A design-engineering skill for the **Korean order → pay → track flow** in the crisp, trustworthy
Naver Shopping / Naver Pay idiom: white card sections separated on a soft grey canvas, a single
clean green point color, generous touch targets, a fixed bottom `N원 결제하기` button, and a
delivery timeline that reads at a glance.

Reference render: [`examples/kr-checkout-ui-demo.html`](../../examples/kr-checkout-ui-demo.html)
→ [`examples/kr-checkout-ui.png`](../../examples/kr-checkout-ui.png) — three 390 × 844 mobile
screens (주문서·결제 / 결제 완료 / 배송조회) plus a 1280px desktop two-column checkout, captured at
2×. The shop `제주담장`, payment brand `그린페이`, and all figures are fictional sample data; this
is an independent design interpretation of public Korean checkout patterns, not affiliated with or
endorsed by Naver or any brand.

---

## 1. When to use

- Korean **주문서 / 결제** pages: product summary → shipping → discounts & points → payment method →
  final amount → pay button.
- Korean **모바일 커머스 checkout** (390–430px, single column, fixed bottom CTA) and its
  **desktop two-column** counterpart (form left, sticky amount summary right).
- **배송조회 / 실시간 배송 추적** screens: status hero, carrier & tracking number, vertical
  timeline with timestamps.
- **결제 완료** screens (order number, amount paid, next-step buttons).
- Localizing a Stripe Checkout / Shopify / Tailwind storefront template into a Korean
  주문서 with 원 amounts, Korean addresses, and Korean payment methods.

**Do not** use this skill for a settlement/admin dashboard (`kr-saas-dashboard`), a consumer
fintech spending screen (`toss-clean-ui`), card-news (`editorial-card-news`), or a pop-up landing
(`seongsu-pop-landing`). Do not reproduce Naver's logo, wordmark, or proprietary illustrations —
use a neutral green square mark or the user's own brand, and call the payment brand what the
project calls it.

---

## 2. The flow & screen anatomy

```text
  장바구니  ──▶  주문서 / 결제  ──▶  결제 완료  ──▶  배송조회
   (cart)        (checkout)          (complete)      (tracking)
```

| Screen | Job | Key blocks (top → bottom) |
|---|---|---|
| **주문서 / 결제** | Review one order and pay it in the fewest taps | App bar → 상품 정보 → 배송지 + 배송 요청사항 → 할인·포인트·적립금 → 결제 수단 → 결제 금액 → fixed `N원 결제하기` |
| **결제 완료** | Reassure: paid, for what, where it goes next | Green check hero + `결제가 완료되었어요` + 주문번호 → 주문 상품 → 배송지 → 결제 수단 → `배송 조회하기` (primary) + `쇼핑 계속하기` (secondary) |
| **배송조회** | Answer "where is my parcel, when does it arrive" | App bar → status hero (`배송 중 · 오늘 도착 예정`) → 주문 상품 → 배송 정보 (택배사·운송장번호·복사) → vertical timeline (newest first) → bottom bar `배송 문의` / `수령 확인` |

Desktop checkout uses the same block order in a single left column, with the **결제 금액** block
lifted into a sticky right-hand card that ends in the `N원 결제하기` button.

---

## 3. Hard rules (never break)

1. **One point color: green.** Naver green `#03C75A` (and bright `#00DE5A` for small highlights)
   marks the brand square, the primary CTA, selected radios/rows, active timeline nodes, links and
   N-like point rewards. Everything else is white, cool grey, and ink. No purple gradients, no
   rainbow category chips, no second accent.
2. **White card sections on a soft grey canvas.** Canvas `#F5F6F8`; white sections radius 16px
   with 16px padding, separated by **8px gaps** on mobile (12px side margins) and **16px gaps** on
   desktop. Never a green page background, never full-bleed grey forms.
3. **Korean typography everywhere.** Pretendard, `word-break: keep-all`, `overflow-wrap: anywhere`,
   `font-variant-numeric: tabular-nums`, tracking `-0.01em` body / `-0.02em` headings.
4. **All won amounts are tabular and right-aligned.** Breakdown rows are `label left · amount
   right`; the final amount is the largest number on screen; discounts carry `−` (`−3,000원`) and
   points/earnings carry `+` (`+289P`). Inline format is `26,900원` — never `₩26,900` or `KRW`.
5. **Green is never small text on white.** `#03C75A` is only 2.25:1 on white — use it for fills,
   marks, and graphics. Small green text uses `--ck-green-deep` `#007A3D` (5.45:1). White label on
   `#03C75A` CTA is the brand signature (§5.2 for the AA-strict alternative).
6. **Mobile 390–430px is the primary layout.** Single column, 44px minimum touch targets, 52px
   primary CTA fixed at the bottom above `env(safe-area-inset-bottom)`, and ≥ 96px bottom padding
   on the scroll content so the bar never covers the last row. Desktop (≥ 1024px) is a two-column
   layout: form column + 380px sticky summary card.
7. **Every destructive or money action is explicit.** The CTA states the exact amount —
   `26,900원 결제하기` — and never just `결제`. Agreement checkboxes sit immediately above the
   CTA on desktop; on mobile a one-line summary `결제 시 이용약관에 동의합니다` with links sits above
   the fixed bar.
8. **Status is never color-only.** Selected payment means green border **+** filled radio **+**
   tinted row; timeline completed steps carry a check icon and timestamp; discount amounts carry
   `−` and the label `할인`.
9. **Honest, fictional-safe demo.** Sample shop, payment brand, tracking number, and products are
   fictional and labeled `샘플 데이터` where ambiguity is possible. No real brand logos.

---

## 4. Layout & responsive rules

### 4.1 Mobile (390–430px, design at 390px)

| Zone | Size | Rule |
|---|---|---|
| App bar | h **52px**, white, 1px bottom `#EEF0F3` | Back chevron 24px (44px tap area) left; title `주문서` 17px/24 700 centered; optional right icon (홈/닫기) 24px |
| Canvas | `#F5F6F8` | Scroll area; padding `8px 12px 104px` |
| Card | white, radius **16px**, padding **16px**, margin-bottom **8px** | No heavy shadows — `0 1px 2px rgba(17,24,39,.03)` at most; hairline border `#EEF0F3` optional |
| Section title | 15px/22 **700** `#111827`, margin-bottom 12px | Add a right-aligned `변경` text button (12.5px/700 `#007A3D`) where the section is editable |
| Row | h 32–36px | Label 13px/500 `#4B5563` left, value 13.5px/600 `#1F2937` right, tabular |
| Fixed bottom bar | h **76px** + `env(safe-area-inset-bottom)` | White, top hairline + soft upward shadow `0 -6px 16px rgba(17,24,39,.06)`, padding `12px 12px`, one full-width **52px** CTA radius 12px |
| Touch target | ≥ 44px | Rows that are tappable (select, address, payment option) are ≥ 48px; radios/checkboxes get 44px hit areas |
| Content bottom padding | ≥ **104px** | Keeps the last card clear of the fixed bar |

### 4.2 Desktop (≥ 1024px, reference 1280px)

```text
┌─────────────────────────────────────────────────────────────────────────┐  header 64px
│  ● 초록장터        검색…                              장바구니  주문내역  내정보 │
├─────────────────────────────────────────────────────────────────────────┤
│  주문/결제  ›  주문서                      ① 장바구니 ─ ② 주문서 ─ ③ 결제 완료 │
│                                                                         │
│  ┌ main form  800px ─────────────────────────────┐  ┌ aside 380px ────┐ │
│  │ [ 주문 상품 ]                                  │  │ 최종 결제 금액   │ │
│  │ [ 배송지 정보 ]                                │  │ 상품금액  28,900 │ │
│  │ [ 할인·포인트 ]                                │  │ 배송비    +3,000 │ │
│  │ [ 결제 수단 ]                                  │  │ 할인     −5,000 │ │
│  │                                                │  │ ───────────────  │ │
│  │                                                │  │ 총 결제 26,900원 │ │
│  │                                                │  │ ☑ 약관 동의…     │ │
│  │                                                │  │ [26,900원 결제]  │ │
│  └────────────────────────────────────────────────┘  └─────────────────┘ │
└─────────────────────────────────────────────────────────────────────────┘
```

| Zone | Size | Rule |
|---|---|---|
| Header | h **64px**, white, 1px bottom `#E5E7EB` | Brand mark (green 28px rounded square + wordmark 18px/800), search 320×40, right text links 13.5px/600 |
| Page header row | h 56px, margin-bottom 16px | Breadcrumb 12.5px `#6B7280`; title `주문서` 22px/30 **700**; step indicator right: 3 steps with numbered 22px circles, active step green fill + white number, done step green check, upcoming `#D1D5DB` |
| Content | max-width **1216px**, padding 20px 32px 40px | Canvas `#F5F6F8` |
| Grid | `minmax(0,1fr) 380px`, gap **24px** | Left column: form cards (radius 16, padding 20–24, gap 16). Right: summary card `position: sticky; top: 88px` |
| Summary card | 380px, padding 24px, radius 16px | Title `최종 결제 금액` 17px/700 → breakdown rows 32px → hairline → total row (24px/800) → point reward line → 18px gap → agreement block → **54px** CTA |
| Breakpoint < 1024px | single column | Summary card moves directly above the bottom CTA area; mobile fixed bar takes over below 768px |
| < 768px | mobile layout (§4.1) | No horizontal scroll; cards 12px side margins |

---

## 5. Color system & tokens (`--ck-*`)

### 5.1 Core tokens

| Token | Hex | Role |
|---|---|---|
| `--ck-green` | `#03C75A` | **Brand point.** Logo square, primary CTA fill, selected radio/row border, active timeline node, focus ring |
| `--ck-green-bright` | `#00DE5A` | Hover sheen, small highlight marks, N+ badge dot — **graphics only** (1.81:1 on white) |
| `--ck-green-strong` | `#029A47` | Green graphics/icons that need ≥ 3:1; pressed CTA |
| `--ck-green-deep` | `#007A3D` | All small green **text** on white/tint (5.45:1; 5.01:1 on `#EAF9F0`) — links, `변경`, active labels, AA-strict CTA fill |
| `--ck-green-soft` | `#EAF9F0` | Selected banner bg, N+ reward chip bg, status hero tint |
| `--ck-green-wash` | `#F1FBF6` | Selected payment-row background (subtle) |
| `--ck-green-tint` | `#D5F5E3` | Point/완료 badge bg, timeline halo |
| `--ck-green-ink` | `#053B24` | Optional deepest green for large hero text over green-soft |
| `--ck-ink-900` | `#111827` | Headlines, final amount, product names |
| `--ck-ink-800` | `#1F2937` | Section titles, strong values |
| `--ck-ink-700` | `#374151` | Body text, form values |
| `--ck-ink-600` | `#4B5563` | Labels, secondary text (7.56:1 white / 6.99:1 canvas) |
| `--ck-ink-500` | `#6B7280` | Captions and helper text **on white only** (4.83:1; 4.47 on canvas — use `#4B5563` there) |
| `--ck-ink-400` | `#9CA3AF` | Placeholder, disabled glyphs, upcoming timeline text — never essential info |
| `--ck-line` | `#E5E7EB` | Card dividers, input borders, radio outlines |
| `--ck-line-soft` | `#EEF0F3` | App bar hairline, card border |
| `--ck-line-strong` | `#D1D5DB` | Hover borders, disabled fills, upcoming timeline nodes |
| `--ck-surface` | `#FFFFFF` | Cards, app bar, bottom bar |
| `--ck-surface-2` | `#F9FAFB` | Inner tiles, thumbnails background, input fill |
| `--ck-canvas` | `#F5F6F8` | Page background |
| `--ck-sale` | `#C81E1E` | Discount `−` amounts, error text, required asterisk (5.74:1 on white) |
| `--ck-sale-soft` | `#FEF2F2` | Error banner bg |
| `--ck-on-green` | `#FFFFFF` | Text/icon on green fills |
| `--ck-disabled-bg` | `#E5E7EB` | Disabled buttons (`#9CA3AF` text) |

```css
:root {
  --ck-green: #03C75A; --ck-green-bright: #00DE5A; --ck-green-strong: #029A47;
  --ck-green-deep: #007A3D; --ck-green-soft: #EAF9F0; --ck-green-wash: #F1FBF6;
  --ck-green-tint: #D5F5E3;
  --ck-ink-900: #111827; --ck-ink-800: #1F2937; --ck-ink-700: #374151;
  --ck-ink-600: #4B5563; --ck-ink-500: #6B7280; --ck-ink-400: #9CA3AF;
  --ck-line: #E5E7EB; --ck-line-soft: #EEF0F3; --ck-line-strong: #D1D5DB;
  --ck-surface: #FFFFFF; --ck-surface-2: #F9FAFB; --ck-canvas: #F5F6F8;
  --ck-sale: #C81E1E; --ck-sale-soft: #FEF2F2;
  --ck-on-green: #FFFFFF; --ck-disabled-bg: #E5E7EB;

  --ck-r-card: 16px; --ck-r-ctrl: 12px; --ck-r-input: 10px; --ck-r-pill: 9999px;
  --ck-shadow-bar: 0 -6px 16px rgba(17, 24, 39, 0.06);
  --ck-shadow-card: 0 1px 2px rgba(17, 24, 39, 0.03);
  --ck-font: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont,
    "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
}
```

### 5.2 Where green is allowed (and how contrast works)

| Element | Fill | Text/icon |
|---|---|---|
| Brand square (28px, radius 8) | `#03C75A` | white geometric mark |
| Primary CTA (`26,900원 결제하기`) | `#03C75A` | `#FFFFFF` 17px/700 — **brand signature (2.25:1)**; see AA note |
| Selected payment row | `#F1FBF6` bg + `1.5px #03C75A` border | title `#111827`, radio `#03C75A` |
| Radio / checkbox checked | `#03C75A` | white tick; outer ring `#03C75A` |
| Active timeline node | `#03C75A` | white check; halo `#D5F5E3` |
| Link / `변경` / `복사` text button | transparent | `#007A3D` 700 |
| N+ reward chip / banner | `#EAF9F0` or `#D5F5E3` | `#007A3D` 700 (`+289P`) |
| Status hero `배송 중` | `#EAF9F0` card | `#007A3D` 700 on tint |

**AA note (be honest in code review):** white 17px bold on `#03C75A` measures **2.25:1** — below
WCAG AA even for large text (3:1). It is the authentic Naver Pay CTA look and this skill keeps it
as the default brand button. Where an accessibility audit is mandatory, swap the CTA fill to
`--ck-green-deep #007A3D` (white text **5.45:1**) or `--ck-green-strong #029A47` (white **3.67:1**,
passes AA only at ≥ 18.66px bold), and keep `#03C75A` for the logo, borders, and graphics. Never
put small green text in `#03C75A` / `#00DE5A` on white.

### 5.3 Measured contrast (WCAG AA)

| Foreground / background | Ratio | Use |
|---|---|---|
| `#111827` on `#FFFFFF` / `#F5F6F8` | 17.74 / 16.41:1 | Titles, product names, final amount ✓ |
| `#374151` on `#FFFFFF` | 10.31:1 | Body, form values ✓ |
| `#4B5563` on `#FFFFFF` / `#F5F6F8` | 7.56 / 6.99:1 | Labels, secondary text ✓ |
| `#6B7280` on `#FFFFFF` / `#F1FBF6` | 4.83 / 4.57:1 | Captions, helper text ✓ |
| `#6B7280` on `#F5F6F8` / `#EAF9F0` | 4.47 / 4.44:1 | ✗ — use `#4B5563` there |
| `#9CA3AF` on `#FFFFFF` | 2.54:1 | Placeholder / disabled / upcoming text only |
| `#007A3D` on `#FFFFFF` / `#EAF9F0` | 5.45 / 5.01:1 | Green links, `변경`, `+289P`, active labels ✓ |
| `#FFFFFF` on `#007A3D` | 5.45:1 | AA-strict CTA ✓ |
| `#FFFFFF` on `#029A47` | 3.67:1 | Large text only (≥ 18.66px bold) |
| `#FFFFFF` on `#03C75A` | 2.25:1 | Brand CTA signature — AA-strict builds swap to `#007A3D` |
| `#03C75A` on `#FFFFFF` | 2.25:1 | Fills, borders, marks, graphics only |
| `#C81E1E` on `#FFFFFF` / `#FEF2F2` | 5.74 / 5.24:1 | Discount `−` amounts, errors, required `*` ✓ |
| `#111827` on `#EAF9F0` | 16.31:1 | Text on selected/status tint ✓ |

Rule: body text ≥ 4.5:1; large text (≥ 24px, or ≥ 18.66px bold) ≥ 3:1; UI component boundaries
(radio, input border, timeline rail) ≥ 3:1 against adjacent color where practical (`#D1D5DB` is
1.47:1 — pair it with a filled shape or label, never as the only state cue).

---

## 6. Korean typography, numbers & copy

### 6.1 Type scale

| Role | Mobile (px) | Desktop (px) | Weight | Notes |
|---|---|---|---|---|
| App bar title | 17 / 24 | — | 700 | centered, `-0.02em` |
| Page title | — | 22 / 30 | 700 | `-0.03em` |
| Complete hero | 20 / 28 | — | 800 | `결제가 완료되었어요` |
| Status hero (`배송 중`) | 20 / 28 | 22 / 30 | 800 | + green sub `오늘 도착 예정` 14/20 700 |
| Section title | 15 / 22 | 17 / 24 | 700 | `-0.02em` |
| Product name | 14 / 20 | 15 / 22 | 700 | max 2 lines (mobile), ellipsis after 2 |
| Option / meta | 12.5 / 18 | 13 / 19 | 500 | `#6B7280` |
| Row label | 13 / 18 | 14 / 20 | 500 | `#4B5563` |
| Row value | 13.5 / 19 | 14 / 20 | 600 | `#1F2937`, right, tabular |
| Amount (list) | 14 / 20 | 15 / 22 | 700 | `#111827`, right, tabular |
| Final amount | 18 / 26 | 24 / 32 | 800 | `-0.03em`, tabular + `원` 14/16 700 |
| CTA label | 17 / 24 | 18 / 24 | 700 | white |
| Badge / chip | 11 / 15 | 11.5 / 16 | 700 | nowrap pill |
| Caption / helper | 12 / 17 | 12.5 / 18 | 500 | `#6B7280` on white |
| Timeline time | 12 / 17 | 12.5 / 18 | 600 | `#6B7280` tabular |
| Timeline title | 14 / 20 | 14.5 / 21 | 700 | active `#111827`, done `#374151`, upcoming `#9CA3AF` |

### 6.2 Formatting & copy

| Data | Korean format | Avoid |
|---|---|---|
| Price | `28,900원`, `26,900원` (no space) | `₩28,900`, `28,900 원`, `KRW` |
| Discount | `−3,000원` (U+2212) with label `상품 할인`, `쿠폰 할인` | `-3,000원` without a label |
| Points | `2,000P`, `보유 1,240P`, `+289P 적립 예정` | `289 points` |
| Quantity | `수량 1개` or stepper `− 1 +` | `x1` in Korean copy |
| Free shipping | `무료배송` chip or `0원` + strikethrough original `3,000원` | `FREE` |
| Address | `경기도 성남시 분당구 판교역로 166, 101동 1203호 (백현동)` — road name + building + `(동)` | English romanization |
| Phone | `010-4821-7350` | `+82 10-…` |
| Order number | `20261220-84921736` (date + 8 digits), tabular | `#84921736` |
| Tracking number | `6412-8390-1175` with `복사` button | unhyphenated blob |
| Date / time | `12월 20일 (일) 오후 6시 전`, `12월 20일 오전 9:12` | `2026-12-20 18:00`, `PM` |
| Delivery requests | `문 앞에 놓아주세요` / `경비실에 맡겨주세요` / `배송 전 연락주세요` / `직접 입력` | `Leave at door` |
| Payment methods | `그린페이 머니·포인트`, `신용/체크카드`, `계좌이체`, `무통장입금` | `Credit Card`, `Bank Transfer` |
| CTA | `26,900원 결제하기` (amount + `결제하기`) | `결제`, `Pay now`, `Checkout` |
| After payment | `결제가 완료되었어요`, `배송 조회하기`, `쇼핑 계속하기` | `Payment Successful!` |
| Delivery status | `결제 완료` → `상품 준비` → `상품 인수` → `배송 중` → `배송 완료` | `Pending`, `In transit` |
| Tone | 해요체, calm and factual; no exclamation marks or hype in money moments | `최대 90% 할인!`, `지금 바로!` |

---

## 7. Component specs

### 7.1 Product summary card (상품 정보)

- Section title `주문 상품 1` (or `상품 정보`, 15px/700) with seller line `제주담장` 12.5px `#6B7280`
  optional above.
- Row: 64×64 thumbnail (radius 10, `#F9FAFB` bg or product photo, 1px `#EEF0F3`), gap 12px;
  text column: product name 14px/700 (2 lines max, `keep-all`), option line 12.5px `#6B7280`
  (`옵션: 5kg · 1박스`), bottom row qty (`수량 1개` 12.5px `#6B7280`) left and price
  (`28,900원` 14px/700 tabular) right.
- Card footer row after hairline: `배송비` label left, `3,000원` right (or `무료배송` chip in
  `#EAF9F0` / `#007A3D`).
- Desktop shows each item row 72–80px tall with a `판매자` sub-header and a `주문 취소` etc. not
  needed on the checkout itself.

### 7.2 Shipping address card (배송지)

- Header row: `배송지` title + `변경` text button (`#007A3D`, 12.5px/700, 44px tap area) right.
- Recipient row: `김도현` 14px/700 + `기본배송지` chip (11px/700, `#007A3D` on `#EAF9F0`, radius
  9999, padding 2px 8px) + phone `010-4821-7350` 12.5px `#6B7280` tabular.
- Address: 13.5px/20 `#374151`, max 2 lines, `keep-all` — `경기도 성남시 분당구 판교역로 166, 101동
  1203호 (백현동)`; optional `배송메모` line below.
- **Delivery request select (배송 요청사항):** full-width 44px select, white bg, 1px `#E5E7EB`,
  radius 10, padding 0 12px, 13px/600 `#1F2937`, chevron 16px `#6B7280`. Options: `문 앞에
  놓아주세요`, `경비실에 맡겨주세요`, `배송 전 연락주세요`, `직접 입력`. When `직접 입력` is chosen
  a 44px text input appears below. Label above: `배송 요청사항` 12px/600 `#6B7280`.
- Desktop form variant: label 110px left column (13.5px/600 `#4B5563`) + field column; inputs
  44px, radius 10, 1px `#E5E7EB`, focus border `#03C75A` + 3px `rgba(3,199,90,.16)` ring.

### 7.3 Discount / point / reward card (할인·포인트·적립금)

Rows of 34–36px: label left (`상품 할인`, `쿠폰 할인`, `포인트 사용`), control/value right.

| Row | Right side |
|---|---|
| 상품 할인 | `−3,000원` (`#C81E1E` 600, tabular) |
| 쿠폰 할인 | `−2,000원` + small `쿠폰 변경` text button, or `적용 가능한 쿠폰 1장` helper |
| 포인트 사용 | input `0` (44px, right-aligned tabular, suffix `P` inside) + `전액 사용` ghost button (`#007A3D` text, `#EAF9F0` bg, 36px, radius 10); helper `보유 1,240P` 12px `#6B7280` |
| 적립 예정 | `+289P` in `#007A3D` 700 + N+ chip (`#03C75A` dot on `#D5F5E3`, text `#007A3D`) |

- Points can never exceed the payable amount; clamp the input and state the max (`최대 26,900P`).
- All amounts update the final summary live — the summary is the single source of truth.

### 7.4 Payment method card (결제 수단)

- Section title `결제 수단` 15px/700.
- Vertical list of radio rows, gap 8px, each **≥ 52px**, padding 0 14px, radius **12px**, 1px
  `#E5E7EB`, white; contents: radio 20px + brand mark (optional 28px square) + label 14px/700
  `#111827` + sub 12px `#6B7280` + right-side chevron/info.
- **Selected state:** `1.5px #03C75A` border, bg `#F1FBF6`, radio outer `#03C75A` with a 10px
  `#03C75A` center dot; label stays `#111827`. Do not color the whole row green.
- Options in order: **간편결제** (`그린페이 머니·포인트`, sub `잔액 45,200원 · 289P 적립 예정`) →
  **신용/체크카드** (sub `등록 카드 2장`) → **계좌이체** (sub `실시간 이체`) → **무통장입금**
  (sub `입금 확인 후 발송`). Collapse the rest behind `다른 결제 수단 더 보기` if > 4.
- Brand mark: 28px radius 8 green square with a white letter/mark — never a real third-party logo
  unless the project has rights.
- If a simplified payment balance is insufficient, keep the row selectable but show inline helper
  `잔액 부족 · 다른 결제 수단을 선택해 주세요` in `#C81E1E` 12px.

### 7.5 Payment summary (결제 금액) & agreement

- Title `결제 금액` (mobile) / `최종 결제 금액` (desktop card).
- Breakdown rows (h 32px): `상품금액 28,900원` · `배송비 +3,000원` · `할인 −5,000원` (`#C81E1E`) ·
  `포인트 사용 −0원` → hairline → total row: label `총 결제 금액` 15px/700 + amount **18px/800**
  mobile (24px desktop) tabular + `원` suffix smaller.
- Reward line under total: N+ chip + `289P 적립 예정` 12.5px `#007A3D` (on `#EAF9F0` strip radius
  10, padding 8px 10px on mobile; plain line on desktop).
- **Agreement block** (desktop summary + mobile above bar as one-line text): all-agree checkbox
  row `전체 동의` 14px/700 with 24px checkbox; child rows `전자상거래 이용약관 동의 (필수)`,
  `개인정보 수집·이용 동의 (필수)`, `결제 진행 동의 (필수)` 12.5px `#4B5563`; 20px checkbox with
  4px radius; checked fill `#03C75A` with white tick.
- Do not hide fees: shipping and discount lines are always broken out before the total.

### 7.6 Fixed bottom CTA (mobile)

```css
.cta-bar {
  position: fixed; left: 0; right: 0; bottom: 0; z-index: 40;
  padding: 12px 12px calc(12px + env(safe-area-inset-bottom));
  background: #FFFFFF;
  border-top: 1px solid #EEF0F3;
  box-shadow: 0 -6px 16px rgba(17, 24, 39, 0.06);
}
.cta {
  width: 100%; height: 52px; border: 0; border-radius: 12px;
  background: #03C75A; color: #FFFFFF;
  font-size: 17px; line-height: 24px; font-weight: 700; letter-spacing: -0.01em;
  white-space: nowrap; font-variant-numeric: tabular-nums;
}
```

- The label is always `[총 결제 금액]원 결제하기`, e.g. `26,900원 결제하기`.
- Optional left slot (total recap `총 26,900원`) only when the CTA label cannot hold the amount.
- Disabled: `#E5E7EB` bg, `#9CA3AF` text, no shadow.
- Pushing the button shows a spinner inside it (`결제 중…`) — never a full-screen spinner.
- Desktop: same button style at 54px height, radius 12px, inside the sticky summary card (no
  fixed bar).

### 7.7 Delivery tracking (배송조회)

- **Status hero card** (white or `#EAF9F0` tint): status `배송 중` 20px/800 `#111827`, right-aligned
  green pill `오늘 도착 예정` (`#007A3D` on `#D5F5E3`), sub line `12월 20일 (일) 오후 6시 전 도착
  예정` 13px `#4B5563`. A 4px progress track (radius 9999) can sit below with 80% fill `#03C75A`.
- **Order product row**: 56px thumb + name 14px/700 + `1개 · 26,900원` 12.5px `#6B7280`; right
  text link `주문 상세` (`#007A3D`).
- **Shipping info card**: rows `택배사 CJ대한통운`, `운송장번호 6412-8390-1175` (tabular) + inline
  `복사` button (32px, `#EAF9F0` bg, `#007A3D` 12px/700, radius 8), `받는 분 김도현 · 010-4821-7350`,
  `받는 주소 경기도 성남시 분당구 판교역로 166, 101동 1203호 (백현동)` (2 lines, `keep-all`).
- **Timeline (`배송 진행 상황`)**: vertical rail 2px at x=7px (left), rows padding-bottom 18px;
  newest first. Node styles:
  - **active** (most recent event): 16px circle `#03C75A` with 3px `#D5F5E3` halo, inner dot
    white; title 14px/700 `#111827`; time 12px `#6B7280` tabular; desc 12.5px `#4B5563`.
  - **done**: 16px circle `#03C75A` with white check (10px); rail below `#03C75A`; title 14px/600
    `#374151`.
  - **upcoming** (e.g. `배송 완료`): 16px white circle with 2px `#D1D5DB` border; title/desc
    `#9CA3AF`; rail `#E5E7EB`.
- Steps: `배송 출발` → `허브 터미널 입고` → `상품 인수` → `상품 준비` → `결제 완료` (or the
  5-stage label set `결제 완료 → 상품 준비 → 상품 인수 → 배송 중 → 배송 완료` when each event is
  a stage). Show real timestamps (`12월 20일 오전 9:12`).
- Bottom bar (mobile): white, hairline, 72px + safe area, two buttons: secondary `배송 문의`
  (white, 1px `#E5E7EB`, 52px) + primary `수령 확인` (`#03C75A`, 52px, flex 1.2).

### 7.8 Payment complete (결제 완료)

- Centered green check circle 56px (`#03C75A` fill, white check 26px) with 8px `#D5F5E3` halo;
  headline `결제가 완료되었어요` 20px/800; sub `주문번호 20261220-84921736` 12.5px `#6B7280`
  tabular.
- Summary card: product row, `결제 금액 26,900원` row (700), `결제 수단 그린페이 머니·포인트`,
  green reward strip `289P가 적립 예정이에요` (`#EAF9F0`, `#007A3D`).
- Buttons: primary `배송 조회하기` (52px green) → `쇼핑 계속하기` (48px secondary white).

### 7.9 Buttons, inputs, chips

| Control | Height | Radius | Style |
|---|---|---|---|
| Primary CTA | 52px mobile / 54px desktop | 12px | `#03C75A`, white 17–18px/700; pressed `#029A47`; focus ring 3px `rgba(3,199,90,.25)` |
| Secondary button | 48–52px | 12px | white, 1px `#E5E7EB`, `#1F2937` 15px/700 |
| Text button (`변경`, `복사`) | 32–44px tap | 8px | `#007A3D` 12.5px/700; `복사` sits on `#EAF9F0` pill |
| Input / select | 44px | 10px | white, 1px `#E5E7EB`, 13px/500–600 `#1F2937`; placeholder `#9CA3AF`; focus border `#03C75A` + 3px ring |
| Radio | 20px (44px hit) | 9999px | off: 1.5px `#D1D5DB` white; on: 1.5px `#03C75A` + 10px dot `#03C75A` |
| Checkbox | 20–24px (44px hit) | 5px | off: 1.5px `#D1D5DB` white; on: `#03C75A` fill + white tick |
| Chip / badge | 22–24px | 9999px | `기본배송지`: `#007A3D` on `#EAF9F0`; `N+`: `#007A3D` on `#D5F5E3`; `무료배송`: same; `오늘 도착 예정`: `#007A3D` on `#D5F5E3`; info: `#4B5563` on `#F3F4F6` |
| Divider | 1px | — | `#E5E7EB` (inside cards), 8px `#F5F6F8` gap (between cards) |

---

## 8. Code: starter HTML (mobile checkout) & capture

### 8.1 Mobile order sheet skeleton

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
      --ck-green:#03C75A; --ck-green-deep:#007A3D; --ck-green-soft:#EAF9F0; --ck-green-wash:#F1FBF6;
      --ck-green-tint:#D5F5E3; --ck-ink-900:#111827; --ck-ink-700:#374151; --ck-ink-600:#4B5563;
      --ck-ink-500:#6B7280; --ck-line:#E5E7EB; --ck-surface:#FFFFFF; --ck-canvas:#F5F6F8;
      --ck-sale:#C81E1E;
      --ck-font:"Pretendard Variable",Pretendard,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;
    }
    * { box-sizing: border-box; }
    html, body { margin: 0; }
    body { font-family: var(--ck-font); word-break: keep-all; overflow-wrap: anywhere;
           font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1;
           letter-spacing: -0.01em; color: var(--ck-ink-900); background: var(--ck-canvas);
           -webkit-font-smoothing: antialiased; }
    .app { max-width: 430px; margin: 0 auto; min-height: 100vh; padding: 8px 12px 104px; }
    .appbar { position: sticky; top: 0; z-index: 30; height: 52px; background: #fff;
              border-bottom: 1px solid #EEF0F3; display: flex; align-items: center;
              justify-content: center; font-size: 17px; font-weight: 700; }
    .card { background: var(--ck-surface); border-radius: 16px; padding: 16px; margin-bottom: 8px;
            box-shadow: 0 1px 2px rgba(17,24,39,.03); }
    .sec-title { margin: 0 0 12px; font-size: 15px; line-height: 22px; font-weight: 700;
                 display: flex; align-items: center; justify-content: space-between; }
    .sec-title button { border: 0; background: transparent; color: var(--ck-green-deep);
                        font: inherit; font-size: 12.5px; font-weight: 700; padding: 8px; margin: -8px; }
    .row { display: flex; align-items: center; justify-content: space-between; min-height: 32px;
           font-size: 13px; color: var(--ck-ink-600); }
    .row b { font-size: 13.5px; font-weight: 600; color: #1F2937; }
    .row .sale { color: var(--ck-sale); font-weight: 600; }
    .pay-row { display: flex; align-items: center; gap: 10px; min-height: 52px; padding: 0 14px;
               border: 1px solid var(--ck-line); border-radius: 12px; background: #fff; margin-bottom: 8px; }
    .pay-row.selected { border: 1.5px solid var(--ck-green); background: var(--ck-green-wash); }
    .radio { width: 20px; height: 20px; border-radius: 9999px; border: 1.5px solid #D1D5DB;
             background: #fff; flex: none; display: grid; place-items: center; }
    .selected .radio { border-color: var(--ck-green); }
    .selected .radio::after { content: ""; width: 10px; height: 10px; border-radius: 9999px; background: var(--ck-green); }
    .total-row { display: flex; align-items: baseline; justify-content: space-between;
                 padding-top: 12px; border-top: 1px solid var(--ck-line); margin-top: 8px; }
    .total-row strong { font-size: 18px; line-height: 26px; font-weight: 800; letter-spacing: -0.03em; }
    .cta-bar { position: fixed; left: 0; right: 0; bottom: 0; z-index: 40; padding: 12px 12px calc(12px + env(safe-area-inset-bottom));
               background: #fff; border-top: 1px solid #EEF0F3; box-shadow: 0 -6px 16px rgba(17,24,39,.06); }
    .cta { width: 100%; height: 52px; border: 0; border-radius: 12px; background: var(--ck-green);
           color: #fff; font: inherit; font-size: 17px; font-weight: 700; white-space: nowrap; }
    @media (min-width: 768px) { .cta-bar { max-width: 430px; margin: 0 auto; } }
  </style>
</head>
<body>
  <header class="appbar">주문서</header>
  <main class="app">
    <section class="card"><!-- 상품 정보 --></section>
    <section class="card"><!-- 배송지 + 배송 요청사항 select --></section>
    <section class="card"><!-- 할인 · 포인트 · 적립 예정 --></section>
    <section class="card"><!-- 결제 수단 radio rows (selected: 그린페이 머니·포인트) --></section>
    <section class="card"><!-- 결제 금액 + 총 결제 금액 --></section>
  </main>
  <div class="cta-bar"><button class="cta" type="button">26,900원 결제하기</button></div>
</body>
</html>
```

### 8.2 Tailwind / Shadcn mapping

| Pattern | Tailwind | Note |
|---|---|---|
| Canvas + white cards | `bg-[#F5F6F8]`, `bg-white rounded-2xl p-4 mb-2` | Don't use `shadow-lg`; hairline or 1px shadow |
| Point color | Extend `colors.npay: { DEFAULT:'#03C75A', deep:'#007A3D', soft:'#EAF9F0', wash:'#F1FBF6' }` | Never `bg-green-500` (wrong hex, wrong feel) |
| CTA | `h-[52px] w-full rounded-xl bg-[#03C75A] text-white text-[17px] font-bold` | Text always includes the amount |
| Selected row | `border-[1.5px] border-[#03C75A] bg-[#F1FBF6]` | Slight layout shift from 1px→1.5px: use `ring-1 ring-inset` or `border` + `shadow-[inset_0_0_0_0.5px]` |
| Radio | Custom appearance-none circle; checked `border-[#03C75A]` + `after` dot | Don't rely on native accent-color (inconsistent on Android WebView) |
| Amounts | `tabular-nums text-right whitespace-nowrap` | Currency suffix `<span class="text-[0.8em] font-semibold text-[#4B5563]">원</span>` |
| Fixed bar | `fixed inset-x-0 bottom-0 z-40 pb-[calc(12px+env(safe-area-inset-bottom))] bg-white` | Content needs `pb-26` (104px) |
| Desktop grid | `lg:grid lg:grid-cols-[minmax(0,1fr)_380px] lg:gap-6 max-w-[1216px] mx-auto` | Summary: `lg:sticky lg:top-[88px]` |
| Timeline | Border-left rail on `<ol>` + absolutely positioned nodes | Active node `ring-4 ring-[#D5F5E3]` |
| Korean breaks | `break-keep` on `body` | Keep addresses and product names at word boundaries |

### 8.3 Render & capture (Playwright)

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
    page = ctx.new_page()
    page.goto("file:///abs/path/kr-checkout-ui-demo.html", wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.screenshot(path="examples/kr-checkout-ui.png", full_page=True)   # board: board width 1440 → 2880px wide
    b.close()
```

For a single mobile screen instead of a board: `viewport={"width": 390, "height": 844}`,
`device_scale_factor=2` → 780 × 1688.

---

## 9. Output contract

```text
checkout/
├── index.html (or app routes)   ← mobile order sheet + summary; tokens in :root
├── complete.html                ← 결제 완료 (optional)
├── tracking.html                ← 배송조회 timeline (optional)
├── checkout.png                 ← board or screen capture(s), 2×
└── notes.md                     ← sample data notice, payment options, copy strings, breakpoints
```

Report back with:

1. **Screens & flow** — 주문서/결제 → 결제 완료 → 배송조회; mobile 390 and desktop 1280 layouts.
2. **Palette & CTA** — Naver green usage, AA note (brand `#03C75A` vs `#007A3D`), accents count.
3. **Korean formatting** — price, discount `−`, point `P`, address, date/time, order & tracking
   numbers; CTA label with amount.
4. **Checks** — §10 checklist results measured in the browser (width 390 no horizontal scroll,
   font loaded, CTA fixed & not covering content, contrast pairs, timeline order).
5. **Files & paths** — HTML, PNG, optional platform code.

---

## 10. Validation checklist (run before delivering)

- [ ] **390px mobile has no horizontal scroll** (`document.documentElement.scrollWidth <= 390`);
      desktop layout activates at ≥ 1024px with a 380px sticky summary column.
- [ ] **Pretendard loaded**: `document.fonts.check('700 17px "Pretendard Variable"') === true`;
      fallback stack present.
- [ ] `word-break: keep-all` on `body`; no Korean word breaks mid-word; product names clamp to
      2 lines; addresses keep-all.
- [ ] Every won amount `tabular-nums` and right-aligned; `28,900원` format (no `₩`/`KRW`);
      discount `−3,000원` in `#C81E1E` with a label; points `2,000P` / `+289P`.
- [ ] Summary arithmetic is consistent across 주문서 → 결제 완료 → 배송조회 → desktop (same total).
- [ ] CTA is fixed at bottom on mobile (52px, radius 12, safe-area padding), reads
      `26,900원 결제하기`, and content has ≥ 104px bottom padding so nothing is hidden behind it.
- [ ] Selected payment row = green border + filled green radio + `#F1FBF6` bg; unselected rows
      stay `#E5E7EB` border on white; all rows ≥ 52px tall.
- [ ] 배송 요청사항 select present with Korean options; address/phone/order/tracking numbers
      Korean-formatted.
- [ ] Delivery timeline is newest-first with 3 distinct node states (active/done/upcoming), a
      check icon on done steps, and timestamps; upcoming text uses `#9CA3AF` only for future info.
- [ ] **Contrast AA**: body ≥ 4.5:1; no `#6B7280` on `#F5F6F8` / `#EAF9F0` (use `#4B5563`); no small
      `#03C75A` / `#00DE5A` text on white (use `#007A3D`); CTA white-on-`#03C75A` documented as the
      brand-signature exception with the `#007A3D` AA-strict alternative.
- [ ] **One point color** (green); no purple gradients, no second accent, no real brand logos.
- [ ] Touch targets ≥ 44px; focus-visible rings on inputs, radios, checkboxes, buttons; icon-only
      buttons have `aria-label`; selects have labels.
- [ ] Empty/error/disabled states specified (out-of-stock item, insufficient balance, disabled CTA,
      payment failure banner).
- [ ] Sample shop, payment brand, order number, tracking number labeled fictional where relevant.

---

## 11. Don'ts

- Don't ship a checkout with a green page background or full-green cards — white cards on
  `#F5F6F8`, green only as a point.
- Don't use `#03C75A` or `#00DE5A` for small text on white (2.25:1 / 1.81:1) — that's what
  `#007A3D` is for.
- Don't put `₩`, `KRW`, spaces before `원`, or proportional digits in money rows.
- Don't label the CTA just `결제` or `결제하기` without the amount; don't hide shipping/discount
  lines from the summary.
- Don't make the whole selected payment row green, and don't signal selection with color alone —
  border + filled radio + background tint together.
- Don't let the fixed bottom bar cover the summary card; don't use `position: fixed` for cards or
  headers that should scroll.
- Don't force desktop two-column layout onto a 390px phone; don't put the CTA inside a scrollable
  card on mobile.
- Don't use English placeholder copy (`Shipping address`, `Payment method`, `Pay now`) or en-US
  date/phone/currency formats in a Korean checkout.
- Don't copy Naver's logo, wordmark, N+ mark, or proprietary illustrations; use a generic green
  square mark and the project's own payment brand name.
- Don't use saturated political red/blue or stage red-vs-blue comparisons; red `#C81E1E` is only
  for discount `−` amounts, required marks, and errors.
- Don't show fake real tracking numbers as if live, and don't label sample data as real.
