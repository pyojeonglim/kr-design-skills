---
name: Korean Social Auth & Consent Sheet
slug: kr-social-auth
version: "1.8"
category: auth-login
description: "Korean social-login and terms-consent UI system (v1.8) verified 1:1 against the official design guides — Kakao Login #FEE500 button with #191919 label and fixed 12px radius, Naver Login button in the designated #03A94D green with the N mark 16px+ and 8px gap, Sign in with Apple #000000 with 'Apple로 로그인' and the 43% title rule, a '최근 로그인' recent-login speech-bubble tooltip, and a Toss-style terms-consent bottom sheet (전체 동의, [필수]/[선택] 44px checklist rows, [>] terms links, fixed bottom CTA with disabled/active/mixed states). Covers the mobile 390px login screen, the consent bottom sheet, and the 440px desktop login modal for a fictional Korean service 모아(Moa)."
license: MIT
# Independent design interpretation. Not affiliated with, endorsed by, or sponsored by Kakao, Naver, Apple or Toss.
colors:
  kakao-container: "#FEE500"
  kakao-label: "#191919"
  naver-login: "#03A94D"
  naver-login-ink: "#FFFFFF"
  naver-brand: "#03C75A"
  apple-bg: "#000000"
  apple-ink: "#FFFFFF"
  primary: "#2F6BFF"
  primary-pressed: "#1F55E0"
  primary-ink: "#1B4FD8"
  primary-soft: "#EAF0FF"
  ink-900: "#191F28"
  ink-700: "#4E5968"
  ink-600: "#6B7684"
  ink-500: "#8B95A1"
  ink-400: "#B0B8C1"
  line: "#E5E8EB"
  line-soft: "#F0F2F5"
  line-check: "#8B95A1"
  surface: "#FFFFFF"
  surface-2: "#F2F4F6"
  canvas: "#F5F6F8"
  tooltip: "#191919"
  scrim: "rgba(17, 24, 39, 0.55)"
  disabled-bg: "#E5E8EB"

typography:
  font-sans: "Pretendard Variable, Pretendard, -apple-system, BlinkMacSystemFont, Apple SD Gothic Neo, Noto Sans KR, Malgun Gothic, sans-serif"
  font-system: "-apple-system, BlinkMacSystemFont, Apple SD Gothic Neo, Pretendard Variable, Pretendard, sans-serif"
  kakao-label:
    size: 17px
    lineHeight: 24px
    weight: 600
    note: "30pt on the 90px official standard = 33% of height → 17px at 52px"
  naver-label:
    size: 16.5px
    lineHeight: 22px
    weight: 600
  apple-label-latin:
    size: 22px
    note: "43% of a 52px button (Apple HIG custom-button rule)"
  apple-label-ko:
    size: 17px
    weight: 600
    note: "optical correction for Hangul 'Apple로 로그인' — matches the official Latin cap height and Kakao/Naver labels"
  sheet-title:
    size: 22px
    lineHeight: 30px
    weight: 800
    tracking: -0.03em
  sheet-body:
    size: 14.5px
    lineHeight: 21px
    weight: 500
  checklist-row:
    size: 15.5px
    lineHeight: 22px
    weight: 500
  agree-all:
    size: 17px
    lineHeight: 24px
    weight: 700
  cta:
    size: 17px
    lineHeight: 24px
    weight: 700
  caption:
    size: 12.5px
    lineHeight: 17px
    weight: 500
  tooltip:
    size: 12px
    lineHeight: 16px
    weight: 700

rounded:
  kakao: 12px
  naver: 8px
  apple: 12px
  button: 12px
  sheet: 24px
  cta: 16px
  checkbox: 6px
  checkbox-lg: 7px
  tooltip: 8px
  full: 9999px

spacing:
  base: 4px
  screen-gutter: 24px
  button-height-mobile: 52px
  button-height-desktop: 50px
  button-gap: 10px
  checklist-row: 44px
  agree-all-row: 56px
  cta-height: 56px
  sheet-padding-x: 20px
  sheet-padding-bottom: 18px
  desktop-modal-width: 440px
  desktop-modal-padding: "28px 32px 26px"

motion:
  fast: 120ms
  base: 200ms
  easing: "cubic-bezier(0.2, 0, 0, 1)"
  sheet: "transform 280ms cubic-bezier(0.2, 0, 0, 1)"

breakpoints:
  mobile: 390px
  modal: 440px
  desktop: 1024px
---

# Korean Social Auth & Consent Sheet — DESIGN.md (v1.8)

> A drop-in design system for the **Korean login screen** (Kakao · Naver · Apple · optional Toss)
> and the **terms-consent bottom sheet** that follows it. Every provider button rule below was
> checked 1:1 against the provider's own official design guide and official assets (2026-12-20).
>
> Coding agents (Codex, Claude Code, Cursor, ChatGPT): read this whole file before generating any
> login, social-auth, sign-up agreement or consent UI. When a rule here conflicts with a generic
> OAuth template, **this file wins**.

Reference render: [`examples/kr-social-auth-demo.html`](../../examples/kr-social-auth-demo.html)
→ [`examples/kr-social-auth.png`](../../examples/kr-social-auth.png) — three 390 × 844 mobile
screens (01 로그인 · 02 약관 동의 전 · 03 약관 동의 후) and a 1280 × 802 desktop login modal,
captured at 2×. Side-by-side official-reference sheet: `scratch/social_auth_compare.png`
(working copy); raw official assets in `scratch/social_auth_refs/`. The service `모아(Moa)`, its
copy and all figures are fictional; this is an independent interpretation of public Korean login
patterns, not affiliated with or endorsed by Kakao, Naver, Apple or Toss.

**What v1.8 fixed against the official guides (details in §13):**

- **Naver login-button green is `#03A94D`, not the brand `#03C75A`.** The official Naver Login
  button guide (2025–26) designates `#03A94D` (RGB 3/169/77) for the button, with white logo and
  white label. `#03C75A` is Naver's general brand green and must not fill the login button.
- **Kakao radius is a fixed `12px`** at any height; container `#FEE500`, symbol `#000000`, label
  `#191919` (sync guide; login guide: 85% black — the official graphic samples `#181818`).
- **Apple title is `Apple로 로그인`** (no space after Apple) and the title is sized at 43% of the
  button height for Latin; Hangul is optically corrected to ~17px at 52px.
- **Consent rows are 44px targets** with `[필수]` / `[선택]` tags, a `>` chevron to open the full
  terms, a separate `전체 동의` row, and a fixed 56px bottom CTA with disabled / mixed / active
  states (Toss-style terms screen + TDS AgreementV4 / useBottomSheet patterns).

---

## 1. Design Principles

1. **The provider owns the button.** Each social button is a licensed piece of another brand's UI:
   colour, radius, symbol, label and relative size are not a place for taste. Rebuild the HTML/CSS
   faithfully from the official spec (§2) instead of "cleaning it up".
