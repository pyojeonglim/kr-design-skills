---
name: Seongsu Pop Landing
slug: seongsu-pop-landing
version: "1.0"
category: landing-page
description: "An editorial pop-up and creator-studio landing system: warm paper off-white canvas, oversized black display type, a disciplined 12-column grid, hairline rules instead of shadows, and a mobile sticky CTA for visit, RSVP, or reservation."
license: MIT
colors:
  paper: "#FAF7F0"
  paper-deep: "#F1ECE1"
  card: "#FFFFFF"
  ink: "#171512"
  ink-2: "#4A453C"
  muted: "#7D766A"
  hairline: "#E2DBCE"
  hairline-strong: "#C9C0AE"
  accent: "#C4502A"
  accent-soft: "#F6E3D8"
  olive: "#3F4A32"
  success: "#2F7D4F"

typography:
  font-display: "Gmarket Sans, Pretendard Variable, Pretendard, -apple-system, Apple SD Gothic Neo, Noto Sans KR, sans-serif"
  font-body: "Pretendard Variable, Pretendard, -apple-system, BlinkMacSystemFont, Apple SD Gothic Neo, Noto Sans KR, Malgun Gothic, sans-serif"
  font-serif: "Noto Serif KR, Nanum Myeongjo, Georgia, serif"
  font-mono: "JetBrains Mono, IBM Plex Mono, ui-monospace, monospace"
  hero:
    mobile: "clamp(44px, 12vw, 56px)"
    desktop: "clamp(72px, 8vw, 112px)"
    weight: 800
    lineHeight: 1.06
    tracking: -0.035em
  section:
    mobile: 32px
    desktop: 56px
    weight: 800
    lineHeight: 1.1
    tracking: -0.03em
  card-title:
    size: 22px
    lineHeight: 30px
    weight: 700
    tracking: -0.02em
  lead:
    mobile: 18px
    desktop: 22px
    lineHeight: 1.6
    weight: 500
  body:
    size: 16px
    lineHeight: 1.65
    weight: 400
  label:
    size: 13px
    lineHeight: 18px
    weight: 700
    tracking: 0.08em
    transform: uppercase
  caption:
    size: 13px
    lineHeight: 20px
    weight: 400

spacing:
  base: 8px
  "1": 8px
  "2": 16px
  "3": 24px
  "4": 32px
  "5": 48px
  "6": 64px
  "7": 96px
  "8": 128px
  gutter-mobile: 20px
  gutter-desktop: 32px
  section-mobile: 64px
  section-desktop: 120px

layout:
  max-width: 1200px
  columns: 12
  gap: 24px
  hero-split: "7 / 5"
  header-height: 64px
  sticky-cta-height: 56px

rounded:
  none: 0px
  sm: 6px
  md: 12px
  lg: 20px
  full: 9999px

motion:
  fast: 160ms
  base: 280ms
  reveal: 520ms
  easing: "cubic-bezier(0.22, 1, 0.36, 1)"
---

# Seongsu Pop Landing — DESIGN.md

> A drop-in landing page system for **pop-up stores, exhibitions, creator studios, launch
> events, and brand showcases** in Seongsu, Hongdae, Hannam, or anywhere with an editorial
> street-poster mood.
>
> Independent design system. Not affiliated with any specific venue or brand.

Coding agents should read this whole file before generating pages. The look is: **warm paper,
black display type, crisp editorial grid, almost no color, no shadows, and one sticky
"Visit / Reserve" button on mobile.**

---

## 1. Design Principles

1. **Poster energy, magazine structure.** A giant Korean display headline is the hero; the
   rest of the page is an orderly grid of facts (date, hours, venue, lineup, map).
2. **Paper, not glass.** Background is warm off-white paper (`#FAF7F0`) with dark ink. Depth
   comes from hairline rules and spacing — never drop shadows, glass blur, or neon.
3. **One accent, small area.** Persimmon (`#C4502A`) appears only on the primary CTA, one
   underline mark, and small labels. Never as a full-bleed background.
4. **Facts above the fold.** Date · time · venue must be visible in the first mobile viewport
   without scrolling past the hero.
5. **Thumb-close conversion.** Mobile shows a sticky bottom bar with `Visit / 길찾기` and
   `Reserve` after the hero scrolls out of view.
6. **Asymmetry is fine; chaos is not.** Hero uses a 7/5 or 8/4 split with real poster imagery
   or a typographic block. Everything else snaps to the 12-column grid.

---

## 2. Color

| Token | Hex | Use |
|---|---|---|
| `paper` | `#FAF7F0` | Page canvas |
| `paper-deep` | `#F1ECE1` | Alternating section band, image mat |
| `card` | `#FFFFFF` | Info cards, schedule rows |
| `ink` | `#171512` | Headlines, buttons, logo |
| `ink-2` | `#4A453C` | Body text |
| `muted` | `#7D766A` | Captions, labels, metadata |
| `hairline` | `#E2DBCE` | Section rules, card borders, table dividers |
| `hairline-strong` | `#C9C0AE` | Hover borders, emphasized tables |
| `accent` | `#C4502A` | Primary CTA, one highlight stroke, live "OPEN" dot |
| `accent-soft` | `#F6E3D8` | Tag background, hover wash |
| `olive` | `#3F4A32` | Optional secondary tag color (not a button) |
| `success` | `#2F7D4F` | "예약 가능" status text |

