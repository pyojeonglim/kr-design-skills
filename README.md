**English** · [한국어](README.ko.md)

<h1 align="center">kr-design-skills</h1>

<p align="center">
  <strong>AI coding agents make Korean UI look like a 2021 purple-gradient template.<br />This repo makes them build it like a Korean product team.</strong><br />
  <sub>8 drop-in <code>DESIGN.md</code> systems &amp; AI design-engineering skills · verified 1:1 against official Korean guides · plus a zero-dependency Korean UI linter.</sub>
</p>

<p align="center">
  <a href="https://github.com/pyojeonglim/kr-design-skills/stargazers"><img src="https://img.shields.io/github/stars/pyojeonglim/kr-design-skills?style=flat&color=171512&label=Stars&logo=github&logoColor=white" alt="GitHub Stars" /></a>
  <img src="https://img.shields.io/badge/Skills-8-C4502A?style=flat" alt="Skills Count: 8" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-171512?style=flat" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/Compatible-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Cursor%20%C2%B7%20Antigravity%20%C2%B7%20Gemini%20CLI-3182F6?style=flat" alt="Compatible: Claude Code · Codex · Cursor · Antigravity · Gemini CLI" />
  <a href="commits/main"><img src="https://img.shields.io/github/last-commit/pyojeonglim/kr-design-skills?label=Last%20Update&style=flat&color=171512" alt="Last Update" /></a>
  <img src="https://img.shields.io/badge/kr__lint-5%20rules-0E6B63?style=flat" alt="kr_lint: 5 rules" />
</p>

Most AI design resources are written for Western SaaS aesthetics. Korean product UI and slides
have their own grammar: Pretendard-scale typography, `word-break: keep-all` Hangul line breaks,
`1,234,000원` tabular numerals, one-accent fintech calm, editorial card-news for Instagram,
proposal and IR decks built on a one-line conclusion action title and KPI boxes, Seongsu-style
pop-up pages that convert from a phone, Korean B2B SaaS dashboards whose tables and won columns
survive Korean text in a foreign admin template, Naver-style checkout and delivery-tracking
screens with a green point and fixed bottom CTA, and Korean social login and a terms-consent
bottom sheet verified 1:1 against the official Kakao · Naver · Apple guides.

**`kr-design-skills` is a small, opinionated starter pack of those design languages** — ready to
drop into a project so your coding agent builds Korean-feeling UI on the first try instead of a
generic purple-gradient template. Every demo in `examples/` also passes the bundled
`kr_lint.py` with **0 errors · 0 warnings**.

```sh
npx skills add pyojeonglim/kr-design-skills
```

```sh
python3 scripts/kr_lint.py examples/*.html   # 9 files · 0 errors · 0 warnings
```