2. **One stack, one rhythm.** All provider buttons in a stack share the same width, the same
   height (52px mobile / 50px desktop) and a 10px gap. Only the radius, fill and label follow the
   provider. Never shrink Apple or Naver below the others.
3. **A quiet Korean canvas.** White `#FFFFFF` screen, one Moa-blue accent `#2F6BFF`, ink ramp
   `#191F28 → #4E5968 → #6B7684 → #8B95A1 → #B0B8C1`, hairlines `#E5E8EB`. No gradients, no
   shadows on buttons, no second accent.
4. **Remember for the user.** The method used last time gets a small dark `최근 로그인` speech
   bubble above its button — one bubble, only when a previous login exists.
5. **Consent is a checklist, not a wall.** `전체 동의` on top, then 44px rows: checkbox → `[필수]`
   or `[선택]` → terms title → `>` to read. Required rows enable the CTA; optional rows never
   block it; optional consent is never pre-checked.
6. **The CTA says what happens next.** `동의하고 계속하기` in Moa blue, fixed to the bottom of
   the sheet with 56px height and 16px radius. Disabled until the required rows are checked —
   and the helper line says exactly how many remain.

---

## 2. Provider buttons — official specs (the core of this skill)

### 2.0 At a glance

| Provider | Fill | Symbol | Label | Radius | Height | Label size | Symbol → label | Official source |
|---|---|---|---|---|---|---|---|---|
| **Kakao** | `#FEE500` | speech bubble `#000000` | `#191919` (official graphic `#181818`) | **12px fixed** | 52px | 17px / 600 (30pt@90 → 33%) | 24px symbol, 7px gap | Kakao Login 디자인 가이드 + 리소스 미리보기 |
| **Naver** | **`#03A94D`** | N mark `#FFFFFF`, **17px** | `#FFFFFF` | **8px** | 52px | 16.5px / 600 | 8px gap (measured 9dp) | 네이버 로그인 버튼 사용 가이드 + 공식 PNG 팩 |
| **Apple** | `#000000` | Apple logo `#FFFFFF`, 17px ink | `#FFFFFF` | 12px (match UI) | 52px | Korean `17px` / 600 (Latin 43% = 22px) | 8px gap | Sign in with Apple HIG + appleid CDN 버튼 |
| **Toss** (optional) | `#3182F6` | none | `#FFFFFF` | 16px (xlarge) | 56px | 17px / 600 | — | TDS Mobile Button / 토스 로그인 |

**Order** on a Korean login screen: most-used first — Kakao, Naver, Apple, then (if offered) Toss.
A brand-new service with no data uses Kakao → Naver → Apple. On iOS show Apple at equal size and
prominence whenever another third-party login exists (App Store Review 4.8); never place Apple
below a scroll fold or as a tiny icon. Optional secondary action under a divider: `이메일로 로그인`.

### 2.1 Kakao — `카카오 로그인`

Official guide (developers.kakao.com/docs/ko/kakaologin/design-guide, kakaosync/design-guide):

- **Container** `#FEE500`; **symbol** `#000000` (Kakao Sync guide: 90%); **label** `#000000 85%`
  (Kakao Login guide) / `#191919` (Kakao Sync guide — the official standard graphic samples
  `#181818`, so `#191919` is the practical token).
- **Radius is 12px fixed** ("Fix 12px" in the container guide) — not a percentage. On a 52px button
  that is proportionally rounder than the 90px standard; that is correct, do not shrink it.
- **Label font**: 30pt(sp/dp) on the 90px standard = 33% of button height, OS default system font,
  no letter-spacing change, label height ≤ ⅓ of container height. At 52px → **17px / 600**.
- **Copy**: complete `카카오 로그인` (`Login with Kakao`), short `로그인` (`Login`), Kakao Sync
  `카카오로 시작하기`. Don't invent other verbs.
- **Symbol** must be present, unmodified, no Kakao CI, no functional icon; place it left of a
  centred label (allowed) or left-aligned with the label left-aligned. Never use Kakao's CI wordmark
  or the yellow `TALK` bubble as the symbol.
- Measured from the official standard graphic (434 × 140 = design 279 × 90 at 1.556×):
  symbol ink 56 × 54 → **38.6% of height**, left inset 45 (10.4%), symbol-to-label gap 20 (14%),
  label ink 41 → **29.3% of height** (matches 17px Pretendard at 52px, ink 28.8%).
- Don't use a brown/grey/white container to "fit the brand"; the colour guide image shows those as
  wrong examples.

### 2.2 Naver — `네이버 로그인`

Official guide (developers.naver.com/docs/login/bi/bi.md) + the official `NAVER_login_KR.zip`
assets (`Light_KR_green_center_H56.png`, `wide_H48/H56`, `icon_H48/H56`, white variants):

- **Designated colour `#03A94D` (RGB 3/169/77)** — "지정 컬러는 변경할 수 없으며". Recommended:
  background `#03A94D`, logo `#FFFFFF`, label `#FFFFFF`. White-background variant: background
  `#FFFFFF`, N logo `#03A94D`, label `#000000` (1px `#E5E8EB`-ish outline from the asset) — use it
  only on dark or non-white pages, never when the neighbouring buttons are coloured.
- **Complete type is recommended.** N mark size: complete type **16px minimum**, icon type 18px.
  The label must be **smaller than the logo height**.
- **Centered layout**: N mark + label centred as a group with an **8px gap** (measured 37px @4x ≈
  9dp including anti-aliasing). **Left layout** (wide): mark inset 20px from the left, label
  centred on the whole button, expansion space equal on both sides.
- **Copy can change** if the intent stays "log in with Naver": `네이버 로그인` (default),
  `네이버로 3초 만에 시작하기`, `네이버로 간편가입`, `Log in with NAVER`.
- **Radius 8px** at 48–56px height (official PNG: 32px @4x), **measured sizes**: H48 = 48dp,
  H56 = 56dp, width 368dp (wide/center), label ink 15dp (H48) → 15.75dp (H56), N size
  18dp (wide H48) · 16dp (center H48) · 20dp (wide H56) · 18dp (center H56). At our 52px
  button: **N 17px, label 16.5px**.
- Don't fill the button with brand `#03C75A` (that is for non-login Naver UI), don't shrink Naver
  below another provider, don't use the white variant next to coloured buttons, don't recolour or
  restyle the N mark.

### 2.3 Apple — `Apple로 로그인`

Official HIG (Sign in with Apple) + the official dynamic button (appleid.cdn-apple.com/appleid/button):

- **Styles**: **black** (`#000000` fill, white logo + white title) on white/light backgrounds —
  the default; **white with outline** on white pages that need contrast; **white** on dark
  backgrounds. Logo and title are always the same colour (white or black), never a brand colour.
