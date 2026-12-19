---
name: editorial-card-news
description: "Generate crisp, non-generic 4:5 Korean Instagram/social card-news sets (1080x1350) with high-contrast editorial typography, a neutral palette that avoids party-political red/blue, one message per slide, and checklist or table layouts. Use when asked to make card news, carousel slides, or social info cards in Korean."
license: MIT
---

# Editorial Card News (4:5 Korean Social Cards)

A design-engineering skill for producing **card-news carousels** that look like a sharp
independent magazine — not a generic AI gradient poster. Every set follows the
**one-message-per-slide** rule and uses structure (checklist, table, numbered points) so the
content stays readable at phone size and saves well.

Output format: **1080 × 1350 px (4:5)** per slide, **5–8 slides** per set, delivered as
ready-to-post PNGs plus the slide spec (copy + layout) so the user can edit.

---

## 1. When to use

- Instagram / Threads / LinkedIn carousel posts in Korean (or bilingual).
- Turning a list of facts (events, free programs, tools, tips, comparison) into a swipeable set.
- Making a "카드뉴스" where the copy must stay factual and scannable.

Do **not** use this skill for photo-only mood boards or for political commentary.

---

## 2. Hard rules (never break)

1. **One message per slide.** One headline + at most one supporting line or 3 bullets.
   If a slide needs two headlines, split it into two slides.
2. **4:5 portrait, 1080 × 1350 px.** Keep 88px side margins and 96px top/bottom margins.
   Keep the top 160px calm (profile-grid crop safe area).
3. **High-contrast typography.** Headline weight 700–800; body weight 400–500.
   Body text is never below **30px**; captions/sources never below **24px**.
4. **Neutral editorial palette.** Default is warm paper + ink + one restrained accent.
   Never use party-political red/blue (`#E61E2B`, `#004EA2`, `#0B4DA2`) as large fills,
   and never stage a "red side vs blue side" comparison. See §4.
5. **Structure over paragraphs.** Use numbered points, checklists, or a two-column table.
   No slide may contain a paragraph longer than two lines.
6. **Fact and source stay attached.** Put the source or date in a 24px footer line on every
   factual slide. Never invent statistics or quotes.
7. **Korean readability.** `word-break: keep-all`, `text-wrap: balance` on headlines,
   line-height 1.15–1.25 for headlines and 1.5 for body, no orphan syllables at line end.

---

## 3. Slide anatomy

```text
┌──────────────────────────────────┐  ← 1080 × 1350
│  [kicker 34px]                   │  ← category · date (e.g. 무료 AI 교육 · 12월)
│                                  │
│  HEADLINE                        │  ← 96–120px, 700–800, 1.15 line-height
│  second line only if needed      │     max 2 lines, ~14 chars per line
│                                  │
│  deck / supporting line          │  ← 40–44px, 1 sentence
│                                  │
│  ┌ body block ────────────────┐  │  ← checklist / table / 3 bullets
│  │ ① item                    │  │     38–42px, row gap 20px
│  │ ② item                    │  │
│  └───────────────────────────┘  │
│                                  │
│  source · @handle     03 / 07    │  ← 24px, muted, bottom-aligned
└──────────────────────────────────┘
```

**Type scale (1080 × 1350 canvas)**

| Role | Size / Line | Weight | Notes |
|---|---|---|---|
| Cover headline | 112 / 128 | 800 | Max 2 lines |
| Slide headline | 88 / 104 | 700 | Max 2 lines, ≤ 28 chars total |
| Deck | 42 / 60 | 500 | One sentence, ≤ 34 chars |
| Bullet / table cell | 38 / 54 | 500 | ≤ 20 chars per bullet |
| Stat number | 140 / 140 | 800 | `tabular-nums`, max 2 per slide |
| Kicker | 34 / 40 | 600 | Tracking 0.02em, uppercase for Latin |
| Footer / source | 24 / 32 | 400 | Muted color; page number right-aligned |

**Fonts:** `Pretendard` (or `SUIT`) for everything; optional `Noto Serif KR` / `Nanum Myeongjo`
for one editorial pull-quote only. Never mix more than two families.

---

## 4. Palette — neutral editorial (no political red/blue)

Choose **one** base pair and **one** accent per set.

| Token | Hex | Use |
|---|---|---|
| `paper` | `#F5F2EA` | Default background (warm off-white) |
| `paper-alt` | `#EBE6DA` | Section blocks, table header |
| `card` | `#FFFFFF` | Content cards on paper |
| `ink` | `#141414` | Headlines, key numbers |
| `ink-2` | `#45443F` | Body copy |
| `muted` | `#7C786E` | Footer, source, page number |
| `hairline` | `#D8D2C4` | Rules, table borders |
| `accent-teal` | `#0E6B63` | Default accent — checkmarks, underline, stat highlight |
| `accent-olive` | `#4A5D3A` | Alternative calm accent |
| `accent-amber` | `#B86E12` | Alternative warm accent |
| `accent-plum` | `#63496B` | Alternative editorial accent |

**Dark variant:** `#151515` background, `#F5F2EA` ink, `#A9A498` muted, same accent.