One command installs every skill in this repo into your coding agent. Prefer copying files by
hand, or using Claude Code / Codex / Cursor / Antigravity / Gemini CLI directly?
See [Install options](#install-options-per-agent) below.

---

## Showcase — 8 skills at a glance

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/figma-to-kr-ui-demo.html"><img src="examples/figma-to-kr-ui.png" alt="figma-to-kr-ui preview: a dark Figma Inspector spec panel (Variables mapped to --kr-* tokens, Pretendard 700 24/32, position:absolute 14 → 0) pointing to a 390px Korean reservation-confirmed screen with 12월 20일 (일) 오후 2:00, 010-4821-7350, 24,000원 and a blue 54px CTA" width="100%" /></a><br />
      <strong><code>figma-to-kr-ui</code></strong> · <code>SKILL.md</code><br />
      Figma frame → production Korean UI code, with no <code>position:absolute</code>.<br />
      <a href="examples/figma-to-kr-ui-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/figma-to-kr-ui/SKILL.md">Skill Spec</a>
    </td>
    <td width="50%" valign="top">
      <a href="examples/toss-clean-ui-demo.html"><img src="examples/toss-clean-ui.png" alt="toss-clean-ui preview: a Toss-style spending screen on a #F2F4F6 canvas with shadowless white 24px cards, a 1,234,000원 amount, a slim capsule chart, an emoji category list and a flat 54px blue CTA" width="100%" /></a><br />
      <strong><code>toss-clean-ui</code></strong> · <code>DESIGN.md</code><br />
      Toss-grade fintech screen: cool-grey canvas, shadowless cards, tabular won amounts.<br />
      <a href="examples/toss-clean-ui-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/toss-clean-ui/DESIGN.md">Skill Spec</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/editorial-card-news-demo.html"><img src="examples/editorial-card-news.png" alt="editorial-card-news preview: a 1080×1350 Korean card-news slide on warm paper with teal checkmarks and one amber highlight" width="100%" /></a><br />
      <strong><code>editorial-card-news</code></strong> · <code>SKILL.md</code><br />
      1080×1350 Instagram card-news with one message per slide.<br />
      <a href="examples/editorial-card-news-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/editorial-card-news/SKILL.md">Skill Spec</a>
    </td>
    <td width="50%" valign="top">
      <a href="examples/seongsu-pop-landing-demo.html"><img src="examples/seongsu-pop-landing.png" alt="seongsu-pop-landing preview: a warm paper pop-up landing page with oversized black Korean display type, an ink poster and a hairline info bar" width="100%" /></a><br />
      <strong><code>seongsu-pop-landing</code></strong> · <code>DESIGN.md</code><br />
      Seongsu-style pop-up landing: warm paper, oversized Hangul display type, sticky mobile CTA.<br />
      <a href="examples/seongsu-pop-landing-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/seongsu-pop-landing/DESIGN.md">Skill Spec</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/kr-proposal-pptx-demo.html"><img src="examples/kr-proposal-pptx.png" alt="kr-proposal-pptx preview: three 16:9 Korean proposal slides — a navy cover with a summary card (99.2%, 6개월, 8주), an action-title callout bar with three strategy cards, and 36pt KPI boxes with a before/after table" width="100%" /></a><br />
      <strong><code>kr-proposal-pptx</code></strong> · <code>SKILL.md</code><br />
      16:9 Korean proposal deck: action titles, callout bars, KPI boxes and before/after tables.<br />
      <a href="examples/kr-proposal-pptx-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/kr-proposal-pptx/SKILL.md">Skill Spec</a>
    </td>
    <td width="50%" valign="top">
      <a href="examples/kr-saas-dashboard-demo.html"><img src="examples/kr-saas-dashboard.png" alt="kr-saas-dashboard preview: a 1440×900 Korean SaaS settlement dashboard with a 240px sidebar, four KPI cards (128,450,000원 total revenue, 1,248 settlements), a six-month stacked bar chart and a right-aligned won settlement table with status badges" width="100%" /></a><br />
      <strong><code>kr-saas-dashboard</code></strong> · <code>SKILL.md</code><br />
      Korean B2B admin &amp; settlement dashboard that survives Hangul + ₩ in any template.<br />
      <a href="examples/kr-saas-dashboard-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/kr-saas-dashboard/SKILL.md">Skill Spec</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/kr-checkout-ui-demo.html"><img src="examples/kr-checkout-ui.png" alt="kr-checkout-ui preview: three 390px mobile screens and a 1280px desktop checkout on #F5F6F8 with white 12px cards, #00DE5A CTAs with black labels, a G pay point box and a delivery timeline" width="100%" /></a><br />
      <strong><code>kr-checkout-ui</code></strong> · <code>SKILL.md</code><br />
      Naver-style 주문서 · 결제 · 주문 완료 · 배송조회, matched to real 2025–26 screens.<br />
      <a href="examples/kr-checkout-ui-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/kr-checkout-ui/SKILL.md">Skill Spec</a>
    </td>
    <td width="50%" valign="top">
      <a href="examples/kr-social-auth-demo.html"><img src="examples/kr-social-auth.png" alt="kr-social-auth preview: Korean social login and terms-consent bottom sheet — a Kakao #FEE500 r12 button (#191919 label), a Naver login #03A94D r8 button, an Apple #000000 button, a 최근 로그인 tooltip and a 44px consent checklist" width="100%" /></a><br />
      <strong><code>kr-social-auth</code></strong> · <code>DESIGN.md</code><br />
      Kakao · Naver · Apple login + terms bottom sheet, verified 1:1 against official guides.<br />
      <a href="examples/kr-social-auth-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/kr-social-auth/DESIGN.md">Skill Spec</a>
    </td>
  </tr>
</table>

<p align="center"><sub>All eight previews are rendered straight from the rules in their skill — one self-contained HTML file per demo in <a href="examples/">examples/</a>, with a browsable card grid in <a href="examples/index.html">examples/index.html</a>.</sub></p>

---

## Why `kr-design-skills`? — AI Slop vs K-UI Production

| What breaks | What a generic AI agent ships (AI Slop) | What `kr-design-skills` enforces (K-UI Production) | Where |
|---|---|---|---|
| **Hangul word breaks** | `word-break: break-all` or no rule → "결제하기" splits mid-word, 1-syllable orphan lines | `word-break: keep-all` + `overflow-wrap: anywhere`, Hangul line-height, `-0.02~-0.03em` tracking | `figma-to-kr-ui`, `kr-saas-dashboard`, all |
| **Ragged numbers** | Proportional digits; `1,234,000원` columns don't align; `₩` and `en-US` dates | `font-variant-numeric: tabular-nums`, right-aligned won columns, `1,234,000원`, `2026. 12. 20. 14:32`, `010-4821-7350` | `kr-saas-dashboard`, `toss-clean-ui`, `kr-checkout-ui` |
| **Western purple gradient** | `#7c3aed → #3b82f6` hero gradient, multi-layer colored glow, emoji-badge template | One-accent Korean palettes: Toss blue `#3182F6` on `#F2F4F6`, Naver green `#03C75A`, navy + emerald, paper + terracotta; no political red/blue | all 8 skills |
| **Wrong Kakao / Naver buttons** | Kakao `#FFE812` r4 with white text; Naver login in brand `#03C75A` or `#00DE5A` with white label | Kakao `#FEE500` · label `#191919` · r12; Naver login **designated `#03A94D`** · white label · r8; `#00DE5A` CTA with **black** label | `kr-social-auth`, `kr-checkout-ui` (+ `kr_lint` KR104) |
| **PPT walls of text** | Bullet-list slides, five-line paragraphs at 10pt, no conclusion in the title | 16:9 (1280×720) action title 24–28pt → key-message callout bar → 2/3-up comparison cards → 36–48pt KPI boxes → before/after table | `kr-proposal-pptx` |
| **Figma `position:absolute` soup** | Every layer becomes `position:absolute; left:137px; top:42px`, 3px off-grid spacing, no tokens | Auto Layout → Flex/Grid, 4/8px grid, Figma Variables → `--kr-*` CSS tokens, 390px WCAG AA checklist | `figma-to-kr-ui` |

Catch it in review? Too late. `python3 scripts/kr_lint.py` runs the 5 machine checks
(KR101–KR105) on any HTML file — exit code `1` on errors, `--json` for CI. See
[`kr_lint.py`](#kr_lintpy--the-korean-ui-linter).

---

## Included Skills & Design Systems

| Skill | Type | Best for | What you get | File |
|---|---|---|---|---|
| **`figma-to-kr-ui`** | `SKILL.md` | Turning Figma frames into Korean production UI code via Figma MCP / link / node JSON | Official Figma MCP, `cursor-talk-to-figma-mcp`, `figwright` inputs, Pretendard/Noto Sans KR/Spoqa CDN mapping, `keep-all` + `tabular-nums` + `-0.02~-0.03em` tracking, Figma Variables → `--kr-*` tokens, 4/8px grid, Auto Layout → Flex/Grid (no `position:absolute`), Korean money/date/phone/empty-state formatting, 390px WCAG AA checklist | [`SKILL.md`](skills/figma-to-kr-ui/SKILL.md) · [preview](examples/figma-to-kr-ui.png) |
| **`toss-clean-ui`** | `DESIGN.md` | Korean fintech apps, money & data screens, clean product UI | Cool-grey canvas (`#F2F4F6`), shadowless borderless white 24px cards, `1,234,000원` amounts, plain header icons, underline tabs, colorful emoji category symbols, slim capsule chart, 54px floating CTA, Pretendard 700/500 contrast, CSS tokens | [`DESIGN.md`](skills/toss-clean-ui/DESIGN.md) · [preview](examples/toss-clean-ui.png) |
| **`editorial-card-news`** | `SKILL.md` | Instagram / social carousels, 4:5 card-news, info slides | 1080×1350 output contract, one-message-per-slide rule, neutral editorial palette (no political red/blue), checklist & table layouts, Korean copy rules, starter HTML, pre-publish checklist | [`SKILL.md`](skills/editorial-card-news/SKILL.md) · [preview](examples/editorial-card-news.png) |
| **`seongsu-pop-landing`** | `DESIGN.md` | Pop-up stores, exhibitions, creator studios, launch pages | Warm paper off-white canvas, oversized black display type, 12-column editorial grid, hairline rules instead of shadows, mobile sticky CTA, program table & RSVP block, motion & a11y rules | [`DESIGN.md`](skills/seongsu-pop-landing/DESIGN.md) · [preview](examples/seongsu-pop-landing.png) |
| **`kr-proposal-pptx`** | `SKILL.md` | Korean corporate proposals, reports, startup IR pitch decks, seminar slides | 16:9 (1280×720 / 1920×1080) slide anatomy — 24–28pt conclusion action title → key-message callout bar → 2/3-up comparison cards & 36–48pt KPI number boxes → source & page footer, Pretendard + `keep-all` + `tabular-nums`, navy `#0F172A`/`#1E293B` + one emerald/cyan/indigo accent (no political red/blue), table & chart specs, HTML slide deck → Playwright PDF, `python-pptx` native `.pptx` generator helpers (Hangul `a:ea` font, table borders), pre-delivery checklist | [`SKILL.md`](skills/kr-proposal-pptx/SKILL.md) · [preview](examples/kr-proposal-pptx.png) |
| **`kr-saas-dashboard`** | `SKILL.md` | Korean B2B SaaS admin, 백오피스, 정산·매출 대시보드 — and fixing Korean text & ₩ columns in foreign Tailwind/Shadcn admin templates | Foreign-template breakage fixes (`keep-all`, `tabular-nums` right-aligned won columns, non-wrapping status badges, `table-layout: fixed` + `<colgroup>`), Slate neutral + semantic emerald/amber/indigo palette (no political red/blue), app shell (240px sidebar + 60px top bar), 4-up KPI cards with 전월 대비 delta badges, 정산·매출 추이 stacked chart + summary, Korean data table (checkbox, 사업자/서비스명 + 사업자등록번호, status badge, 12,450,000원 amount, 처리일시, row action), Korean formatters, Tailwind/Shadcn mapping, 1440×900 Playwright capture checklist | [`SKILL.md`](skills/kr-saas-dashboard/SKILL.md) · [preview](examples/kr-saas-dashboard.png) |
| **`kr-checkout-ui`** | `SKILL.md` | Korean checkout / 주문서, payment, 주문 완료 and 주문 상세·배송조회 screens matched to 2025–26 Naver Pay / Naver Shopping screens — mobile 390–430px single-column order sheet + desktop 2-column layout | Titles on the `#F5F6F8` canvas above white 12px cards, Naver brand green `#03C75A` for marks and `#00DE5A` bright-green CTAs with **black** labels, `#DEF9E6` soft buttons (`전액사용`, `구매확정`), `#09AA5C`/`#007A34` deep greens and one teal `#00A4A4` G pay 머니 box; 주문상품 + 즉시할인 radio + 주문금액 strip, 배송지 + 배송 요청사항 select, 포인트 사용, flat 44px payment radio rows, two stacked bottom CTAs, 주문 완료 screen, order-detail card + soft-green banner + grey button grid, delivery timeline (active/done/upcoming nodes), `tabular-nums` right-aligned won amounts, `keep-all`, measured contrast table, Tailwind mapping, Playwright capture | [`SKILL.md`](skills/kr-checkout-ui/SKILL.md) · [preview](examples/kr-checkout-ui.png) |
| **`kr-social-auth`** | `DESIGN.md` | Korean social login (Kakao · Naver · Apple · Toss) with a terms-consent bottom sheet and desktop login modal — verified 1:1 against the official design guides | Kakao `#FEE500` · `#191919` · fixed 12px radius, Naver login **designated `#03A94D`** · white N 16px+ · 8px gap · r8 (not the brand `#03C75A`), Apple `#000000` · `Apple로 로그인` · 43% title rule (Hangul optically 17px), `최근 로그인` speech-bubble tooltip, `전체 동의` · `[필수]`/`[선택]` 44px checklist · `›` terms links · mixed/disabled/active CTA, 56px r16 CTA, 440px desktop modal, contrast table, Tailwind mapping, validation checklist | [`DESIGN.md`](skills/kr-social-auth/DESIGN.md) · [preview](examples/kr-social-auth.png) |

### Which one should I pick?

- **Converting a Figma frame into a Korean screen or component?** → `figma-to-kr-ui`
- **Building a Korean app screen or dashboard?** → `toss-clean-ui`
- **Posting a swipeable info carousel on Instagram?** → `editorial-card-news`
- **Launching an offline event, pop-up, or studio?** → `seongsu-pop-landing`
- **Building a Korean proposal, report, IR pitch deck, or seminar slide deck?** → `kr-proposal-pptx`
- **Building a Korean admin, 백오피스, or SaaS dashboard (or fixing a foreign admin template)?** → `kr-saas-dashboard`
- **Building a Korean 주문서, checkout / payment page, or delivery-tracking (배송조회) screen?** → `kr-checkout-ui`
- **Building Kakao · Naver · Apple social login buttons, a terms-consent bottom sheet, or a login modal?** → `kr-social-auth`

---

## Copy-Paste Prompt Recipes

One line per skill — paste it into Claude Code, Codex, Cursor, Antigravity, Gemini CLI or ChatGPT
with the skill installed.

**`figma-to-kr-ui`** — Figma frame → Korean production UI

```text
Use the figma-to-kr-ui skill on this Figma frame: map Variables to --kr-* tokens, convert Auto Layout to flex/grid with no position:absolute, apply keep-all + tabular-nums, and format money, dates and phone numbers the Korean way.
```

**`toss-clean-ui`** — Toss-grade fintech screen

```text
Use toss-clean-ui to build a mobile-first spending summary: #F2F4F6 canvas, shadowless white 24px cards, 1,234,000원 tabular amounts, underline tabs and a 54px sticky CTA.
```

**`editorial-card-news`** — 1080×1350 Instagram card-news

```text
Use the editorial-card-news skill to turn these 5 facts into a 6-slide 1080×1350 Korean card-news set — one message per slide, warm paper palette, teal checkmarks and one amber highlight.
```

**`seongsu-pop-landing`** — Pop-up / exhibition landing page

```text
Use seongsu-pop-landing to build a pop-up store landing page: warm paper background, oversized black Hangul display type, hairline rules, a program table and a mobile sticky RSVP CTA.
```

**`kr-proposal-pptx`** — 16:9 Korean proposal deck

```text
Use the kr-proposal-pptx skill to build a 16:9 Korean proposal deck: conclusion action titles, a key-message callout bar, 3 strategy comparison cards, 36–48pt KPI boxes and a before/after table; export HTML slides and a native .pptx.
```

**`kr-saas-dashboard`** — Korean B2B admin / settlement dashboard

```text
Use the kr-saas-dashboard skill to build a Korean B2B settlement dashboard: 240px sidebar, 4 KPI cards with delta badges, tabular-nums right-aligned won columns, non-wrapping status badges and table-layout: fixed.
```

**`kr-checkout-ui`** — Naver-style 주문서 · 결제 · 배송조회

```text
Use the kr-checkout-ui skill to build a 390px Naver-style 주문서 → 결제 → 주문 완료 flow: #F5F6F8 canvas, white 12px cards, #00DE5A CTAs with black labels, a G pay point box and a delivery timeline.
```

**`kr-social-auth`** — Kakao · Naver · Apple login + terms sheet

```text
Use kr-social-auth to build a Korean login screen: Kakao #FEE500/#191919 r12, Naver login #03A94D r8, Apple #000000 with a 43% title, a 최근 로그인 tooltip and a 44px terms-consent bottom sheet.
```

---

## `kr_lint.py` — the Korean UI linter

`scripts/kr_lint.py` is a zero-dependency Python 3 checker (standard library only) for the
mistakes AI coding agents make on Korean HTML. It parses `<style>` blocks, inline styles and
CSS variables (`var(--x)`) so class-based buttons are resolved to their real colors.

| Rule | Check | Fails when |
|---|---|---|
| **KR101** | `keep-all` | Korean page has no `word-break: keep-all`, or declares `break-all` (Hangul words break mid-syllable) |
| **KR102** | `tabular-nums` | `N원` / `N%` / `N건` text exists without `font-variant-numeric: tabular-nums` or `tnum` |
| **KR103** | AI slop | purple gradient (`#7c3aed`/`#8b5cf6` + `#3b82f6` combo), standalone violet palette, a colored glow `box-shadow` (blur ≥ 24px) or a 4+ layer shadow stack |
| **KR104** | brand spec | Kakao button not `#FEE500`/`#191919`, Naver login using `#03C75A`/`#00DE5A` instead of designated `#03A94D`, or a `#00DE5A` payment CTA with a light label |
| **KR105** | Korean font | missing or non-`ko` `<html lang>`, or no Pretendard / Korean web font declared |

```sh
python3 scripts/kr_lint.py                  # default: examples/*.html
python3 scripts/kr_lint.py src/checkout.html
python3 scripts/kr_lint.py "src/**/*.html" --json
python3 scripts/kr_lint.py page.html --quiet   # failing files + summary only
```

Example output on `examples/kr-social-auth-demo.html`:

```text
kr_lint 1.9.0 · Korean UI static checks (5 rules)
────────────────────────────────────────────────────────────────────
examples/kr-social-auth-demo.html  PASS
  ✓ KR101 keep-all       word-break: keep-all 적용
  ✓ KR102 tabular-nums   tabular-nums 적용 · 원화 0 · % 2 · 건 0
  ✓ KR103 AI slop        보라 그라데이션 0 · 컬러 글로우 0
  ✓ KR104 brand spec     카카오 #FEE500/#191919 · 네이버 로그인 #03A94D/흰 라벨 ✓
  ✓ KR105 Korean font    lang="ko" · Pretendard
  → 5/5 checks ok

────────────────────────────────────────────────────────────────────
Summary · 9 files · 0 errors · 0 warnings · 38 passed · 7 skipped
```

- Files: all 8 demo HTML files + `examples/index.html` — **9 files · 0 errors · 0 warnings**.
- Exit codes: `0` = no errors (warnings allowed), `1` = errors found, `2` = no files matched / usage.
- `--json` returns `{ tool, version, files: [{ path, results: [{ code, label, status, detail, hints }] }], summary }` for CI.
- Rule details and hints are printed in Korean (the audience for the pages it checks).

---

## `AGENTS.md` vs `DESIGN.md` vs `SKILL.md`

| File | Who reads it | What it defines | In this repo |
|---|---|---|---|
| `AGENTS.md` | Coding agents | **How to build** the project — commands, architecture, repo conventions | You already bring your own |
| `DESIGN.md` | Design agents | **How the project should look and feel** — tokens, type scale, spacing, components, do's and don'ts | `toss-clean-ui`, `seongsu-pop-landing`, `kr-social-auth` |
| `SKILL.md` | Agent workflows | **How to do a repeatable task** — input → hard rules → output contract → pre-publish checklist | `editorial-card-news`, `figma-to-kr-ui`, `kr-proposal-pptx`, `kr-saas-dashboard`, `kr-checkout-ui` |

They don't compete. `AGENTS.md` tells the agent how the codebase works; `DESIGN.md` tells it what
the screen should look like; `SKILL.md` packages the whole workflow when one design file is not
enough. Every file here is plain Markdown — no build step, no JSON schema.

- **`DESIGN.md`** — a plain Markdown design system the agent reads: tokens, type scale, spacing,
  components, do's and don'ts.
- **`SKILL.md`** — a repeatable agent workflow (input → rules → output contract → checklist).

Everything is MIT licensed. Copy, edit, ship.

---

## Quick Start

### Option A — Use a `DESIGN.md` system (10 seconds)

Copy any `DESIGN.md` into your project root and ask your agent to follow it:

```bash
# Example: clean Korean fintech UI
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/kr-design-skills/main/skills/toss-clean-ui/DESIGN.md \
  -o DESIGN.md
```

Then prompt:

```text
Read DESIGN.md and build a mobile-first spending summary page
with one card per category and a sticky bottom CTA.
Follow every token and rule in the file.
```

Works with **OpenAI Codex**, **ChatGPT**, **Claude Code**, **Cursor**, **Antigravity**, **Gemini CLI**,
and any agent that can read Markdown from your repo.

### Option B — Install the skills

Install everything with the skills CLI:

```bash
npx skills add pyojeonglim/kr-design-skills
```

Or clone and copy the folders into your agent's skills directory:

```bash
git clone https://github.com/pyojeonglim/kr-design-skills.git
```

#### Install options (per agent)

<details>
<summary><b>Claude Code</b> — <code>.claude/skills/</code> (project) or <code>~/.claude/skills/</code> (personal)</summary>

```bash
mkdir -p .claude/skills
cp -r kr-design-skills/skills/* .claude/skills/
```

Or install with the skills CLI: `npx skills add pyojeonglim/kr-design-skills`.
Then ask: `Use the editorial-card-news skill to turn these 5 facts into a 6-slide Korean card-news set.`

</details>

<details>
<summary><b>Codex</b> — <code>.agents/skills/</code> (project) or <code>~/.agents/skills/</code> (personal)</summary>

```bash
mkdir -p .agents/skills
cp -r kr-design-skills/skills/* .agents/skills/
```

Codex scans `.agents/skills/` from the launch folder up to the repo root; the older
`~/.codex/skills/` folder still loads. Alternatively: `npx skills add pyojeonglim/kr-design-skills`.

</details>

<details>
<summary><b>Cursor</b> — <code>.cursor/skills/</code> (project) or <code>~/.cursor/skills/</code> (personal)</summary>

```bash
mkdir -p .cursor/skills
cp -r kr-design-skills/skills/* .cursor/skills/
```

Cursor also reads `.agents/skills/`, `.claude/skills/` and `~/.agents/skills/` for compatibility.
Prefer project rules? Add the same folder under `.cursor/rules/` or reference the file from your
project rules.

</details>

<details>
<summary><b>Antigravity</b> — <code>.agents/skills/</code> (workspace, default) or <code>~/.agents/skills/</code> (global)</summary>

```bash
mkdir -p .agents/skills
cp -r kr-design-skills/skills/* .agents/skills/
```

Antigravity defaults to `.agents/skills/` and still supports the legacy `.agent/skills/`.
Global skills live in `~/.agents/skills/` or `~/.gemini/config/skills/` (takes precedence).

</details>

<details>
<summary><b>Gemini CLI</b> — <code>.gemini/skills/</code> (workspace) or <code>~/.gemini/skills/</code> (user)</summary>

```bash
mkdir -p .gemini/skills
cp -r kr-design-skills/skills/* .gemini/skills/
```

Gemini CLI also discovers `.agents/skills/` as an alias. Install a single skill from GitHub with
`gemini skills install https://github.com/pyojeonglim/kr-design-skills --path skills/kr-checkout-ui --consent`
and list them with `/skills list`.

</details>

<details>
<summary><b>Any other agent (skills CLI)</b> — <code>npx skills add pyojeonglim/kr-design-skills</code></summary>

The skills CLI installs every skill in this repo for the agent you select at the prompt. Run it
inside your project root (project scope) or with the global flag for personal scope.

</details>

### Option C — Clone and browse

```bash
git clone https://github.com/pyojeonglim/kr-design-skills.git
cd kr-design-skills
```

Open [`examples/index.html`](examples/index.html) in a browser for the card-grid showcase, or any
`examples/*-demo.html` file to see the system rendered live. Run
`python3 scripts/kr_lint.py` to verify all demos locally.

---

## What's inside

```text
kr-design-skills/
├── LICENSE
├── README.md
├── README.ko.md
├── CHANGELOG.md
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── skill-proposal.md
├── scripts/
│   └── kr_lint.py
├── examples/
│   ├── index.html
│   ├── figma-to-kr-ui-demo.html
│   ├── figma-to-kr-ui.png
│   ├── toss-clean-ui-demo.html
│   ├── toss-clean-ui.png
│   ├── seongsu-pop-landing-demo.html
│   ├── seongsu-pop-landing.png
│   ├── editorial-card-news-demo.html
│   ├── editorial-card-news.png
│   ├── kr-proposal-pptx-demo.html
│   ├── kr-proposal-pptx.png
│   ├── kr-saas-dashboard-demo.html
│   ├── kr-saas-dashboard.png
│   ├── kr-checkout-ui-demo.html
│   ├── kr-checkout-ui.png
│   ├── kr-social-auth-demo.html
│   └── kr-social-auth.png
└── skills/
    ├── figma-to-kr-ui/
    │   └── SKILL.md
    ├── toss-clean-ui/
    │   └── DESIGN.md
    ├── editorial-card-news/
    │   └── SKILL.md
    ├── seongsu-pop-landing/
    │   └── DESIGN.md
    ├── kr-proposal-pptx/
    │   └── SKILL.md
    ├── kr-saas-dashboard/
    │   └── SKILL.md
    ├── kr-checkout-ui/
    │   └── SKILL.md
    └── kr-social-auth/
        └── DESIGN.md
```

A good `DESIGN.md` in this repo always includes:

1. **Front-matter tokens** — colors, typography, spacing, radius, elevation, motion, breakpoints
2. **Design principles** — the 5–6 rules that make the look unmistakable
3. **Korean typography rules** — `keep-all`, Hangul line-height, tabular numerals, currency format
4. **Layout & spacing grid** — concrete pixel values, not vague adjectives
5. **Component specs** — buttons, cards, inputs, navigation, signature components
6. **Do's and Don'ts** — what the agent must never generate

---

## Contributing

**Share your own `DESIGN.md` or Korean UI skill!** PRs and Issues are very welcome.

1. **Propose first (optional):** open an issue with the
   [Skill / DESIGN.md proposal](../../issues/new?template=skill-proposal.md) template.
2. **Fork** this repository and create a new folder under `skills/<kebab-case-name>/`.
3. Add either a `DESIGN.md` (design system) or `SKILL.md` (agent workflow) — plus a short note
   in the README table.
4. Make sure your file has **concrete tokens** (hex, px, rem, font names), Korean typography
   rules, and at least one "Don't" list.
5. Add an `examples/<name>-demo.html` and run `python3 scripts/kr_lint.py examples/*.html` — it
   should pass with 0 errors.
6. Open a pull request with a one-line description of the Korean UI problem it solves.

Good proposals: Korean commerce detail pages, public-service forms, AI chat UI for Korean users,
academy/SaaS dashboards, delivery-app patterns, editorial magazine layouts, etc.

Please don't submit copied proprietary assets, brand logos, or designs you don't have the right
to share. Design systems here are independent interpretations inspired by public Korean UI
patterns — not affiliated with or endorsed by any named brand.

---

## License

[MIT](LICENSE) © 2026 Pyojeong Lim

---

Maintained by [@pyojeonglim](https://github.com/pyojeonglim) — Design Engineer & AI Researcher.
Found this useful? A ⭐ helps more Korean and global builders find it.