- **Titles**: `Apple로 로그인` / `Apple로 등록` / `Apple로 계속하기` (Korean; note there is **no
  space** after `Apple` — `Apple 로그인` is an App Store rejection reason). English: `Sign in with
  Apple` / `Sign up with Apple` / `Continue with Apple`. Do not paraphrase.
- **Sizing**: minimum 140 × 30pt; margin around the button ≥ 1/10 of its height; a button with
  logo + text is always rectangular; corner radius may be changed to match your UI (we use 12px).
- **Title size = 43% of the button height** with the system font (52px → 22px). Hangul glyphs fill
  the em box much more than Latin, so `Apple로 로그인` at 22px looks ~40% larger than the official
  Latin button; use **17px / 600** at 52px for Korean (matches the official Latin cap height ≈
  15px and the Kakao/Naver labels). Use 22px when the title is English.
- **Logo height = button height** per HIG: at 52px the official PNG's Apple mark is **14 × 17px**
  (17px tall) with a 9px logo-to-title gap, content centred (left/right margins ≈ 60px on 320px).
  Never hand-draw the Apple mark — use the official Apple Design Resources SVG/PNG artwork
  (`applelogo` SF Symbol / downloadable logo) at this height.
- Apple button must be **no smaller and no less prominent** than the other sign-in buttons; it
  should not require scrolling to see.

### 2.4 Toss (optional 4th provider)

When the product's users are Toss-native, a `토스로 로그인` button follows the TDS system rather
than a separate brand kit: fill `#3182F6`, white 17px/600 label, TDS button sizes small 32 / r8 ·
medium 38 / r10 · large 48 / r14 · xlarge **56 / r16** (use xlarge), no logo inside the button
(the Toss app consent sheet supplies the branding), pressed `#2272EB`, disabled opacity 0.30 or
`#E5E8EB`/`#B0B8C1`. Toss Login itself shows its own consent screen inside the Toss app and
returns an authorization code — your app only needs the button and the terms you registered.

### 2.5 Button stack rules

```text
[ 최근 로그인 ]            ← speech bubble, only on the last-used method
┌──────────────────────────────────────┐
│  (symbol)  카카오 로그인              │  52px · #FEE500 · r12 · #191919 17/600
└──────────────────────────────────────┘
┌──────────────────────────────────────┐
│  (N)  네이버 로그인                   │  52px · #03A94D · r8 · #FFFFFF 16.5/600
└──────────────────────────────────────┘
┌──────────────────────────────────────┐
│  ()  Apple로 로그인                   │  52px · #000000 · r12 · #FFFFFF 17/600
└──────────────────────────────────────┘
        ────────── 또는 ──────────
┌──────────────────────────────────────┐
│           이메일로 로그인              │  52px · outline 1px #E5E8EB · r12
└──────────────────────────────────────┘
```

- Full-width buttons: side margin 24px on a 390px screen → **342px** wide; 10px gap; 52px tall.
- Desktop modal: **376px** wide (modal 440px with 32px padding), **50px** tall, same gap.
- One accent (Moa blue) appears only on the primary action/checked state — the provider fills
  are their own colours and do not count as accents on the screen.
- Touch targets are 52px tall (≥ 44px); the whole row is the button.

---

## 3. Recent-login speech bubble (`최근 로그인`)

Korean apps (11번가 2023 login redesign, 29CM, Toss, etc.) place a small speech-bubble tooltip
above the social method the user chose last time — "재방문 고객이 바로 기억할 수 있게".

| Property | Value |
|---|---|
| Shape | pill, radius 8px, **24px** tall, 9px horizontal padding, 9px triangular tail pointing down |
| Fill / text | `#191919` / `#FFFFFF` 12px 700 (`letter-spacing: -0.01em`) |
| Position | centred over the button, 34px above the button top (tail tip ~6px above it) |
| Content | exactly `최근 로그인` (no provider name — it sits on the provider itself) |
| When | only when a previous login exists; store the provider key (`kakao` / `naver` / `apple` / `toss`) in local storage on success and show on return |
| When not | first visit, after logout-with-clear, or if that provider is no longer in the stack |

Only **one** bubble at a time. On mobile and desktop it is identical; do not animate it (a static
bubble reads as information, a bouncing one reads as an ad). Announce it as text, not as a
notification, and leave ≥ 30px of headroom above the first button so it never overlaps the
heading.

---

## 4. Login screen anatomy

### 4.1 Mobile (390 × 844, white)

| Zone | Size | Rule |
|---|---|---|
| Status bar | 44px | White, time 9:41, island, signal/wifi/battery — system icons |
| Close | 44px hit, top-right, 24px margin | `✕` 22px, 2.1px stroke, `#191F28` — only when the login is a modal/sheet |
| Brand block | mark 56px (radius 16) · name 28/800 · tagline 15/500 `#4E5968` | Centred; margin-top 48px; mark = Moa blue rounded square + white M glyph |
| Provider stack | margin-top 64px, padding-top 34px (tooltip room) | See §2.5; 3 buttons + optional Toss |
| Divider | `또는`, 13/500 `#6B7684`, 1px `#E5E8EB` lines | margin-top 22px |
| Secondary | `이메일로 로그인`, 52px outline, 16/600 | margin-top 14px |
| Sign-up line | 13.5/500 `#4E5968`, link `회원가입` in `#1B4FD8` 700 underlined | above the legal line |
| Legal | 12.5/500 `#6B7684`, 2 lines max, underlined `이용약관` · `개인정보 처리방침` | pinned to the bottom (22px padding); never hide it behind the scroll |

The same screen sits behind the consent sheet, dimmed by `rgba(17,24,39,.55)`.

### 4.2 Desktop login modal (1280 × 802 reference)

```text
┌───────────────────────────── page behind (dimmed) ─────────────────────────────┐
│  header: mark 모아 · nav 기록 캘린더 통계 설정 · [로그인]                        │
│  hero …  (everything under rgba(17,24,39,.55))                                 │
│                    ┌──────────── modal 440px, r24 ────────────┐               │
│                    │                                     ✕     │               │
│                    │            (M) 48px                          │               │
│                    │      모아에 오신 걸 환영해요  24/800          │               │
│                    │   로그인하고 흩어진 기록을 한곳에 모아 보세요 │               │
│                    │            [ 최근 로그인 ]                     │               │
│                    │  [ 카카오 로그인 ] 50px r12                   │               │
│                    │  [ 네이버 로그인 ] 50px r8                    │               │
│                    │  [ Apple로 로그인 ] 50px r12                  │               │
│                    │         ─── 또는 ───                          │               │
│                    │  [ 이메일로 로그인 ] 50px outline             │               │
│                    │      계속 진행하면 … 동의하게 됩니다.          │               │
│                    └───────────────────────────────────────────────┘               │
└─────────────────────────────────────────────────────────────────────────────────┘
```

