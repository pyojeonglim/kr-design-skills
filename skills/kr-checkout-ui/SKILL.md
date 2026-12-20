---
name: kr-checkout-ui
description: "Design and build Korean checkout, order-form (주문서), payment, and delivery-tracking (배송조회) screens matched to the 2025–26 Naver Pay / Naver Shopping app look — white 12px cards on a #F5F6F8 canvas, section titles sitting on the canvas above each card, Naver brand green #03C75A for marks and #00DE5A bright-green CTAs with BLACK labels, soft green #DEF9E6 secondary buttons, stacked radio payment rows with a teal G pay 머니 box, right-aligned tabular won amounts, a fixed two-button bottom CTA, and a Naver 주문 상세 / tracking timeline. Covers the Korean order flow: product summary, shipping address and delivery-request select (배송 요청사항), point use (포인트 사용·전액사용), simplified payment methods (머니·계좌 간편결제·카드 간편결제·일반결제), order-complete screen, and real-time delivery timeline. Mobile 390px single-column order sheet and desktop 1280px two-column layout (form + sticky summary). Use when asked to make a Korean 주문서, 결제 화면, 주문 완료, 배송조회, checkout page, or Naver Pay-style payment UI."
license: MIT
---

# Korean Checkout, Payment & Delivery Tracking (`kr-checkout-ui`) — v1.7 Naver-screen-matched

A design-engineering skill for the **Korean order → pay → track flow** rebuilt in 2026 against real
Naver Pay / Naver Shopping screenshots (2025–26 mobile order sheet, order detail, myshopping;
official Naver Pay developer bridge UI; App Store / Play Store official shots).

Reference render: [`examples/kr-checkout-ui-demo.html`](../../examples/kr-checkout-ui-demo.html)
→ [`examples/kr-checkout-ui.png`](../../examples/kr-checkout-ui.png) — three 390 × 1190 mobile
screens (주문서·결제 / 주문 완료 / 주문 상세·배송 조회) plus a 1280px desktop two-column checkout,
captured at 2×. Comparison sheet against the real Naver captures:
`scratch/naver_compare.png` (working copy). The shop `초록장터 · 제주담장`, payment brand `G pay`,
and all figures are fictional sample data; this is an independent design interpretation of public
Korean checkout patterns, not affiliated with or endorsed by Naver or any brand.

---

## 1. When to use

- Korean **주문서 / 결제** pages in the Naver Pay idiom: section titles on the grey canvas →
  white card → point use → payment method rows → fixed bottom CTA.
- Korean **모바일 커머스 checkout** (390–430px, single column) and its **desktop two-column**
  counterpart (form left, sticky amount summary right).
- **주문 상세 / 배송조회** screens: order-number card, seller + status block, soft-green action
  banner, grey button grid, status hero and vertical tracking timeline.
- **주문 완료 / 결제 완료** screens (check hero, order summary, reward strip, next-step buttons).
- Localizing a Stripe Checkout / Shopify / Tailwind storefront template into a Korean 주문서 with
  원 amounts, Korean addresses and Korean payment methods.

**Do not** use this skill for a settlement/admin dashboard (`kr-saas-dashboard`), a consumer fintech
spending screen (`toss-clean-ui`), card-news (`editorial-card-news`), or a pop-up landing
(`seongsu-pop-landing`). Do not reproduce Naver's logo, wordmark, `N pay` / `N+` marks or
proprietary illustrations — use a neutral green square or a black round monogram and the project's
own payment brand (the demo uses `G pay`, `G+`, `G pay+`).

---

## 2. The flow & screen anatomy

```text
  장바구니  ──▶  주문서 / 결제  ──▶  주문 완료  ──▶  주문 상세 · 배송 조회
   (cart)        (checkout)         (complete)        (tracking)
```