**Rules**

- Page is 85% `paper` + `ink` text. Accent coverage stays under 10% of any viewport.
- No pure white page background and no pure black `#000`; use the warm paper and warm ink.
- Avoid party-political red/blue pairings and saturated gradients. If a second color is
  needed for a badge, use `olive`.
- Buttons are `ink` with `paper` text by default; `accent` is reserved for the single most
  important money/RSVP action ("예약하기").

---

## 3. Typography

**Families**

- Display: `Gmarket Sans` → `Pretendard` (fallback). Bold, slightly wide Korean display face.
- Body: `Pretendard Variable` → `Pretendard` → system Korean sans.
- Optional editorial serif for one pull-quote: `Noto Serif KR` / `Nanum Myeongjo`.
- Mono for dates, times, and numbering: `JetBrains Mono`.

**Rules**

- `word-break: keep-all`, `text-wrap: balance` on all headlines, `letter-spacing: -0.03em`
  on display sizes.
- Hero (mobile → desktop): `clamp(44px, 12vw, 56px)` → `clamp(72px, 8vw, 112px)`, line-height
  1.06, weight 800. Max 3 lines on mobile, 2 lines on desktop.
- Section title: 32px mobile → 56px desktop, weight 800.
- Lead: 18px → 22px, weight 500, `ink-2`, max width 34em.
- Body: 16px, line-height 1.65, `ink-2`.
- Overline label: 13px, weight 700, tracking `0.08em`, uppercase for Latin (`POP-UP · 2026`).
- Dates and prices use tabular numerals: `12.20 SAT – 12.28 SUN`, `₩0`, `11:00 – 20:00`.
- Never use body text below 14px; never set Korean at weight 300.

---

## 4. Layout & Grid

- **Container:** max-width 1200px; margin auto; padding 20px mobile / 32px desktop.
- **Grid:** 12 columns, 24px gap. Mobile collapses to a single column (or 2-col for small cards).
- **Header:** 64px, transparent over the hero then `paper` with a 1px bottom hairline on scroll.
  Left: wordmark. Right: anchor links (`소개`, `라인업`, `오시는 길`) + small `예약`.
  Mobile: wordmark + one menu button; no hamburger mega-menu needed.
- **Hero:** 100svh max, min 640px. 7 columns for headline + lead + CTA; 5 columns for one
  poster image (4:5) or a stacked typographic block. Eyebrow line shows dates and venue.
- **Info bar:** directly under the hero — three cells in a row with hairline separators:
  `DATE`, `HOURS`, `VENUE`. On mobile it stacks into three compact rows.
- **Section rhythm:** 64px mobile / 120px desktop vertical padding. Each section starts with a
  13px overline label and a section title; a 1px `hairline` rule spans the container.
- **Alternate bands:** use `paper-deep` for the program/lineup section to create rhythm
  without shadows.
- **Mobile sticky CTA:** fixed bottom, height 56px + safe area, full-width split: left ghost
  button `길찾기` (ink border), right solid `예약하기` (accent). Appears after the hero is
  scrolled past (~70vh) and hides while the footer form is visible.

---

## 5. Components

### 5.1 Hero

```text
┌──────────────────────────────────────────────────────────┐
│ WORDMARK                       소개  라인업  오시는 길   │
│                                                          │
│ POP-UP · SEONGSU          ┌────────────────────┐         │
│                           │                    │         │
│ 성수 골목               │   포스터 이미지      │         │
│ 3일간의 팝업            │   (4:5, radius 20)  │         │
│                           │                    │         │
│ 12.20 SAT – 12.22 MON     └────────────────────┘         │
│ 11:00 – 20:00 · 성수 연무장길                            │
│ [ 예약하기 ]   [ 오시는 길 → ]                           │
└──────────────────────────────────────────────────────────┘
```

- Eyebrow: 13px/700 tracking 0.08em, `accent` text with a 8px dot.
- Headline: display scale, `ink`, max 2–3 lines.
- CTA: primary 48px height, radius 999px, `ink` background, `paper` text, 16px/600.
  Secondary is a text link with an arrow, underline on hover.

### 5.2 Info bar

- Three equal cells, `border-top` and `border-bottom: 1px solid hairline`.
- Each cell: 13px label in `muted` + 16px/600 value in `ink`. No icons needed; if used,
  20px line icons in `ink-2`.
- Values: `2026. 12. 20. SAT – 12. 22. MON` · `11:00 – 20:00` · `서울 성동구 연무장길 00`.

### 5.3 Program / Lineup cards