| Zone | Size | Rule |
|---|---|---|
| Modal | **440px**, radius 24px, padding `28px 32px 26px`, shadow `0 24px 64px rgba(17,24,39,.28)` | Centred over the dimmed page; page header/hero stay visible but inert |
| Close | 40px hit, top 12 / right 12 | 22px `✕` in `#4E5968` |
| Brand | mark 48px r14 · title 24/32 800 · sub 14.5/500 `#4E5968` | Centred |
| Stack | margin-top 22px, padding-top 32px, buttons 50px, gap 10px | Provider tokens unchanged; Apple label 16.5px at 50px |
| Footer | `또는` divider, outline button 50px, legal 12.5px centred | Same order as mobile |

At `< 768px` the modal becomes a full-height bottom sheet (radius 24px top corners) or a page; the
stack never becomes a row of icons on mobile unless the product asks for the 11st-style icon
layout (in that case keep the official circles: Kakao yellow, Naver `#03A94D`, Apple black).

---

## 5. Terms-consent bottom sheet (모바일)

### 5.1 Anatomy (390 × 541 sheet on 390 × 844)

```text
░░░░░░░ dimmed login screen (rgba(17,24,39,.55)) ░░░░░░░░
╭──────────────────────────────────────────────────────╮  r24 top
│                     ▬▬▬▬  grabber 40×4 #D1D6DB         │  top 10
│  모아를 시작하려면                                      │  h2 22/30 800
│  동의가 필요해요                                        │
│  필수 항목에 동의하면 바로 시작할 수 있어요              │  p 14.5/21 500 #4E5968
│                                                        │
│  ☐  전체 동의                                          │  56px row, cb 24
│     필수·선택 항목에 모두 동의합니다                    │  12.5/17 #6B7684
│  ────────────────────────────────────────────────      │  1px #F0F2F5
│  ☐  [필수] 만 14세 이상입니다                           │  44px
│  ☐  [필수] 서비스 이용약관 동의                      ›  │  44px, chevron 18px
│  ☐  [필수] 개인정보 수집·이용 동의                    ›  │  44px
│  ☐  [선택] 마케팅 정보 수신 동의                      ›  │  44px
│  ☐  [선택] 위치기반서비스 이용약관 동의               ›  │  44px
│                                                        │
│  ┌────────────────────────────────────────────────┐    │
│  │              동의하고 계속하기                   │    │  56px · r16 · #2F6BFF · 17/700 white
│  └────────────────────────────────────────────────┘    │
│            필수 항목 3개에 동의해 주세요                 │  12.5/17 #6B7684 centred
╰──────────────────────────────────────────────────────╯
```

| Zone | Size | Rule |
|---|---|---|
| Scrim | full screen `rgba(17,24,39,.55)` | Dims the login screen; tapping it closes the sheet only if the user has not started consenting |
| Sheet | white, radius **24px 24px 0 0**, padding `10px 20px 18px`, shadow `0 -10px 32px rgba(17,24,39,.18)` | Slides up; content ends 18px above the phone bottom |
| Grabber | 40 × 4px, r9999, `#D1D6DB`, centred | 10px from the top; no drag bar with arrows |
| Title | 22 / 30, 800, `-0.03em`, `#191F28` | Two lines max; name the service and the ask (`모아를 시작하려면 동의가 필요해요`) |
| Sub | 14.5 / 21, 500, `#4E5968` | One line: what unlocks the CTA |
| `전체 동의` row | **56px**, checkbox **24px** r7, label 17/700, caption 12.5/500 `#6B7684` | Toggle-all; its state is derived from the children (see §5.3) |
| Divider | 1px `#F0F2F5`, margin 8px 2px 4px | Between the all-row and the list |
| Checklist row | **min-height 44px**, padding `0 2px`, gap 8px | checkbox 22px → tag → title (15.5/500) → chevron pushed right |
| Checkbox | 22px, r6, 1.5px `#8B95A1` border on white · checked `#2F6BFF` fill + white tick 13px | Hit area = the whole 44px row; never colour-only (tick appears) |
| Tag | `[필수]` 13.5/700 `#1B4FD8` · `[선택]` 13.5/700 `#6B7684` | Always bracketed; required first, optional after |
| Chevron `>` | 18px, 2px stroke, `#8B95A1`, 28px box inside the 44px row | Opens the full terms text (new page or secondary sheet). Rows without a document (e.g. `만 14세 이상입니다`) have **no** chevron |
| CTA | **56px**, r16, 17/700 white on `#2F6BFF`; pressed `#1F55E0`; disabled `#E5E8EB` bg + `#B0B8C1` text | Fixed inside the sheet; label states the action `동의하고 계속하기` |
| Helper | 12.5/17 500 `#6B7684` centred, 8px below CTA | Disabled: `필수 항목 3개에 동의해 주세요` · Active with optional declined: `선택 항목에 동의하지 않아도 모아를 이용할 수 있어요` |

### 5.2 Copy rules for the checklist

- Typical required set (3): `만 14세 이상입니다` · `서비스 이용약관 동의` · `개인정보 수집·이용 동의`.
  Optional set: `마케팅 정보 수신 동의` · `위치기반서비스 이용약관 동의` (only include what you use).
- Put the legally required items first; never invent a required marketing consent — marketing,
  night-time push (`야간 혜택 수신`) and location-based services are optional in Korea.
- Optional items start **unchecked** and are never bundled into required-only "agree all" button
  without the user's explicit tap; `전체 동의` is a convenience toggle the user presses themselves.
- One line per row: `[필수]` + short document name. Keep sub-bullets (Toss screenshot) for a
  second-level detail under an optional item only when the law requires them; they are 13/500
  `#6B7684` with a `·` bullet, indented under the parent row.

### 5.3 `전체 동의` and CTA state logic

| Child state | `전체 동의` box | CTA (`동의하고 계속하기`) | Helper line |
|---|---|---|---|
| All unchecked | empty | **disabled** `#E5E8EB` / `#B0B8C1` | `필수 항목 3개에 동의해 주세요` |
| Required checked, some optional unchecked | **mixed** (blue minus `−`) | **active** `#2F6BFF` / white | `선택 항목에 동의하지 않아도 모아를 이용할 수 있어요` |
| Required checked, all optional checked | **checked** (blue tick) | **active** | none (or `모두 동의했어요`) |
| Required missing, some optional checked | mixed | **disabled** | `필수 항목 N개에 동의해 주세요` |

- Tapping `전체 동의` checks every row; tapping it again clears every row.
- Tapping a child unchecks `전체 동의` (goes to mixed) without touching the others.
- Optional rows never gate the CTA. Disabled CTA is `disabled` in HTML, not just grey — screen
  readers must hear it; the helper line explains the remaining count.
- On success the sheet closes and the selected provider's auth flow starts; the button that opened
  the sheet does not double-fire.

### 5.4 Desktop terms modal