**Forbidden:** red-vs-blue pairing; saturated gradients; pure `#FF0000` / `#0000FF`; neon glow;
"AI purple" (`#7C3AED`) gradient headers. Accents are used on ≤ 10% of the slide area —
a rule, a check, one number — never as a full-bleed background with white text.

---

## 5. Layout archetypes

Pick one archetype per slide; vary them across the set (do not repeat the same one twice in a row).

1. **Cover** — kicker, 2-line headline, one-line deck, big page title, small `@handle`.
   Optional: one large number or one thin rule. No stock photo collage.
2. **Single Point** — one bold statement centered in the upper 60%, one supporting line,
   generous empty space. Use for the key takeaway.
3. **Number** — one hero stat (140px) + label + one sentence context. Maximum two stats.
4. **Checklist** — title + 3–5 rows with `✓` in the accent color; each row is one line.
   Best for "자격 / 준비물 / 꿀팁".
5. **Table / Compare** — two-column table (항목 | 내용) or A/B columns. Use `paper-alt`
   header row, 1px `hairline` rules, no zebra striping. Both columns share the same neutral
   color; differentiate by labels, not red/blue.
6. **Steps / Timeline** — 3–4 numbered steps with a 2px vertical hairline and circled numbers.
7. **Source / CTA** — one-line takeaway, source list (2–3 lines), "저장해 두세요" + handle.

---

## 6. Korean copy rules

- **Headline = conclusion first, noun phrase.** Good: `성수 팝업 3곳, 이번 주말 무료`.
  Avoid questions (`~일까?`) and clickbait (`충격`, `역대급`, `난리`) unless quoting a source.
- **Numbers beat adjectives.** Prefer `3곳`, `12월 20일까지`, `0원` over "많은", "곧", "무료 혜택".
- **Headline ≤ 2 lines, ≤ 14 Korean characters per line** (excluding spaces). If longer, cut.
- **Bullets ≤ 20 characters**, start with a noun or verb stem, no trailing period.
- **One set = one promise.** The cover and the last slide must state the same promise.
- **CTA is gentle:** `저장해 두고 주말에 보세요`, `신청 링크는 프로필에`.
- Keep English product names as-is (`ChatGPT`, `Claude`, `Figma`); do not transliterate.

---

## 7. Image rules

- Default: **type-only** slides. Typography and structure carry the design.
- If a photo is required, use a real, credited photo (source in footer) in a single
  full-bleed or 4:3 block; apply a subtle 8% warm overlay for text contrast.
- No AI-generated human faces, no fake brand logos, no fake UI screenshots.
- Icons: 1.5–2px stroke line icons only, one style per set, in `ink-2` or accent.

---

## 8. Output contract (return this to the user)

For each set, return:

1. **`slides/slide-01.png … slide-0N.png`** — 1080 × 1350, sRGB, PNG.
2. **`slides/spec.md`** — per-slide: archetype, kicker, headline (with line breaks),
   body/bullets, footer/source, accent used.
3. **Caption + first comment** as two separate copyable blocks (Instagram caption,
   hashtags, and first comment with source links), per the requester's platform.

---

## 9. Starter HTML template

```html
<div class="slide" style="
  width:1080px; height:1350px; box-sizing:border-box;
  padding:96px 88px; background:#F5F2EA; color:#141414;
  font-family:'Pretendard Variable',Pretendard,'Noto Sans KR',sans-serif;
  word-break:keep-all; display:flex; flex-direction:column;">
  <div style="font-size:34px; font-weight:600; letter-spacing:.02em; color:#7C786E;">
    무료 AI 교육 · 12월
  </div>
  <h1 style="margin:48px 0 0; font-size:112px; line-height:128px; font-weight:800;
             letter-spacing:-0.03em; text-wrap:balance;">
    성수 팝업 3곳<br>이번 주말 무료
  </h1>
  <p style="margin:32px 0 0; font-size:42px; line-height:60px; font-weight:500; color:#45443F;">
    줄 서지 않는 시간대까지 정리했어요.
  </p>
  <ul style="margin:56px 0 0; padding:0; list-style:none; font-size:38px; line-height:54px;
             font-weight:500; display:grid; gap:20px;">
    <li>✓ ① 토요일 11시 이전 입장</li>
    <li>✓ ② 현장 굿즈는 1인 1개</li>
    <li>✓ ③ 성수역 3번 출구 도보 5분</li>
  </ul>
  <div style="margin-top:auto; display:flex; justify-content:space-between;
              font-size:24px; color:#7C786E;">
    <span>출처 · 주최 공식 계정</span><span>02 / 07</span>
  </div>
</div>
```

---

## 10. Pre-publish checklist

- [ ] Canvas is exactly 1080 × 1350, margins 88 / 96px respected.
- [ ] One message per slide; no slide has two headlines.
- [ ] Headline ≤ 2 lines, ~14 chars per line; body ≥ 30px; footer ≥ 24px.
- [ ] Palette is neutral; no party-political red/blue fills or red-vs-blue comparison.
- [ ] Accent covers ≤ 10% of any slide.
- [ ] Every factual slide shows its source/date in the footer.
- [ ] Slide numbers (`01 / 07`) present on all but the cover.
- [ ] Caption and first comment delivered separately; hashtags ≤ 10.
- [ ] Cover and final slide state the same promise.