| Screen | Job | Key blocks (top → bottom, 2025–26 Naver order) |
|---|---|---|
| **주문서 / 결제** | Review one order and pay it in the fewest taps | App bar `주문서` → **주문상품** (seller · product · 상품 할인 radio · 주문금액 strip) → **배송지** (+ 배송 요청사항 select) → **G pay 포인트** (사용 input · 전액사용 · 항상 전액사용) → **결제수단** (selected G pay 머니 + teal 통장 box, then 계좌 간편결제 · 카드 간편결제 · 일반결제 · 페이밀리결제 NEW, 결제/할인혜택 안내) → fixed bottom **2 stacked #00DE5A buttons** (`25,900원 결제하기` / `결제하기`) |
| **주문 완료** | Reassure: paid, for what, where it goes next | App bar `주문 완료` → white hero (green check · `주문이 완료되었어요` · 주문번호) → **주문상품** (product + 상품금액/상품 할인/배송비/결제 금액) → **배송지** → **결제 정보** (주문번호+복사 · 결제일시 · 결제수단 · 주문자 + `#DEF9E6` reward strip) → `배송 조회하기` (#00DE5A) + `쇼핑 계속하기` (outline) → note |
| **주문 상세 · 배송 조회** | Answer "where is my parcel, when does it arrive" | App bar (`G pay` logo · `주문 상세정보` · ✕) → order-number card (date · 주문번호 · `영수증`) → **주문상품** (seller · `문의하기` · status `배송 중` · product · `구매확정(최대 259원 적립)` soft banner · 2×2 grey grid) → **배송 조회** (status hero · progress · 택배사/운송장/받는 분/받는 주소 · newest-first timeline) → bottom bar `배송 문의` + `수령 확인` (#00DE5A) |

Desktop checkout uses the same block order in a single left column, with the **최종 결제 금액**
block lifted into a sticky right-hand card that ends in the `25,900원 결제하기` button.

---

## 3. Hard rules (never break)

1. **Two greens with two jobs (measured from real screens).**
   - **Brand / mark green `#03C75A`** — logo square, checkbox fill, progress fill, active step
     circle, radio centre dot, `G+` badge.
   - **CTA bright green `#00DE5A`** (sampled `#01DE5A` on a 2025 Naver Pay order page and
     `#00DE5A` on the official Plus Store `N 구매하기` button) — **label is BLACK `#111111`**
     (9.17:1–11.6:1). Real Naver never puts white text on bright green; never do it here.
   - **Soft green `#DEF9E6`** — secondary buttons (`전액사용`, `구매확정(최대 …원 적립)`), text
     `#007A34`. **Wash `#EEF9F3`** (official guide 100) for quiet selected/reward surfaces,
     **tint `#E3F6ED`** (guide 200) for small tags.
   - **Deep greens for small text:** `#007A34` (5.48:1 on white, 4.90:1 on `#DEF9E6`).
   - **Teal `#00A4A4` / `#007D7D`** is reserved for the G pay 머니 inner box only.
2. **White 12px cards on the `#F5F6F8` canvas, with section titles OUTSIDE the card.**
   On mobile each section is: a 17px/700 title row on the grey canvas (with right-side `변경` link,
   `보유 1,240원` meta, or a green amount + chevron) → a white card radius **12px**, side margins
   **12px**, inner padding **14px**. Gaps come from the next section title (`margin 12px 2px 6px`),
   not from card shadows. No 16px floating cards with titles inside on mobile.
   Exception: the 주문상품 status heading (`배송 중`) and seller row stay inside the card.
3. **Korean typography everywhere.** Pretendard, `word-break: keep-all`, `overflow-wrap: anywhere`,
   `font-variant-numeric: tabular-nums`, tracking `-0.01em` body / `-0.02em` titles /
   `-0.03em` big amounts. Headlines are 700–800, body 500–600; Naver is tight and compact, not airy.
4. **All won amounts are tabular and right-aligned.** Breakdown rows are `label left · amount
   right`; the final amount is the largest number on screen; discounts carry `−` (`−3,000원`) in
   sale red `#D40022` (measured), points/earnings carry `+`/`P` (`259원`, `+259P`). Inline format is
   `25,900원` — never `₩25,900` or `KRW`. A struck original price sits next to the sale price in
   `#929294` 12px (`25,900원  ~~28,900원~~  G pay+`).
5. **Green is never small text on white.** `#03C75A` (2.25:1) and `#00DE5A` (1.81:1) are fills,
   marks and graphics only. Small green text uses `--ck-green-deep #007A34` (5.48:1) or
   `--ck-teal-deep #007D7D` (4.97:1). The CTA is solved by using a **black** label on `#00DE5A`
   (9.17:1), not white.
6. **Mobile 390–430px is the primary layout.** Single column, 44px minimum touch targets.
   The fixed bottom bar is white with **two stacked 46px `#00DE5A` buttons** (radius 8px, gap 5px,
   padding `7px 12px 10px`), label black 16.5px/700 — the amount first, then `결제하기`.
   The scroll content must end **≥ 12px above the bar** (no overlap). Desktop (≥ 1024px) is a
   two-column layout: form column + 380px sticky summary card.
7. **Every destructive or money action is explicit.** The primary CTA states the exact amount —
   `25,900원 결제하기` — and the stacked second button is `결제하기`. Agreement checkboxes sit in
   the desktop summary card above the CTA; on mobile the consent link (`개인정보 제공 동의`) sits
   inside the last card before the bar.
8. **Status is never color-only.** Selected payment = green ring radio **+** filled dot **+**
   teal-box / wash tint; timeline completed steps carry a check icon and timestamp; discount
   amounts carry `−` and the label `상품 할인`.
9. **Honest, fictional-safe demo.** Sample shop (`초록장터`, seller `제주담장`), payment brand
   (`G pay`, badges `G+`, `G pay+`), tracking number and products are fictional and labeled
   `샘플 데이터` where ambiguity is possible. No real brand logos or Naver marks.

---

## 4. Layout & responsive rules

### 4.1 Mobile (390–430px, design at 390px, reference board 390 × 1190)

| Zone | Size | Rule |
|---|---|---|
| Status bar / App bar | 44px + **50px**, white, **no bottom hairline** | Back chevron 44px tap left; title `주문서` / `주문 완료` / `주문 상세정보` 17px/24 **700** centered; right text `주문내역` 12.5px/600 `#767678` (or brand `G pay` monogram left + ✕ right on order detail) |
| Canvas | `#F5F6F8` | Scroll area; padding `4px 12px 12px` |
| Section head | margin `10px 2px 6px` (first `4px 2px 6px`), min-h 24px | Title 17px/24 **700** `#1E1E23` on canvas; right meta: `변경` link 12.5/700 `#007A34`, `보유 1,240원` 12.5/500 `#404048`, or green amount 15/700 `#007A34` + 18px chevron |
| Card | white, radius **12px**, padding **11–14px**, `overflow:hidden` | No shadow. Inner hairline `#EFEFF0`. Footer strips (e.g. `주문금액`) use `#F5F6F8` full-bleed inside the card |
| Row | h 30–44px | Label 13–13.5px/500–600 `#404048`–`#1E1E23`, value 13–15px/600–700 `#1E1E23` right, tabular |
| Fixed bottom bar (checkout) | **114px**: 2 × 46px buttons, gap 5, padding `7px 12px 10px` | White; buttons `#00DE5A`, radius 8px, **black `#111` 16.5px/700**; second button `결제하기` |
| Fixed bottom bar (tracking) | **68px**: 48px buttons, gap 8, padding `8px 12px 12px` | Secondary outline `#DCDEE0` (`배송 문의`) + primary `#00DE5A` (`수령 확인`, flex 1.35) |
| Touch target | ≥ 44px | Radio rows are 44–46px tall; inputs/buttons 40px+; icon buttons get 44px hit areas |
| Content bottom | last card ends **≥ 12px above** the fixed bar | In the reference: 12px (checkout), 17px (tracking) |

### 4.2 Desktop (≥ 1024px, reference 1280px)

```text
┌─────────────────────────────────────────────────────────────────────────┐  header 62px
│  ● 초록장터     [ 검색어를 입력해 주세요   🔍 ]        장바구니 ② 주문내역 내정보 │
├─────────────────────────────────────────────────────────────────────────┤
│  주문/결제 › 주문서                        ① 장바구니 ─ ② 주문서 ─ ③ 주문 완료 │
│                                                                         │
│  ┌ main form (~800px) ────────────────────────────┐  ┌ aside 380px ────┐ │
│  │ [ 주문 상품 ]   (title + hairline, 12px card)   │  │ 최종 결제 금액   │ │
│  │ [ 배송지 정보 ]                                 │  │ 상품금액  28,900 │ │
│  │ [ 할인 · 포인트 ]                               │  │ 상품 할인 −3,000 │ │
│  │ [ 결제 수단 ]   (2×2 radio cards)               │  │ 배송비     0원   │ │
│  │                                                 │  │ 총 결제 25,900원 │ │
│  │                                                 │  │ G+ 259원 적립    │ │
│  │                                                 │  │ ☑ 약관 동의…     │ │
│  │                                                 │  │ [25,900원 결제]  │ │
│  └─────────────────────────────────────────────────┘  └──────────────────┘ │
└─────────────────────────────────────────────────────────────────────────┘
```

| Zone | Size | Rule |
|---|---|---|
| Header | h **62px**, white, 1px bottom `#EFEFF0` | Brand mark green rounded-7 square 30px + wordmark 19px/800; search 360×42 **2px `#03C75A` border**, radius 8, placeholder `검색어를 입력해 주세요` + green magnifier; right text links 13.5px/600 |
| Page head | margin-bottom 14px | Breadcrumb 12.5px `#767678`; title `주문서` 24px/32 **800**; steps right: 22px circles, active `#03C75A` fill + white number, done `#DEF9E6` + `#007A34` check, upcoming `#EFEFF0` |
| Content | max-width **1216px**, padding 18px 0 | Canvas `#F5F6F8` |
| Grid | `minmax(0,1fr) 380px`, gap **20px** | Left column: cards radius **12**, padding `16px 20px 18px`, gap 12; card title 17/24 700 with bottom hairline (`padding-bottom 11px; margin-bottom 12px`) |
| Summary card | 380px, padding `18px 20px` | Title `최종 결제 금액` 17/700 + hairline → breakdown rows → hairline → total (26px/800) → `#EEF9F3` reward strip → agreement block → **54px `#00DE5A` CTA, black 18/700, radius 8** → caption 12/500 |
| Breakpoint < 1024px | single column | Summary card moves above the bottom CTA area |
| < 768px | mobile layout (§4.1) | No horizontal scroll; 12px side margins |

---

## 5. Color system & tokens (`--ck-*`)

### 5.1 Core tokens (sampled / taken from official Naver Pay design guide)

| Token | Hex | Role |
|---|---|---|
| `--ck-green` | `#03C75A` | **Brand point.** Logo square, checkbox fill, progress fill, active step, radio dot, `G+` badge |
| `--ck-green-bright` | `#00DE5A` | **CTA fill** (measured `#01DE5A` / `#00DE5A`) — primary & stacked buttons; label is `#111111` |
| `--ck-green-press` | `#00C853` | Pressed CTA |
| `--ck-green-strong` | `#09AA5C` | Naver Pay guide 500 — selected borders, 3:1 icons (white-on-green 3.04:1) |
| `--ck-green-deep` | `#007A34` | All small green **text** on white / soft green (5.48:1 / 4.90:1) — links, `변경`, `전액사용`, `구매확정`, amounts |
| `--ck-green-soft` | `#DEF9E6` | Soft-green secondary button bg (`전액사용`, `구매확정(최대 …원 적립)`) — sampled |
| `--ck-green-wash` | `#EEF9F3` | Naver Pay guide 100 — selected row tint, reward strip |
| `--ck-green-tint` | `#E3F6ED` | Naver Pay guide 200 — `기본배송지` tag, timeline halo, badge bg |
| `--ck-teal` | `#00A4A4` | G pay 머니 box border & pill (`최대 3% 적립`) — sampled |
| `--ck-teal-deep` | `#007D7D` | Teal **text** on white / mint (4.97:1 / 4.50:1) |
| `--ck-ink-900` | `#1E1E23` | Guide 900 — headlines, product names, amounts, CTA label |
| `--ck-ink-700` | `#404048` | Guide 800 — body, form values, address |
| `--ck-ink-600` | `#767678` | Guide 700 — labels, captions **on white only** (4.53:1) |
| `--ck-ink-500` | `#929294` | Guide 600 — strike-through price, helper, non-essential (3.11:1) |
| `--ck-ink-400` | `#AAAAAC` | Guide 500 — placeholder, disabled glyphs, upcoming timeline (2.32:1) |
| `--ck-line` | `#EFEFF0` | Guide 200 — hairlines inside cards |
| `--ck-line-mid` | `#DCDEE0` | Guide 250 — input & outline-button borders, shipping rail |
| `--ck-line-strong` | `#C8CACC` | Guide 300 — radio / checkbox outlines |
| `--ck-surface` | `#FFFFFF` | Cards, app bar, bottom bars |
| `--ck-surface-2` | `#F5F6F8` | Inner tiles (`주문금액` strip, thumbnails, grey grid buttons) |
| `--ck-canvas` | `#F5F6F8` | Page background (measured) |
| `--ck-sale` | `#D40022` | Discount `−` amounts, price emphasis (sampled, 5.49:1) |
| `--ck-sale-soft` | `#FFF1F2` | Error banner bg |
| `--ck-disabled-bg` | `#EFEFF0` | Disabled buttons (`#AAAAAC` text) |

```css
:root {
  --ck-green: #03C75A; --ck-green-bright: #00DE5A; --ck-green-press: #00C853;
  --ck-green-strong: #09AA5C; --ck-green-deep: #007A34;
  --ck-green-soft: #DEF9E6; --ck-green-wash: #EEF9F3; --ck-green-tint: #E3F6ED;
  --ck-teal: #00A4A4; --ck-teal-deep: #007D7D;
  --ck-ink-900: #1E1E23; --ck-ink-700: #404048; --ck-ink-600: #767678;
  --ck-ink-500: #929294; --ck-ink-400: #AAAAAC;
  --ck-line: #EFEFF0; --ck-line-mid: #DCDEE0; --ck-line-strong: #C8CACC;
  --ck-surface: #FFFFFF; --ck-surface-2: #F5F6F8; --ck-canvas: #F5F6F8;
  --ck-sale: #D40022; --ck-sale-soft: #FFF1F2;
  --ck-disabled-bg: #EFEFF0;

  --ck-r-card: 12px; --ck-r-btn: 8px; --ck-r-input: 6px; --ck-r-chip: 4px; --ck-r-pill: 9999px;
  --ck-font: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont,
    "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
}
```

### 5.2 Where green is allowed (and how contrast works)

| Element | Fill | Text/icon |
|---|---|---|
| Brand square / `G+` badge | `#03C75A` | white |
| Primary CTA (`25,900원 결제하기`, `결제하기`, `배송 조회하기`, `수령 확인`) | `#00DE5A` | **`#111111` BLACK 16.5–18px/700** |
| Soft secondary button (`전액사용`, `구매확정(최대 259원 적립)`) | `#DEF9E6` | `#007A34` 700 |
| Selected payment radio | ring `#09AA5C`, dot `#03C75A` | label `#1E1E23` |
| G pay 머니 box | bg `#F4FBFB`, border `#8DD8D8` | title `#007D7D` 700; pill `최대 3% 적립` `#00A4A4` white 10.5px |
| `NEW` tag / `기본배송지` tag | `#DEF9E6` / `#E3F6ED` | `#007A34` 700 |
| Checkbox checked (desktop agree) | `#03C75A` | white tick |
| Progress bar / active timeline node | `#00DE5A` / `#03C75A` | white check; halo `#E3F6ED` |
| Link / `변경` / `복사` | transparent / `#DEF9E6` pill | `#007A34` 700 |
| Reward strip | `#DEF9E6` (mobile) / `#EEF9F3` (desktop) | `#007A34` 700 (`259원이 적립 예정이에요`) |

**AA note:** white on `#03C75A` is 2.25:1 and white on `#00DE5A` is 1.81:1 — never use white text
on green. The 2025–26 Naver CTA solves this with a **black label** (`#111` on `#00DE5A` = 11.6:1,
`#1E1E23` = 9.17:1). Keep that. `#03C75A` stays for graphics and fills; small green text always
uses `#007A34` (or `#007D7D` for teal).

### 5.3 Measured contrast (WCAG AA)

| Foreground / background | Ratio | Use |
|---|---|---|
| `#1E1E23` on `#FFFFFF` / `#F5F6F8` | 16.60 / 15.35:1 | Titles, product names, final amount ✓ |
| `#404048` on `#FFFFFF` / `#F5F6F8` | 10.27 / 9.50:1 | Body, address, form values ✓ |
| `#767678` on `#FFFFFF` | 4.53:1 | Labels, captions on white ✓ |
| `#767678` on `#F5F6F8` / `#EEF9F3` | 4.19 / 4.20:1 | ✗ — use `#404048` on canvas / tint |
| `#929294` on `#FFFFFF` | 3.11:1 | Strike price, helper, non-essential only |
| `#AAAAAC` on `#FFFFFF` | 2.32:1 | Placeholder / disabled / upcoming only |
| `#007A34` on `#FFFFFF` / `#DEF9E6` / `#EEF9F3` / `#E3F6ED` | 5.48 / 4.90 / 5.08 / 4.87:1 | All small green text ✓ |
| `#007D7D` on `#FFFFFF` / `#E6F7F7` | 4.97 / 4.50:1 | G pay 머니 box text ✓ |
| `#111111` on `#00DE5A` | 11.60:1 | CTA label ✓ (brand signature) |
| `#1E1E23` on `#00DE5A` | 9.17:1 | CTA label (alt) ✓ |
| `#FFFFFF` on `#00DE5A` / `#03C75A` | 1.81 / 2.25:1 | ✗ never |
| `#03C75A` / `#00DE5A` on `#FFFFFF` | 2.25 / 1.81:1 | Fills, borders, marks, graphics only |
| `#FFFFFF` on `#09AA5C` | 3.04:1 | Large/bold ≥ 18.66px or icons only |
| `#D40022` on `#FFFFFF` | 5.49:1 | Discount `−` amounts, price emphasis ✓ |
| `#1E1E23` on `#E3F6ED` / `#DEF9E6` | 14.76 / 14.86:1 | Text on tags / soft buttons ✓ |

Rule: body text ≥ 4.5:1; large text (≥ 24px, or ≥ 18.66px bold) ≥ 3:1; UI component boundaries
(radio, input border, timeline rail) ≥ 3:1 where practical (pair `#C8CACC` outlines with a filled
dot and a label — never colour alone).

---

## 6. Korean typography, numbers & copy

### 6.1 Type scale

| Role | Mobile (px) | Desktop (px) | Weight | Notes |
|---|---|---|---|---|
| App bar title | 17 / 24 | — | 700 | centered, `-0.02em` |
| Page title | — | 24 / 32 | 800 | `-0.03em` |
| Section title on canvas | 17 / 24 | — | 700 | `-0.02em`, `#1E1E23` |
| Card title (desktop) | — | 17 / 24 | 700 | with bottom hairline |
| Complete hero | 22 / 30 | — | 800 | `주문이 완료되었어요` |
| Tracking hero (`배송 중`) | 21 / 28 | — | 800 | + soft-green chip `오늘 도착 예정` 11.5/700 |
| Seller / status line | 15 / 20–21 | 15 / 22 | 700 | `제주담장`, `배송 중` |
| Product name | 15 / 20 | 15 / 22 | 600 | single line ellipsis on mobile |
| Option / meta | 12.5 / 17 | 13 / 19 | 500 | `#767678` on white |
| Row label | 13–13.5 / 19 | 14 / 20 | 500–600 | `#404048`–`#1E1E23` |
| Row value | 13–15 / 19 | 14 / 20 | 600–700 | `#1E1E23`, right, tabular |
| Price (sale) + strike | 15 / 20 · 12 / 16 | 15 / 22 | 700 · 500 | strike `#929294` |
| Final amount | 20 / 26 | 26 / 32 | 800 | `-0.03em`, tabular + `원` 14–15px 700 |
| CTA label | 16.5 / 24 | 18 / 24 | 700 | **`#111111` on `#00DE5A`** |
| Soft button label | 13.5 / 19 | 13.5 / 19 | 700 | `#007A34` on `#DEF9E6` |
| Badge / tag | 10–11 / 16–19 | 11.5 / 16 | 700–800 | radius 4 (tags) or 9999 (pills) |
| Caption / helper | 12–12.5 / 17 | 12.5 / 18 | 500 | `#767678` on white |
| Timeline title | 14 / 20 | 14.5 / 21 | 700 | active `#1E1E23`, done `#404048`, upcoming `#AAAAAC` |
| Timeline time | 11.5 / 17 | 12.5 / 18 | 600 | `#767678` tabular |

### 6.2 Formatting & copy

| Data | Korean format | Avoid |
|---|---|---|
| Price | `25,900원`, `28,900원` (no space) | `₩25,900`, `25,900 원`, `KRW` |
| Discount | `−3,000원` (U+2212) with label `상품 할인` / option `즉시할인 −3,000원` | `-3,000원` without a label |
| Points | `259원`, `보유 1,240원`, `259원이 적립 예정이에요`, `구매확정(최대 259원 적립)` | `289 points` |
| Quantity | `주문수량 : 1개` / `수량 : 1개` | `x1` in Korean copy |
| Free shipping | `무료배송` with truck icon, right value `0원` | `FREE` |
| Address | `경기도 성남시 분당구 판교역로 166, 101동 1203호 (백현동)` — road name + building + `(동)` | English romanization |
| Phone | `010-4821-7350` | `+82 10-…` |
| Order number | `20261220-84921736` (date + 8 digits) / order-detail `2026122084921736`, tabular | `#84921736` |
| Tracking number | `6412-8390-1175` with `복사` soft-green pill | unhyphenated blob |
| Date / time | `12월 20일 (일) 오후 6시 전`, `12월 20일 오전 9:12`; detail header `2026. 12. 20. 14:31:02` | `2026-12-20 18:00`, `PM` |
| Delivery requests | `문 앞에 놓아주세요` / `경비실에 맡겨주세요` / `배송 전 연락주세요` / `직접 입력` | `Leave at door` |
| Payment methods | `G pay 머니`, `계좌 간편결제`, `카드 간편결제`, `일반결제`, `페이밀리결제` (project brand; real-world `N pay 머니` etc. only when the project has rights) | `Credit Card`, `Bank Transfer` |
| CTA | `25,900원 결제하기` then `결제하기` (stacked); complete `배송 조회하기`; tracking `수령 확인` | `Pay now`, `Checkout`, amount-less `결제` alone |
| After payment | `주문이 완료되었어요`, `쇼핑 계속하기` | `Payment Successful!` |
| Delivery status | `결제 완료` → `상품 인수` → `배송 출발` → `배송 완료` (단계 4 / 5); order list status `배송 중` | `Pending`, `In transit` |
| Tone | 해요체, calm and factual; no exclamation marks in money moments | `최대 90% 할인!`, `지금 바로!` |

---

## 7. Component specs (measured from real screens)

### 7.1 주문상품 card (product summary)

- Section head `주문상품` 17/700 on canvas + chevron-up right; white card radius 12, no shadow.
- Inside (`padding 11px 14px`): seller row `제주담장` 15/700 left + right `무료배송` (12.5/500
  `#767678` + 15px truck icon `#929294`).
- Product row (`margin-top 8px`, gap 10px): 60×60 thumb radius 8 on `#F5F6F8`; text column:
  - tiny `G+ 멤버십` badge (16px, `#03C75A`, white 10/800, radius 4) + `[스마트스토어] 제주담장`
    11.5/500 `#767678`;
  - name 15/600 `#1E1E23`; `주문수량 : 1개` 12.5/500 `#767678`;
  - price line: `25,900원` 15/700 + struck `28,900원` 12/500 `#929294` + `G pay+` 16px pill
    (green→blue gradient `#03C75A → #1E78FF`, white 9.5/800).
- Hairline `#EFEFF0` → **`상품 할인` row**: label 13.5/600 left; right a stacked radio choice:
  `● 즉시할인 −3,000원` (on) over `○ 적용안함` (off) — 14px radio, 13/600 vs 13/500 `#767678`.
- Bottom strip full-bleed inside card: bg `#F5F6F8`, `padding 10px 14px`, `주문금액` 14/700 left,
  `25,900원` 15/700 right. This is the card's total after discount.

### 7.2 배송지 card (shipping address + 배송 요청사항)

- Section head `배송지` + right `변경` (12.5/700 `#007A34`).
- Name row: `김도현` 15/700 + `기본배송지` tag (19px, `#E3F6ED` bg, `#007A34`, radius 4) +
  `010-4821-7350` 12.5/500 `#767678`.
- Address: 13.5/19 `#404048`, `keep-all` — `경기도 성남시 분당구 판교역로 166, 101동 1203호 (백현동)`.
- Label `배송 요청사항` 12/600 `#767678`; select h 40, 1px `#DCDEE0`, radius **6**, padding
  0 12, 13.5/600 `#1E1E23`, chevron 16px `#767678`. Options: `문 앞에 놓아주세요`,
  `경비실에 맡겨주세요`, `배송 전 연락주세요`, `직접 입력` (then a 40px text input appears).
- Desktop form variant: labels 12.5/600 `#404048` above fields; inputs 42px radius 6; readonly
  fields bg `#F5F6F8` with `border-color: transparent`.

### 7.3 포인트 card (`G pay 포인트`)

- Section head: black round monogram + `G pay` 800 + `포인트` 700 only (no right meta — the balance
  lives inside the card, as on the real 2025 Naver order page).
- Card `padding 10px 14px`:
  - balance row: `보유` + `?` 16px circle (`#929294`) left + `1,240원` 15/700 right, bottom hairline
    `#EFEFF0`.
  - row: `사용` label 13.5/600 (34px) + input flex h 38 (1px `#DCDEE0`, radius 6, right-aligned
    `0원` 14/700 with `원` 12.5/600 `#404048`) + **`전액사용` soft button** (h 38, `#DEF9E6`,
    `#007A34` 13.5/700, radius 6, padding 0 12).
  - meta row: `○ 항상 전액사용` 12.5/500 `#767678` left; `내 숨은 포인트 0원 ›` 12/500 right.
- Points can never exceed the payable amount; clamp and show the cap in the balance row.

### 7.4 결제수단 card (payment method)

- Section head `결제수단` 17/700 left; right green total `25,900원` 15/700 `#007A34` + chevron-up.
- Card (padding 0), top block `padding 10px 14px`:
  - **Selected option row**: radio 22px (ring `#09AA5C`, dot `#03C75A` 12px) + `G pay 머니` 15/700
    (+ 18px black monogram) + pill `최대 3% 적립` (`#00A4A4`, white 10.5/700) + `?` info 16px right.
  - **G pay 머니 box** (`margin-top 8px`): bg `#F4FBFB`, border 1px `#8DD8D8`, radius 8, padding
    `8px 11px`; title `그린페이 머니 통장 1907` 13/700 `#007D7D`; rows `보유 45,200원` /
    `결제 후 잔액 19,300원` 12.5/500 with values 600 `#1E1E23`.
- Hairline → four radio rows h **44px**, padding 0 14, 15/500 `#1E1E23`, radio 22px outline
  `#C8CACC` (unselected), hairline `#EFEFF0` between:
  `계좌 간편결제` → `카드 간편결제` → `일반결제` → `페이밀리결제` + `NEW` tag (18px, `#DEF9E6`,
  `#007A34` 10/800, radius 4).
- Footer row h 38: `결제/할인혜택 안내` 12.5/500 `#767678` + chevron right.
- Selection is ring + dot + tint; never colour alone. Do not paint the whole row green.
- If a simplified balance is short, keep the option but show inline helper `잔액 부족 · 다른 결제
  수단을 선택해 주세요` 12px `#D40022` inside the box.
- Real-Naver extras you may include when the flow needs them (2025 guide): `후불결제 [1% 적립]`
  card above, `현금영수증` section with `신청 / 미신청` radios and a `사업자지출증빙용` card with
  `변경` outline button, `포인트 혜택` card with `구매적립 / 리뷰적립` rows.

### 7.5 Payment summary (desktop card) & agreement

- Title `최종 결제 금액` 17/700 with bottom hairline.
- Breakdown rows (h 20, gap 7): `상품금액 28,900원` · `상품 할인 −3,000원` (`#D40022`) ·
  `배송비 0원` · `포인트 사용 0원` → hairline → total row: `총 결제 금액` 15/700 + **26px/800**
  tabular + `원` 15/700.
- Reward strip: `#EEF9F3`, radius 6, padding 9 12, `G+` badge + `259원 적립 예정` 13/600 `#007A34`.
- Agreement block: `전체 동의` 14/700 with 22px checkbox (`#03C75A` fill, white tick); child rows
  `전자상거래 이용약관 동의 (필수)`, `개인정보 수집·이용 동의 (필수)`, `결제 진행 동의 (필수)`
  12.5/500 `#404048`; checkbox 20px radius 5.
- On mobile the consent lives in-card (`개인정보 제공 동의 : 제주담장 상세보기`, `구매안전 서비스
  안내 ?`) rather than inside the fixed bar.
- Do not hide fees: shipping and discount lines are always broken out before the total.

### 7.6 Fixed bottom CTA (mobile)

```css
.cta-bar {
  position: fixed; left: 0; right: 0; bottom: 0; z-index: 40;
  padding: 7px 12px calc(10px + env(safe-area-inset-bottom));
  display: flex; flex-direction: column; gap: 5px;
  background: #FFFFFF;
}
.cta {
  width: 100%; height: 46px; border: 0; border-radius: 8px;
  background: #00DE5A; color: #111111;
  font-size: 16.5px; line-height: 24px; font-weight: 700; letter-spacing: -0.01em;
  white-space: nowrap; font-variant-numeric: tabular-nums;
}
.cta:active { background: #00C853; }
```

- **Two stacked buttons** mirror the 2025–26 Naver Pay order sheet: first `25,900원 결제하기`
  (amount + `결제하기`), second `결제하기` (generic / change method). Never white text; never a
  single unlabelled `결제`.
- Optional left slot (total recap) only when the label cannot hold the amount.
- Disabled: `#EFEFF0` bg, `#AAAAAC` text. Loading: spinner inside the button (`결제 중…`).
- Desktop: same button style at 54px height, radius 8, inside the sticky summary card (no fixed bar).
- Tracking bottom bar: white, 68px, `padding 8px 12px 12px`, gap 8; secondary outline 48px
  (`#DCDEE0`, `#1E1E23` 15/600) + primary `#00DE5A` 48px flex 1.35 (`수령 확인`, black 16.5/700).

### 7.7 주문 상세 · 배송조회

- **Order-number card**: `padding 11px 14px`, 12.5/500 date `2026. 12. 20. 14:31:02` over
  `주문번호 2026122084921736` 14/700; right `영수증` outline button (h 30–32, 1px `#DCDEE0`,
  radius 6, 12.5/600).
- **주문상품 card**: seller row `제주담장` 15/700 + `문의하기` outline button; hairline; status
  line `배송 중` 15/700; hairline; product row (60px thumb, name 15/600, `수량 : 1개`, price +
  strike + `G pay+`).
- **Soft-green banner** (`구매확정(최대 259원 적립)`): h 40, `#DEF9E6`, `#007A34` 13.5/700,
  radius 6. Below it a 2-column grid of grey buttons (`#F5F6F8`, h 36, radius 6, 13/600 `#1E1E23`):
  `배송조회` `반품요청` / `교환요청` `구매확정연장` (+ `장바구니 담기` `바로 구매하기` when room).
- **배송 조회 card**: hero `배송 중` 21/800 + right chip `오늘 도착 예정` (22px, `#DEF9E6`,
  `#007A34` 11.5/700, radius 4); sub `12월 20일 (일) 오후 6시 전 도착 예정` 13/500; 6px progress
  track `#EFEFF0` with `#00DE5A` fill (`80%`); meta row `주문일 12월 19일` · `배송 단계 4 / 5`
  12/500 `#767678`; hairline; rows `택배사 CJ대한통운`, `운송장번호 6412-8390-1175` + `복사`
  (`#DEF9E6` pill, `#007A34` 11.5/700), `받는 분 김도현 · 010-4821-7350`; hairline + `받는 주소`.
- **Timeline (`ol.tl`)**: vertical rail 2px at x=7px; rows `padding 0 0 14px 26px`; newest first.
  Node 16px: **active** `#03C75A` with `#E3F6ED` 4px halo + white inner dot; **done** `#03C75A`
  with white 9px check; **upcoming** white with 2px `#C8CACC` border. Title 14/700; done 600
  `#404048`; upcoming `#AAAAAC`. Time 11.5/600 `#767678` right. Desc 12.5/500 `#404048` (upcoming
  `#AAAAAC`). Steps: `결제 완료` → `상품 인수` → `허브 터미널 입고` → `배송 출발` → `배송 완료`
  (upcoming). Show real timestamps.

### 7.8 주문 완료

- App bar `주문 완료` with ✕ left, `홈` right.
- **White hero block** (full-bleed white above the canvas): 56px `#03C75A` circle with white check
  28px; `주문이 완료되었어요` 22/800; `주문번호 20261220-84921736` 13/500 `#767678`.
- **주문상품 card**: seller row, 52px product, hairline, rows `상품금액 28,900원`,
  `상품 할인 −3,000원` (`#D40022`), `배송비 0원`, then total row `결제 금액 25,900원` 20/800.
- **배송지 card** + **결제 정보 card**: `주문번호` + `복사` pill, `결제일시 2026. 12. 20. 오후 2:31`,
  `결제수단 G pay 머니`, `주문자 김도현 · 010-4821-7350`; then reward strip `#DEF9E6` with `G+`
  badge `259원이 적립 예정이에요` + chevron.
- Buttons: `배송 조회하기` (`#00DE5A`, 52px, radius 8, black 16.5/700) → `쇼핑 계속하기`
  (outline, 48px, `#DCDEE0`, `#1E1E23` 15/600). Note `영수증과 주문 내역은 주문내역에서 확인할 수
  있어요` 12/500 `#767678`.

### 7.9 Buttons, inputs, chips

| Control | Height | Radius | Style |
|---|---|---|---|
| Primary CTA | 46px mobile (52 on complete) / 54px desktop | 8px | `#00DE5A`, **`#111111` 16.5–18px/700**; pressed `#00C853`; focus ring 3px `rgba(0,222,90,.35)` |
| Soft button (`전액사용`, `구매확정`) | 36–40px | 6px | `#DEF9E6`, `#007A34` 13.5/700 |
| Outline button (`변경` x, `문의하기`, `영수증`) | 30–32px | 6px | white, 1px `#DCDEE0`, `#1E1E23` 12.5/600 |
| Grey grid button | 36px | 6px | `#F5F6F8`, `#1E1E23` 13/600 |
| Text link (`변경`, `복사`) | 26–44px tap | 5px | `#007A34` 11.5–12.5px/700; `복사` sits on `#DEF9E6` pill |
| Input / select | 40–42px | 6px | white, 1px `#DCDEE0`, 13.5/600 `#1E1E23`; placeholder `#AAAAAC`; focus border `#03C75A` + 3px ring; readonly `#F5F6F8` borderless |
| Radio | 22px (44px hit) | 9999px | off: 1.5px `#C8CACC` white; on: ring `#09AA5C` + 12px `#03C75A` dot |
| Checkbox | 20–22px (44px hit) | 5px | off: 1.5px `#C8CACC` white; on: `#03C75A` fill + white tick |
| Tag / chip | 18–22px | 4px (tag) / 9999px (pill) | `기본배송지`: `#007A34` on `#E3F6ED`; `NEW`: `#007A34` on `#DEF9E6`; `오늘 도착 예정`: same; `G+`/`G pay+`: gradient pill white text; info: `#404048` on `#F5F6F8` |
| Hairline | 1px | — | `#EFEFF0` inside cards; 12px canvas gap between sections |

---

## 8. Code: starter HTML (mobile checkout) & capture

### 8.1 Mobile order sheet skeleton (Naver 2025–26 order)

```html
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <link rel="stylesheet"
    href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
  <style>
    :root {
      --ck-green:#03C75A; --ck-green-bright:#00DE5A; --ck-green-strong:#09AA5C; --ck-green-deep:#007A34;
      --ck-green-soft:#DEF9E6; --ck-green-wash:#EEF9F3; --ck-green-tint:#E3F6ED; --ck-teal:#00A4A4; --ck-teal-deep:#007D7D;
      --ck-ink-900:#1E1E23; --ck-ink-700:#404048; --ck-ink-600:#767678; --ck-ink-500:#929294; --ck-ink-400:#AAAAAC;
      --ck-line:#EFEFF0; --ck-line-mid:#DCDEE0; --ck-line-strong:#C8CACC;
      --ck-surface:#FFFFFF; --ck-surface-2:#F5F6F8; --ck-canvas:#F5F6F8; --ck-sale:#D40022;
      --ck-font:"Pretendard Variable",Pretendard,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;
    }
    * { box-sizing: border-box; }
    html, body { margin: 0; }
    body { font-family: var(--ck-font); word-break: keep-all; overflow-wrap: anywhere;
           font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1;
           letter-spacing: -0.01em; color: var(--ck-ink-900); background: var(--ck-canvas);
           -webkit-font-smoothing: antialiased; }
    .appbar { position: sticky; top: 0; z-index: 30; height: 50px; background: #fff;
              display: grid; grid-template-columns: 44px 1fr 76px; align-items: center;
              font-size: 17px; font-weight: 700; text-align: center; }
    .app { max-width: 430px; margin: 0 auto; padding: 4px 12px 132px; }
    .sechead { margin: 12px 2px 6px; display: flex; align-items: center; justify-content: space-between;
               font-size: 17px; line-height: 24px; font-weight: 700; letter-spacing: -0.02em; }
    .sechead:first-child { margin-top: 4px; }
    .sechead .link { border: 0; background: transparent; font: inherit; font-size: 12.5px; font-weight: 700;
                     color: var(--ck-green-deep); padding: 6px 0; }
    .card { background: var(--ck-surface); border-radius: 12px; padding: 11px 14px; overflow: hidden; }
    .row { display: flex; align-items: center; justify-content: space-between; min-height: 32px;
           font-size: 13.5px; color: var(--ck-ink-700); }
    .row b { font-size: 14px; font-weight: 600; color: var(--ck-ink-900); }
    .row .sale { color: var(--ck-sale); font-weight: 700; }
    .hair { height: 1px; background: var(--ck-line); }
    .amt-strip { margin: 10px -14px -11px; padding: 10px 14px; background: var(--ck-surface-2);
                 display: flex; justify-content: space-between; font-size: 14px; font-weight: 700; }
    .pt-row { display: flex; align-items: center; gap: 6px; }
    .pt-input { flex: 1; height: 40px; padding: 0 12px; border: 1px solid var(--ck-line-mid); border-radius: 6px;
                display: flex; align-items: center; justify-content: flex-end; font-size: 14px; font-weight: 700; }
    .soft-btn { height: 40px; padding: 0 12px; border: 0; border-radius: 6px; background: var(--ck-green-soft);
                color: var(--ck-green-deep); font: inherit; font-size: 13.5px; font-weight: 700; }
    .pay-row { display: flex; align-items: center; gap: 8px; min-height: 44px; padding: 0 14px;
               font-size: 15px; font-weight: 500; }
    .radio { width: 22px; height: 22px; border-radius: 9999px; border: 1.5px solid var(--ck-line-strong);
             background: #fff; flex: none; display: grid; place-items: center; }
    .radio.on { border-color: var(--ck-green-strong); }
    .radio.on::after { content: ""; width: 12px; height: 12px; border-radius: 9999px; background: var(--ck-green); }
    .money-box { margin: 8px 14px 12px; padding: 8px 11px; border: 1px solid #8DD8D8; border-radius: 8px;
                 background: #F4FBFB; font-size: 12.5px; }
    .money-box .mt { font-size: 13px; font-weight: 700; color: var(--ck-teal-deep); }
    .cta-bar { position: fixed; left: 0; right: 0; bottom: 0; z-index: 40; padding: 7px 12px calc(10px + env(safe-area-inset-bottom));
               display: flex; flex-direction: column; gap: 5px; background: #fff; }
    .cta { width: 100%; height: 46px; border: 0; border-radius: 8px; background: var(--ck-green-bright);
           color: #111; font: inherit; font-size: 16.5px; font-weight: 700; white-space: nowrap; }
    @media (min-width: 768px) { .cta-bar { max-width: 430px; margin: 0 auto; } }
  </style>
</head>
<body>
  <header class="appbar"><span></span><span>주문서</span><span></span></header>
  <main class="app">
    <div class="sechead">주문상품 <span>⌃</span></div>
    <section class="card"><!-- seller row · product row · 상품 할인 radio --><div class="amt-strip"><span>주문금액</span><b>25,900원</b></div></section>
    <div class="sechead">배송지 <button class="link">변경</button></div>
    <section class="card"><!-- name + 기본배송지 + phone · address · 배송 요청사항 select --></section>
    <div class="sechead">G pay 포인트 <span>보유 1,240원</span></div>
    <section class="card"><div class="pt-row"><span>사용</span><span class="pt-input">0원</span><button class="soft-btn">전액사용</button></div></section>
    <div class="sechead">결제수단 <b style="color:var(--ck-green-deep)">25,900원</b></div>
    <section class="card" style="padding:0">
      <div class="pay-row"><span class="radio on"></span> G pay 머니</div>
      <div class="money-box"><p class="mt">그린페이 머니 통장 1907</p> 보유 45,200원</div>
      <div class="hair"></div><div class="pay-row"><span class="radio"></span> 계좌 간편결제</div>
      <div class="hair"></div><div class="pay-row"><span class="radio"></span> 카드 간편결제</div>
      <div class="hair"></div><div class="pay-row"><span class="radio"></span> 일반결제</div>
      <div class="hair"></div><div class="pay-row"><span class="radio"></span> 페이밀리결제</div>
    </section>
  </main>
  <div class="cta-bar">
    <button class="cta" type="button">25,900원 결제하기</button>
    <button class="cta" type="button">결제하기</button>
  </div>
</body>
</html>
```

### 8.2 Tailwind / Shadcn mapping

| Pattern | Tailwind | Note |
|---|---|---|
| Canvas + white cards | `bg-[#F5F6F8]`, `bg-white rounded-xl px-3.5 py-3` | radius 12 = `rounded-xl`; no `shadow-lg` |
| Section head on canvas | `mt-3 mb-1.5 px-0.5 text-[17px] font-bold tracking-[-0.02em] flex justify-between` | Title is outside the card |
| Point colour | Extend `colors.npay: { DEFAULT:'#03C75A', bright:'#00DE5A', strong:'#09AA5C', deep:'#007A34', soft:'#DEF9E6', wash:'#EEF9F3', tint:'#E3F6ED' }` | Never `bg-green-500` (wrong hex, wrong feel) |
| CTA | `h-[46px] w-full rounded-lg bg-[#00DE5A] text-[#111] text-[16.5px] font-bold` | Stacked two buttons, gap 1.25 |
| Soft button | `h-10 rounded-md bg-[#DEF9E6] text-[#007A34] text-[13.5px] font-bold px-3` | `전액사용`, `구매확정` |
| Radio | Custom appearance-none circle; checked ring `#09AA5C` + dot `#03C75A` | Don't rely on native accent-color |
| Amounts | `tabular-nums text-right whitespace-nowrap` | `원` suffix 12–14px 600–700 |
| Fixed bar | `fixed inset-x-0 bottom-0 z-40 px-3 pt-[7px] pb-[calc(10px+env(safe-area-inset-bottom))] bg-white flex flex-col gap-[5px]` | Content needs `pb-[132px]` |
| Desktop grid | `lg:grid lg:grid-cols-[minmax(0,1fr)_380px] lg:gap-5 max-w-[1216px] mx-auto` | Summary: `lg:sticky lg:top-[80px]` |
| Timeline | Border rail on `<ol>` + absolutely positioned nodes | Active node `ring-4 ring-[#E3F6ED]` |
| Korean breaks | `break-keep` on `body` | Keep addresses and product names at word boundaries |

### 8.3 Render & capture (Playwright)

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1440, "height": 1000}, device_scale_factor=2)
    page = ctx.new_page()
    page.goto("file:///abs/path/kr-checkout-ui-demo.html", wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(500)
    page.screenshot(path="examples/kr-checkout-ui.png", full_page=True)   # board 1440 → 2880px wide
    b.close()
```

For a single mobile screen instead of a board: `viewport={"width": 390, "height": 844}`,
`device_scale_factor=2` → 780 × 1688. In the reference board each phone is **390 × 1190** (phone 01
content ends **17px** above the two-button bar; phone 03 ends **27px** above its bar; phone 02 has
~100px of free canvas under its note).

---

## 9. Output contract

```text
checkout/
├── index.html (or app routes)   ← mobile order sheet + summary; tokens in :root
├── complete.html                ← 주문 완료 (optional)
├── order-detail.html            ← 주문 상세 / 배송조회 timeline (optional)
├── checkout.png                 ← board or screen capture(s), 2×
└── notes.md                     ← sample data notice, payment options, copy strings, breakpoints
```

Report back with:

1. **Screens & flow** — 주문서/결제 → 주문 완료 → 주문 상세·배송조회; mobile 390 and desktop 1280.
2. **Palette & CTA** — `#03C75A` brand marks vs `#00DE5A` CTA with black label, `#DEF9E6` soft
   buttons, contrast notes, single accent count.
3. **Korean formatting** — price, discount `−`, point `원`/`P`, strike, address, date/time, order &
   tracking numbers; CTA label with amount.
4. **Checks** — §10 checklist results measured in the browser (width 390 no horizontal scroll,
   font loaded, CTA fixed & not covering content, contrast pairs, timeline order).
5. **Files & paths** — HTML, PNG, optional platform code.

---

## 10. Validation checklist (run before delivering)

- [ ] **390px mobile has no horizontal scroll** (`scrollWidth <= 390`); desktop activates at
      ≥ 1024px with a 380px sticky summary column.
- [ ] **Pretendard loaded**: `document.fonts.check('700 17px "Pretendard Variable"') === true`;
      fallback stack present.
- [ ] `word-break: keep-all` on `body`; no Korean word breaks mid-word; addresses keep-all.
- [ ] Section titles sit **on the canvas above** white 12px cards (mobile); right meta present
      where editable (`변경`) or priced (`25,900원 ⌃`).
- [ ] Every won amount `tabular-nums` and right-aligned; `25,900원` format (no `₩`/`KRW`);
      discount `−3,000원` in `#D40022` with a label; strike original in `#929294`; points `259원`.
- [ ] Summary arithmetic is consistent across 주문서 → 주문 완료 → 배송조회 → desktop
      (28,900 − 3,000 = 25,900; G pay balance 45,200 → 19,300).
- [ ] CTA is fixed at bottom on mobile: **two stacked 46px `#00DE5A` buttons with `#111` labels**,
      radius 8, first reads `25,900원 결제하기`, and content ends ≥ 12px above the bar.
- [ ] Selected payment = radio ring `#09AA5C` + dot `#03C75A` + `#EEF9F3`/teal box; unselected
      rows stay `#C8CACC` outlines on white; radio rows ≥ 44px.
- [ ] 배송 요청사항 select present with Korean options; address/phone/order/tracking numbers
      Korean-formatted; `복사` pill present.
- [ ] Delivery timeline is newest-first with 3 distinct node states (active/done/upcoming), a
      check icon on done steps, and timestamps; upcoming text uses `#AAAAAC` only.
- [ ] **Contrast AA**: body ≥ 4.5:1; no `#767678` on `#F5F6F8` (use `#404048`); no `#03C75A` /
      `#00DE5A` small text on white (use `#007A34` / `#007D7D`); CTA label is `#111` on `#00DE5A`.
- [ ] **One point colour family** (Naver greens + the single teal G pay 머니 box); no purple
      gradients, no second accent, no real brand logos or Naver marks.
- [ ] Touch targets ≥ 44px; focus-visible rings on inputs, radios, checkboxes, buttons; icon-only
      buttons have `aria-label`; selects have labels.
- [ ] Empty/error/disabled states specified (out-of-stock item, insufficient balance, disabled CTA,
      payment failure banner).
- [ ] Sample shop, payment brand, order number, tracking number labeled fictional where relevant.

---

## 11. Don'ts

- Don't put **white text on `#00DE5A` / `#03C75A`** — real Naver uses a **black label** on bright
  green; white-on-green fails AA (1.81:1 / 2.25:1).
- Don't use `#03C75A` for the big CTA fill and `#00DE5A` for nothing — `#03C75A` is marks/badges,
  `#00DE5A` is the button.
- Don't keep titles *inside* the mobile cards with 16px radius and drop shadows — the 2025–26
  Naver order sheet puts 17px titles on the `#F5F6F8` canvas above 12px white cards.
- Don't use `#03C75A` / `#00DE5A` for small text on white — that's what `#007A34` / `#007D7D` is for.
- Don't put `₩`, `KRW`, spaces before `원`, or proportional digits in money rows.
- Don't label the primary CTA without the amount; don't hide shipping/discount lines from summary.
- Don't make the whole selected payment row green, and don't signal selection with colour alone —
  ring + dot + tint together.
- Don't let the fixed bottom bar cover the last card; don't use `position: fixed` for cards or
  headers that should scroll.
- Don't force desktop two-column layout onto a 390px phone; don't put the CTA inside a scrollable
  card on mobile.
- Don't use English placeholder copy (`Shipping address`, `Payment method`, `Pay now`) or en-US
  date/phone/currency formats in a Korean checkout.
- Don't copy Naver's logo, wordmark, `N pay` / `N+` marks or proprietary illustrations; use a
  neutral monogram/gradient pill and the project's own payment brand name.
- Don't use saturated political red/blue or stage red-vs-blue comparisons; `#D40022` is only for
  discount `−` amounts, price emphasis, required marks, and errors.
- Don't show fake tracking numbers as if live, and don't label sample data as real.

---

## 12. Reference evidence (v1.7 measured changes)

| Observed on real Naver screens | Old v1.6 (wrong) | v1.7 (fixed) |
|---|---|---|
| 2025-06 Naver Pay order page: CTA `10,600원 결제하기` / `결제하기` fill sampled **`#01DE5A`**, label **black**; Plus Store `N 구매하기` fill **`#00DE5A`**, label `#000000` | `#03C75A` fill with white text | `#00DE5A` fill, `#111` label, two stacked buttons |
| `전액사용` button bg sampled **`#DEF9E6`**, text dark green `~#007F2B` | `#EAF9F0` + `#007A3D` | `#DEF9E6` + `#007A34` |
| Naver Pay guide (developers.pay.naver.com/design/bridge): Green 500 **`#09AA5C`**, 600 `#0B9552`, 200 **`#E3F6ED`**, 100 **`#EEF9F3`**; grayscale `#F6F8FA #F3F5F7 #EFEFF0 #DCDEE0 #C8CACC #AAAAAC #929294 #767678 #404048 #1E1E23` | ad-hoc grey ramp (`#111827…`) | exact guide ramp |
| Canvas sampled **`#F5F6F8`**, cards pure white radius ~**12px**, section titles on the grey canvas above cards | cards radius 16 with titles inside | titles on canvas, 12px cards |
| Order page bottom: two stacked green buttons, radius ~8, side margin 12 | single 52px rounded-12 button | two stacked 46px radius-8 buttons |
| Money box around `네이버페이 머니 하나통장 1907`: teal border/text (~`#00A4A4`) | plain text row | teal box `#8DD8D8`/`#F4FBFB` + `#007D7D` title |
| Payment rows: flat 44px rows with hairline separators + 22px radios, not bordered cards | bordered 12px radio cards | flat rows + hairline |
| Point section: `N pay 포인트` title alone; balance row `보유 ? 20,132원` inside the card above the `사용` input + `전액사용` | balance on header, not in card | balance row inside card with `?` |
| Amount red sampled **`#D40022`**; `N pay+` pill gradient green→blue | `#C81E1E` | `#D40022`, gradient pill |
| Order detail: title `주문 상세정보`, order-no card + `영수증` outline, `구매확정(최대 …원 적립)` soft-green banner, 2-col grey grid | custom hero/timeline look | mirrored order-detail layout + timeline |