On web the same content is a centred **440px modal** (radius 24, padding 24px 28px 26px) or a
right-side panel — never a full-screen block. The checklist rows can be 40–44px tall on desktop
(touch rule still 44px on small screens). Title 22/800, `전체 동의` 16/700 with a 22px checkbox,
rows 14.5/500, CTA 52px r14 at the bottom. Use a scrollable body only when the document list is
long; keep the CTA and `전체 동의` visible.

---

## 6. Color system & contrast

### 6.1 Tokens (`--sa-*`)

| Token | Hex | Role |
|---|---|---|
| `--sa-kakao` | `#FEE500` | Kakao container — official |
| `--sa-kakao-ink` | `#191919` | Kakao label / symbol — official (symbol `#000000` allowed) |
| `--sa-naver` | `#03A94D` | **Naver login button** designated colour — official |
| `--sa-naver-ink` | `#FFFFFF` | Naver logo + label — official |
| `--sa-naver-brand` | `#03C75A` | Naver general brand green — **not** for the login button |
| `--sa-apple` | `#000000` | Sign in with Apple black style |
| `--sa-apple-ink` | `#FFFFFF` | Apple logo + title |
| `--sa-primary` | `#2F6BFF` | Moa brand blue — CTA, checked boxes, mixed box |
| `--sa-primary-press` | `#1F55E0` | Pressed CTA |
| `--sa-primary-ink` | `#1B4FD8` | Small blue text on white (`[필수]`, links) 6.65:1 |
| `--sa-primary-soft` | `#EAF0FF` | Weak blue surfaces |
| `--sa-ink-900` | `#191F28` | Headlines, labels, row titles |
| `--sa-ink-700` | `#4E5968` | Body, sub copy |
| `--sa-ink-600` | `#6B7684` | Captions, `[선택]`, helper on white — 4.62:1 |
| `--sa-ink-500` | `#8B95A1` | Chevrons, non-essential meta, checkbox border — 3.04:1 |
| `--sa-ink-400` | `#B0B8C1` | Disabled text |
| `--sa-line` | `#E5E8EB` | Outline buttons, dividers |
| `--sa-line-soft` | `#F0F2F5` | Sheet inner divider |
| `--sa-line-strong` | `#8B95A1` | Checkbox outline (3:1 UI boundary) |
| `--sa-surface` | `#FFFFFF` | Screen, sheet, modal |
| `--sa-surface-2` | `#F2F4F6` | Tiles, browser bar |
| `--sa-canvas` | `#F5F6F8` | Board/canvas behind frames |
| `--sa-tooltip` | `#191919` | 최근 로그인 bubble |
| `--sa-scrim` | `rgba(17,24,39,.55)` | Sheet scrim / modal dim |
| `--sa-disabled-bg` | `#E5E8EB` | Disabled CTA |

### 6.2 Measured contrast (WCAG)

| Foreground / background | Ratio | Use |
|---|---|---|
| `#191919` on `#FEE500` | **13.75:1** | Kakao label ✓ |
| `#FFFFFF` on `#000000` | **21.0:1** | Apple button ✓ |
| `#FFFFFF` on `#2F6BFF` | **4.50:1** | Moa CTA, checked box tick ✓ (17px/700) |
| `#1B4FD8` on `#FFFFFF` / `#EAF0FF` | 6.65 / 5.83:1 | `[필수]` tag, links ✓ |
| `#191F28` on `#FFFFFF` / `#F2F4F6` | 16.56 / 15.02:1 | Titles ✓ |
| `#4E5968` on `#FFFFFF` / `#F2F4F6` | 7.11 / 6.45:1 | Body ✓ |
| `#6B7684` on `#FFFFFF` | 4.62:1 | Captions, `[선택]` ✓ |
| `#8B95A1` on `#FFFFFF` | 3.04:1 | Checkbox outline, chevron, large glyphs only ✓ (UI boundary) |
| `#FFFFFF` on `#03A94D` | **3.09:1** | Naver official white label — brand-mandated; keep it on the Naver button only, never copy this pair elsewhere |
| `#FFFFFF` on `#03C75A` | 2.25:1 | ✗ never (also not the login-button colour) |
| `#B0B8C1` on `#E5E8EB` | 1.63:1 | Disabled CTA only (WCAG-exempt state) |
| `#8B95A1` on `#F2F4F6` | 2.76:1 | ✗ — use `#6B7684` for text on grey surfaces |

Rule: body text ≥ 4.5:1; UI component boundaries ≥ 3:1; the two provider-mandated pairs that sit
under AA for normal text (Naver white-on-`#03A94D`, and the official Naver white-variant) are
**only** allowed on the official provider button, because the brand guide requires them.

---

## 7. Korean typography & copy

| Role | Mobile | Desktop | Weight | Notes |
|---|---|---|---|---|
| Brand name | 28 / 36 | 24 / 32 (modal title) | 800 | `-0.03em` |
| Tagline / modal sub | 15 / 22 | 14.5 / 21 | 500 | `#4E5968` |
| Provider label (Kakao) | 17 / 24 | 17 / 24 | 600 | `#191919` on `#FEE500` |
| Provider label (Naver) | 16.5 / 22 | 16.5 / 22 | 600 | `#FFFFFF`, N 17px |
| Provider label (Apple, KO) | 17 / 24 | 16.5 / 24 | 600 | system font stack; Latin title 43% of height |
| Divider `또는` | 13 / 18 | 13 / 18 | 500 | `#6B7684` |
| Outline button | 16 / 24 | 16 / 24 | 600 | `#191F28` |
| Sheet title | 22 / 30 | 22 / 30 | 800 | `-0.03em` |
| Sheet sub | 14.5 / 21 | 14.5 / 21 | 500 | `#4E5968` |
| `전체 동의` | 17 / 24 | 16 / 22 | 700 | + caption 12.5/17 500 `#6B7684` |
| Checklist title | 15.5 / 22 | 14.5 / 21 | 500 | `-0.015em` |
| `[필수]` / `[선택]` | 13.5 / 20 | 13.5 / 20 | 700 | `#1B4FD8` / `#6B7684` |
| CTA | 17 / 24 | 16.5 / 24 | 700 | white on `#2F6BFF` |
| Helper / legal | 12.5 / 17 | 12.5 / 18 | 500 | `#6B7684` |
| Tooltip | 12 / 16 | 12 / 16 | 700 | white on `#191919` |

- Pretendard Variable (CDN) for Korean; Apple button uses the system stack
  `-apple-system, "Apple SD Gothic Neo", …` so it reads like the OS button.
- `word-break: keep-all; overflow-wrap: anywhere; font-variant-numeric: tabular-nums;`
  `letter-spacing: -0.01em` body / `-0.03em` titles; `-webkit-font-smoothing: antialiased`.
- Copy is 해요체 and plain: `모아를 시작하려면 동의가 필요해요`, `필수 항목에 동의하면 바로 시작할 수
  있어요`, `선택 항목에 동의하지 않아도 모아를 이용할 수 있어요`, `동의하고 계속하기`. No
  exclamation marks, no "지금 바로!", no English placeholders (`Sign in with`, `Agree to all`).