- 3-column grid desktop, 1 column mobile (or horizontal scroll with snap, peeking 12%).
- Card: `card` background, 1px `hairline`, radius 20px, padding 24px; no shadow.
- Content: mono time (`14:00`), 22px/700 title, one line of 15px `ink-2` description,
  1–2 small tags (`accent-soft` or `paper-deep`, 13px/600, radius 999px).
- Hover (desktop): border becomes `hairline-strong`, card translates `translateY(-2px)`,
  280ms ease-out. No scale-up or glow.

### 5.4 Schedule table

- Full-width table, header row 13px uppercase `muted` labels, body 16px `ink`.
- Row height 56px, 1px `hairline` dividers. Day column uses mono 600.
- On mobile, turn each row into a two-line block: day on top, time + event below.

### 5.5 Gallery / Poster strip

- Asymmetric masonry-free grid: one 8-col feature + two 2-col thumbnails, 16px gap,
  all radius 16px. Images use `object-fit: cover`.
- Caption below in 13px `muted`; credits go in the footer, not on top of images.

### 5.6 Reservation / RSVP block

- Split layout: left 5 columns with section title + one-sentence instruction; right 7 columns
  with the form.
- Form fields: 48px height, transparent background with 1px `hairline` bottom border only,
  label as 13px overline above. Focus: bottom border 2px `ink`.
- Submit: full-width on mobile, 52px, radius 999px, `accent` background, `paper` text.
- After submit: inline confirmation card with 1px `hairline`, not a modal.

### 5.7 Footer

- `ink` background, `paper` text. Contains wordmark, venue address, transit directions
  (subway exit + walk minutes), opening hours, Instagram handle, and a small "문의" mail link.
- 2 rows max; no link farm, no sitemap columns.

### 5.8 Mobile sticky CTA

```html
<div class="sticky-cta" style="
  position:fixed; left:0; right:0; bottom:0; z-index:50;
  display:none; gap:8px; padding:10px 16px calc(10px + env(safe-area-inset-bottom));
  background:#FAF7F0; border-top:1px solid #E2DBCE;">
  <a href="#map" style="flex:0 0 32%; height:56px; display:grid; place-items:center;
     border:1.5px solid #171512; border-radius:999px; font-weight:600; color:#171512;
     text-decoration:none;">길찾기</a>
  <a href="#reserve" style="flex:1; height:56px; display:grid; place-items:center;
     background:#C4502A; border-radius:999px; font-weight:700; color:#FAF7F0;
     text-decoration:none;">예약하기</a>
</div>
```

Show only at `max-width: 767px` and after scrolling past the hero
(`IntersectionObserver` on the hero CTA).

---

## 6. Motion

- Entrance reveal: opacity 0 → 1, `translateY(16px)` → 0, 520ms `cubic-bezier(0.22,1,0.36,1)`,
  staggered 60ms for grid items. Once only, on scroll into view.
- Marquee ticker (optional): one infinite horizontal line of dates/venue at 30s linear speed;
  pause on hover and disable under `prefers-reduced-motion`.
- Hover states: 160–280ms, border color / underline / 2px translate only.
- No parallax, no scroll-jacking, no auto-playing carousel, no cursor followers.

---

## 7. Accessibility

- Text contrast: `ink` on `paper` ≥ 15:1; `muted` on `paper` ≈ 4.6:1 (ok for 13px+ labels,
  not for long body copy).
- All interactive elements ≥ 44×44px; focus ring `2px solid ink` with 2px offset.
- Sticky CTA must not cover the footer form or the final content (add bottom padding on body).
- Images: descriptive Korean `alt`; decorative images `alt=""`.
- Respect `prefers-reduced-motion: reduce` — disable marquee, reveal, and smooth scroll.

---

## 8. Content checklist (must appear on every landing)

- [ ] Event name, one-line promise (hero headline)
- [ ] Date (with weekday), hours, full venue address
- [ ] Transit: nearest subway station + exit + walking minutes; parking note
- [ ] One primary action: 예약 / RSVP / 방문하기 (sticky on mobile)
- [ ] Program, lineup, or product list (3–6 items)
- [ ] One or two real images with credits
- [ ] Instagram handle and inquiry contact

---

## 9. Do's and Don'ts

**Do**

- Let the Korean headline be the largest thing on screen.
- Use hairline rules and generous spacing to structure sections.
- Keep the hero factual — dates and venue visible without scrolling past it.
- Use the persimmon accent only on the main CTA and one small highlight.
- Make the mobile sticky CTA appear only after the hero.

**Don't**

- Don't use drop shadows, glassmorphism, gradient buttons, or neon.
- Don't use more than two typefaces (plus one optional mono/serif).
- Don't add a fake countdown timer, fake "OO명 남음" scarcity copy, or fake reviews.
- Don't put text over busy photos without a solid mat or scrim.
- Don't let the sticky bar cover the footer or form buttons.
- Don't use party-political red/blue or rainbow tag colors for lineup categories.