- Provider labels are **exact**: `카카오 로그인`, `네이버 로그인`, `Apple로 로그인` (no space).

---

## 8. Component CSS (copy-paste core)

```css
:root {
  --sa-kakao:#FEE500; --sa-kakao-ink:#191919;
  --sa-naver:#03A94D; --sa-naver-ink:#FFFFFF; --sa-naver-brand:#03C75A;
  --sa-apple:#000000; --sa-apple-ink:#FFFFFF;
  --sa-primary:#2F6BFF; --sa-primary-press:#1F55E0; --sa-primary-ink:#1B4FD8; --sa-primary-soft:#EAF0FF;
  --sa-ink-900:#191F28; --sa-ink-700:#4E5968; --sa-ink-600:#6B7684; --sa-ink-500:#8B95A1; --sa-ink-400:#B0B8C1;
  --sa-line:#E5E8EB; --sa-line-soft:#F0F2F5; --sa-line-strong:#8B95A1;
  --sa-surface:#FFFFFF; --sa-surface-2:#F2F4F6; --sa-disabled-bg:#E5E8EB; --sa-tooltip:#191919;
  --sa-scrim:rgba(17,24,39,.55);
  --sa-font:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;
  --sa-font-system:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard Variable",Pretendard,sans-serif;
}
* { box-sizing: border-box; }
body { font-family: var(--sa-font); word-break: keep-all; overflow-wrap: anywhere;
       font-variant-numeric: tabular-nums; letter-spacing: -0.01em; color: var(--sa-ink-900);
       -webkit-font-smoothing: antialiased; }

/* provider buttons — one height, provider-owned fill / radius / label */
.sns-btn { width:100%; height:52px; padding:0 16px; border:0; display:flex; align-items:center;
           justify-content:center; white-space:nowrap; letter-spacing:-0.01em; }
.sns-btn .sym { flex:none; }
.sns-kakao { background:var(--sa-kakao); color:var(--sa-kakao-ink); border-radius:12px; gap:7px;
             font-size:17px; line-height:24px; font-weight:600; }
.sns-kakao .sym { width:24px; height:24px; }
.sns-naver { background:var(--sa-naver); color:var(--sa-naver-ink); border-radius:8px; gap:8px;
             font-size:16.5px; line-height:22px; font-weight:600; }
.sns-naver .sym { width:17px; height:17px; }
.sns-apple { background:var(--sa-apple); color:var(--sa-apple-ink); border-radius:12px; gap:8px;
             font-family:var(--sa-font-system); font-size:17px; line-height:24px; font-weight:600; }
.sns-apple .sym { width:17px; height:20px; }
/* Latin title ("Sign in with Apple"): font-size: 43% of button height → 22px at 52px */

/* 최근 로그인 speech bubble */
.sns-wrap { position:relative; }
.recent { position:absolute; left:50%; top:-34px; transform:translateX(-50%);
  height:24px; padding:0 9px; display:inline-flex; align-items:center; white-space:nowrap;
  background:var(--sa-tooltip); color:#fff; border-radius:8px; font-size:12px; line-height:16px; font-weight:700; }
.recent::after { content:""; position:absolute; left:50%; bottom:-4px; width:9px; height:9px;
  background:var(--sa-tooltip); border-radius:2px; transform:translateX(-50%) rotate(45deg); }

/* consent sheet */
.scrim { position:absolute; inset:0; background:var(--sa-scrim); }
.sheet { position:absolute; left:0; right:0; bottom:0; background:#fff;
  border-radius:24px 24px 0 0; padding:10px 20px 18px; box-shadow:0 -10px 32px rgba(17,24,39,.18); }
.grab { display:block; width:40px; height:4px; border-radius:9999px; background:#D1D6DB; margin:0 auto; }
.sheet h2 { margin-top:16px; font-size:22px; line-height:30px; font-weight:800; letter-spacing:-0.03em; }
.agree-item { min-height:44px; display:flex; align-items:center; gap:8px; }
.cb { flex:none; width:22px; height:22px; border-radius:6px; border:1.5px solid var(--sa-line-strong);
      background:#fff; display:grid; place-items:center; color:transparent; }
.cb.lg { width:24px; height:24px; border-radius:7px; }
.cb.on, .cb.mixed { background:var(--sa-primary); border-color:var(--sa-primary); color:#fff; }
.tag { font-style:normal; font-size:13.5px; line-height:20px; font-weight:700; }
.tag.req { color:var(--sa-primary-ink); } .tag.opt { color:var(--sa-ink-600); }
.cta { width:100%; height:56px; border:0; border-radius:16px; background:var(--sa-primary); color:#fff;
       font-size:17px; line-height:24px; font-weight:700; }
.cta[disabled] { background:var(--sa-disabled-bg); color:var(--sa-ink-400); }
```

### 8.1 Provider symbols (inline SVG, official silhouettes)

```html
<!-- Kakao speech bubble (#000000 on #FEE500) -->
<svg class="sym" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.6c-5.52 0-10 3.47-10 7.75 0 2.86 1.86 5.36 4.66 6.8-.18 1.5-.72 3.2-1.5 4.35-.26.37.09.85.5.66 2.1-1 4.06-2.28 5.26-3.3.35.03.71.04 1.08.04 5.52 0 10-3.47 10-7.75S17.52 2.6 12 2.6Z"/></svg>

<!-- Naver N mark (white on #03A94D — 17px box, 16px minimum) -->
<svg class="sym" viewBox="0 0 100 100" fill="currentColor" aria-hidden="true"><path d="M0 100V0h27l46 59V0h27v100H73L27 41v59z"/></svg>

<!-- Apple  mark: use Apple's official artwork (SF Symbol applelogo or Apple Design Resources SVG);
     never redraw it. Size the box 17×20 at a 52px button (ink ≈ 14×17px). -->
```

### 8.2 Tailwind / Shadcn mapping

| Pattern | Tailwind | Note |
|---|---|---|
| Kakao button | `h-[52px] w-full rounded-[12px] bg-[#FEE500] text-[#191919] text-[17px] font-semibold gap-[7px]` | radius fixed 12px |
| Naver button | `h-[52px] w-full rounded-[8px] bg-[#03A94D] text-white text-[16.5px] font-semibold gap-2` | **not** `#03C75A` |
| Apple button | `h-[52px] w-full rounded-[12px] bg-black text-white text-[17px] font-semibold gap-2` | system font stack; Latin `text-[22px]` (43%) |
| Recent bubble | `absolute -top-[34px] left-1/2 -translate-x-1/2 h-6 px-[9px] rounded-lg bg-[#191919] text-white text-xs font-bold` + rotated 9px square tail | one per screen |
| Scrim | `absolute inset-0 bg-[rgba(17,24,39,0.55)]` | |
| Bottom sheet | `absolute inset-x-0 bottom-0 rounded-t-3xl bg-white px-5 pt-2.5 pb-[18px]` | grabber `h-1 w-10 rounded-full bg-[#D1D6DB]` |
| Checklist row | `min-h-11 flex items-center gap-2` | 44px touch |
| Checkbox | `size-[22px] rounded-md border-[1.5px] border-[#8B95A1] data-[state=checked]:bg-[#2F6BFF] data-[state=checked]:border-[#2F6BFF]` | mixed = blue minus |
| CTA | `h-14 w-full rounded-2xl bg-[#2F6BFF] text-white text-[17px] font-bold disabled:bg-[#E5E8EB] disabled:text-[#B0B8C1]` | 56px, r16 |
| Korean breaks | `break-keep` on body | keep-all |

---

## 9. Starter HTML skeleton (mobile login → consent sheet)

```html
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
  <style>/* tokens + components from §8 */ body{margin:0;background:#fff}</style>
</head>
<body>
  <main class="login">
    <div class="brand"><span class="brand-mark">M</span><h1>모아</h1><p>흩어진 기록을 한곳에 모아요</p></div>

    <div class="sns-stack">
      <div class="sns-wrap">
        <span class="recent" role="note">최근 로그인</span>
        <button class="sns-btn sns-kakao" type="button"><svg class="sym" viewBox="0 0 24 24" fill="currentColor">…</svg>카카오 로그인</button>
      </div>
      <button class="sns-btn sns-naver" type="button"><svg class="sym" viewBox="0 0 100 100" fill="currentColor">…</svg>네이버 로그인</button>
      <button class="sns-btn sns-apple" type="button"><svg class="sym" viewBox="0 0 24 24" fill="currentColor">…</svg>Apple로 로그인</button>
    </div>

    <div class="or">또는</div>
    <button class="outline-btn" type="button">이메일로 로그인</button>
    <p class="legal">계속 진행하면 모아의 <u>이용약관</u> 및 <u>개인정보 처리방침</u>에 동의하게 됩니다.</p>
  </main>

  <!-- consent bottom sheet (shown after a provider button opens the signup/consent step) -->
  <div class="scrim" hidden></div>
  <section class="sheet" role="dialog" aria-modal="true" aria-labelledby="consent-title" hidden>
    <span class="grab" aria-hidden="true"></span>
    <h2 id="consent-title">모아를 시작하려면<br />동의가 필요해요</h2>
    <p>필수 항목에 동의하면 바로 시작할 수 있어요</p>

    <label class="agree-all"><input type="checkbox" class="cb lg" data-all /><span><b>전체 동의</b><small>필수·선택 항목에 모두 동의합니다</small></span></label>
    <ul>
      <li class="agree-item"><input type="checkbox" class="cb" required /><em class="tag req">[필수]</em><span>만 14세 이상입니다</span></li>
      <li class="agree-item"><input type="checkbox" class="cb" required /><em class="tag req">[필수]</em><span>서비스 이용약관 동의</span><a class="chev" href="/terms/service" aria-label="서비스 이용약관 보기">›</a></li>
      <li class="agree-item"><input type="checkbox" class="cb" required /><em class="tag req">[필수]</em><span>개인정보 수집·이용 동의</span><a class="chev" href="/terms/privacy" aria-label="개인정보 수집·이용 동의 보기">›</a></li>
      <li class="agree-item"><input type="checkbox" class="cb" /><em class="tag opt">[선택]</em><span>마케팅 정보 수신 동의</span><a class="chev" href="/terms/marketing" aria-label="마케팅 정보 수신 동의 보기">›</a></li>
      <li class="agree-item"><input type="checkbox" class="cb" /><em class="tag opt">[선택]</em><span>위치기반서비스 이용약관 동의</span><a class="chev" href="/terms/location" aria-label="위치기반서비스 이용약관 보기">›</a></li>
    </ul>
    <button class="cta" type="button" disabled>동의하고 계속하기</button>
    <p class="helper">필수 항목 3개에 동의해 주세요</p>
  </section>
</body>
</html>
```

State logic (vanilla JS): on any checkbox change compute `requiredDone = rows[required].every(checked)`,
`allDone = rows.every(checked)`, `some = rows.some(checked)`; set the all-box `checked = allDone`,
`indeterminate = some && !allDone` (the blue `−`); enable the CTA only when `requiredDone`; swap
the helper text accordingly. The provider button saves `{provider}` to local storage on successful
login so the `최근 로그인` bubble appears next time.

---

## 10. Validation checklist (run before delivering)

- [ ] **Kakao button**: `#FEE500` fill, `#191919` label, `#000000` symbol, **12px radius**, 52px
      tall, label 17px/600, symbol ≈24px, gap ≈7px; text is `카카오 로그인` or `로그인`.
- [ ] **Naver button**: fill is **`#03A94D`** (not `#03C75A`), white N ≥ 16px (17px at 52px),
      white label smaller than the N, gap 8px, radius 8px, all provider buttons same height.
- [ ] **Apple button**: `#000000` fill, white logo (≈14×17px ink) and white title **`Apple로 로그인`**
      (no space), label optically 17px (Latin title 43% of height = 22px), radius matches UI, same
      size/prominence as the other providers, visible without scrolling.
- [ ] **Recent-login bubble**: dark `#191919` pill with tail, text `최근 로그인`, positioned above
      the last-used provider only, with ≥ 30px headroom; hidden on first visit.
- [ ] **Stack rhythm**: equal width (342px mobile / 376px desktop) and height (52 / 50), 10px gap,
      24px side margins on a 390px screen, no horizontal scroll (`scrollWidth <= 390`).
- [ ] **Consent sheet**: radius 24px top, grabber 40×4, title 22/800, sub 14.5, `전체 동의` row
      56px with 24px checkbox, divider, rows **≥ 44px** tall with 22px checkbox + `[필수]`
      `#1B4FD8` / `[선택]` `#6B7684` + `>` chevron (no chevron on non-document rows).
- [ ] **Consent logic**: optional unchecked by default; `전체 동의` toggles all; partial → blue
      minus (mixed); CTA disabled until every required row is checked and the helper names the
      count; optional rows never block; CTA 56px r16 `#2F6BFF`.
- [ ] **Contrast**: `#191919` on `#FEE500` 13.75:1, white on `#2F6BFF` 4.5:1, white on `#000000`
      21:1, `#1B4FD8` on white 6.65:1; `#6B7684` (not `#8B95A1`) for small grey text on white;
      `#8B95A1` only for UI boundaries/large glyphs; no off-palette greys; `#03A94D`
      white-label 3.09:1 only on the official Naver button.
- [ ] **Typography**: Pretendard loaded (`document.fonts.check('700 17px "Pretendard Variable"')`),
      `word-break: keep-all`, `tabular-nums`, tracking -0.01em / -0.03em titles, 해요체 copy, no
      English placeholders.
- [ ] **States**: pressed CTA `#1F55E0`, disabled `#E5E8EB`/`#B0B8C1`, focus-visible ring 3px
      `rgba(47,107,255,.35)` on buttons/checkboxes/links, `aria-modal` + labelled dialog,
      checkbox inputs are real `input[type=checkbox]` with `aria-describedby` for the helper.
- [ ] **Desktop**: 440px modal r24, 50px buttons, dimmed page inert behind scrim, ESC/✕ closes;
      modal becomes a bottom sheet or page below 768px.
- [ ] **Honesty**: service name `모아(Moa)` and all copy are fictional; no downloaded brand
      artwork is redistributed except the provider marks as required by their button guides; the
      page notes it is an independent interpretation.

---

## 11. Do's and Don'ts

**Do**

- Rebuild each provider button from its official spec table (§2.0) and keep the whole stack at one
  height/width/gap.
- Use `#03A94D` for the Naver login button and `#03C75A` only for non-login Naver-brand UI.
- Keep Kakao's radius at 12px, label `#191919`, and the bubble symbol unmodified.
- Write `Apple로 로그인` with no space; size Hangul optically (17px @ 52) and Latin at 43%.
- Put `최근 로그인` above exactly one button and remember the provider in local storage.
- Build the consent sheet from a `전체 동의` toggle, 44px rows with `[필수]`/`[선택]` tags, `>`
  chevrons to the documents, and a 56px bottom CTA that explains the remaining required count.
- Leave optional consent unchecked, and let optional choices never block the CTA.
- Keep the CTA label explicit: `동의하고 계속하기` (and `이메일로 로그인` for the secondary path).

**Don't**

- Don't "brand-match" a provider button: no recolouring Kakao (brown/grey/white), no Naver
  `#03C75A`, no tinted Apple button, no custom Apple logo drawing.
- Don't use white text on `#FEE500` or dark text on the Naver green; don't add shadows or
  gradients to provider buttons.
- Don't shrink Apple or Naver below the other sign-in buttons or hide Apple below the fold.
- Don't stretch a provider button into a different height than its siblings; don't stack more than
  one `최근 로그인` bubble.
- Don't put required marketing/location consent in the required group; don't pre-check optional
  items; don't bundle required-only agreement into a silent button without the checklist when the
  user expects `전체 동의`.
- Don't make checklist rows shorter than 44px, hide the chevron behind a long-press, or use colour
  alone for checked/mixed states (always pair with a tick / minus).
- Don't leave the CTA enabled before required rows are checked, or disabled without a reason line.
- Don't use English labels (`Sign in with`, `Agree to all`, `Continue`), `Apple 로그인`, or
  `네이버 계정 로그인` in Korean UI.

---

## 12. Output contract

```text
auth/
├── login.html            ← mobile login screen (provider stack, tooltip, email link, legal)
├── consent-sheet.html    ← terms-consent bottom sheet with state logic (optional separate file)
├── login-modal.html      ← desktop 440px modal variant (optional)
├── login.png             ← 2× capture(s) — mobile 390 and desktop 1280
└── notes.md              ← provider label strings, terms list, storage key for recent login
```

Report back with: screens built (mobile/desktop), provider tokens used (fill/ink/radius/label),
tooltip behaviour, consent state logic (required/optional/mixed), contrast pairs, and file paths.

---

## 13. Reference & verification (official guides read 2026-12-20)

Raw evidence lives in `scratch/social_auth_refs/` and the side-by-side sheet is
`scratch/social_auth_compare.png`.

| Official source (what was read) | Measured / specified fact | Common wrong habit fixed in v1.8 |
|---|---|---|
| Kakao Login 디자인 가이드 + 표준 이미지 (`login_button_standard_ko.png` 434×140) | Container `#FEE500`, radius **12px fixed**, symbol `#000000`, label `#191919`/85% black, label 30pt on 90px (33%), symbol ink 38.6% of height, symbol-left or centred | Using a different yellow or radius (~16px), white label, resized symbol |
| Kakao Sync 디자인 가이드 + 컴포넌트/컨테이너 가이드 | Label `#191919`, symbol 90% black, "Fix 12px", `카카오로 시작하기` for sync | Mixing login & sync copy, changing symbol to CI |
| 네이버 로그인 버튼 사용 가이드 + `NAVER_login_KR.zip` (H48/H56, center/wide/icon) | Designated **`#03A94D`**; white logo + white label; N ≥ 16px (18px icon); 8px gap; radius 8px; wide layout logo inset 20px; N 18/16dp (wide/center H48) · 20/18dp (wide/center H56) | Using brand `#03C75A` for the login button, N too small, white variant next to coloured buttons |
| Apple HIG — Sign in with Apple + `appleid.cdn-apple.com/appleid/button` (320×52) | Black `#000000` on light bg; white/outline variants; title **`Apple로 로그인`**; title 43% of height (Latin 22px@52); logo ink 14×17; logo–title gap 9px; min 140×30pt, margin ≥ 1/10 height | `Apple 로그인` (space) → App Store rejection; Apple button smaller than others; redrawn logo; Korean title blown up at 22px |
| TDS Mobile `AgreementV4` 공식 문서 프리뷰 (실제 렌더 캡처) | `[필수]` blue, `[선택]` grey, check-mark checkboxes, `안심` badge, chevrons, 22/700 sheet titles | Tags in black, checkbox-only colour change |
| TDS Mobile `useBottomSheet` 공식 프리뷰 (열린 시트 캡처) | White sheet, top radius ~24, 8px side inset, 40×4 grabber, 22/700 title, 16/500 body, 56px r16 buttons, weak blue `취소` + fill blue `확인`, 8px gap | Sharp-corner sheet, no grabber, 48px buttons, 2-col mini buttons |
| 실제 토스뱅크 외화통장 약관 화면 (2025-06, 브런치 캡처) | Title + explanation, separate 필수/선택 controls, group captions, `[필수] 약관명` + `>` rows, sub-bullets under optional, fixed blue `다음` CTA disabled when incomplete | One long checkbox wall without `전체 동의`, optional pre-checked, no reason for disabled CTA |
| 11번가 로그인 개편 (2023, 십일번가 디자인 브런치) | SNS login with a `최근로그인` speech bubble over the last-used icon; close ✕ top-right; centred logo | No recent-login memory; bubble on every button |
| 11번가 모바일/PC 로그인 캡처 (`b11_08.png`) | Icon-only circular SNS buttons + bubble; PC login modal centred | Icon-only layout used at full width on mobile when the product needs text buttons |

Rule of thumb when extending this skill: before changing a provider button, open the provider's
official guide again (§13 links) and measure the new asset — provider identity beats visual taste;
before changing the consent sheet, check that the 44px row, `[필수]`/`[선택]` distinction and the
disabled-to-active CTA logic still hold.
