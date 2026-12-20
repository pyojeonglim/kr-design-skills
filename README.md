**English** · [한국어](README.ko.md)

<h1 align="center">kr-design-skills</h1>

<p align="center">
  <strong>Korean-inspired <code>DESIGN.md</code> systems &amp; AI Design Engineering skills for Codex, Claude Code, Cursor, and ChatGPT.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Skills%20Count-8-3182F6?style=flat" alt="Skills Count: 8" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-171512?style=flat" alt="License: MIT" /></a>
  <a href="../../commits/main"><img src="https://img.shields.io/github/last-commit/pyojeonglim/kr-design-skills?label=Last%20Update&style=flat&color=171512" alt="Last Update" /></a>
</p>

Most AI design resources are written for Western SaaS aesthetics. Korean product UI and slides
have their own grammar: Pretendard-scale typography, `word-break: keep-all` Hangul line breaks,
`1,234,000원` tabular numerals, one-accent fintech calm, editorial card-news for Instagram,
proposal and IR decks built on a one-line conclusion action title and KPI boxes, Seongsu-style
pop-up pages that convert from a phone, Korean B2B SaaS dashboards whose tables and won columns
survive Korean text in a foreign admin template, Naver-style checkout, payment and delivery-tracking
screens with a green point and fixed bottom CTA, Korean social login and a terms-consent bottom
sheet verified 1:1 against the official Kakao · Naver · Apple guides, and a repeatable way to turn Figma frames into
that same Korean-ready production code.

**`kr-design-skills` is a small, opinionated starter pack of those design languages** — ready to
drop into a project so your coding agent builds Korean-feeling UI on the first try instead of a
generic purple-gradient template.

```sh
npx skills add pyojeonglim/kr-design-skills
```

One command installs every skill in this repo into your coding agent. Prefer copying files by
hand? See [Quick Start](#quick-start).

<p align="center">
  <a href="examples/figma-to-kr-ui-demo.html"><img src="examples/figma-to-kr-ui.png" width="88%" alt="figma-to-kr-ui preview: a dark Figma Inspector spec panel on the left (Variables mapped to --kr-* CSS tokens, Pretendard 700 24/32 type sample, position:absolute 14 → 0, Korean formatting fixes) with an arrow to a clean 390px Korean reservation-confirmed phone screen showing 12월 20일 (일) 오후 2:00, 010-4821-7350, 24,000원 on a white 24px card and a blue 54px button" /></a>
</p>

<p align="center">
  <a href="examples/kr-proposal-pptx-demo.html"><img src="examples/kr-proposal-pptx.png" width="88%" alt="kr-proposal-pptx preview: three 16:9 (1280×720) Korean proposal slides — a navy cover with a one-page summary card (99.2%, 6개월, 8주), a content slide with a conclusion action title, key-message callout bar and three strategy comparison cards with per-card KPIs (recommended card highlighted), and a KPI slide with four 36pt number boxes plus a before/after table. Single emerald accent" /></a>
</p>

<p align="center">
  <a href="examples/kr-saas-dashboard-demo.html"><img src="examples/kr-saas-dashboard.png" width="88%" alt="kr-saas-dashboard preview: a 1440×900 Korean SaaS settlement dashboard on a Slate #F1F5F9 canvas with a 240px white sidebar, four KPI cards showing 128,450,000원 total revenue, 106,330,000원 settled, 18,420,000원 scheduled and 1,248 settlements with emerald ▲ and red ▼ month-over-month delta badges, a six-month 정산·매출 추이 stacked bar chart with direct labels next to a 128,450,000원 정산 현황 summary, and a 최근 정산 내역 table with checkboxes, business name plus 사업자등록번호, single-line status badges (정산 완료, 정산 예정, 검토 중), right-aligned won amounts, 처리일시 and row actions" /></a>
</p>

<p align="center">
  <a href="examples/kr-checkout-ui-demo.html"><img src="examples/kr-checkout-ui.png" width="88%" alt="kr-checkout-ui v1.7 preview: three 390px mobile screens and a 1280px desktop checkout matched against real 2025–26 Naver Pay / Naver Shopping screens — white 12px cards on #F5F6F8 with section titles on the canvas, #00DE5A bright-green CTAs with black labels, #DEF9E6 soft buttons and #03C75A brand marks. 주문서·결제 shows 주문상품 with 즉시할인 radio, 배송지 with 배송 요청사항 select, G pay 포인트 with 전액사용, 결제수단 with a teal G pay 머니 box and flat radio rows, and two stacked 25,900원 결제하기 / 결제하기 buttons; 주문 완료 and a 주문 상세·배송 조회 screen with a tracking timeline; desktop two-column order form with a 380px 최종 결제 금액 summary card" /></a>
</p>

<p align="center">
  <a href="examples/toss-clean-ui-demo.html"><img src="examples/toss-clean-ui.png" width="32%" alt="toss-clean-ui preview: Toss-style spending screen on a #F2F4F6 canvas with shadowless white 24px cards, 1,234,000원 amount, slim capsule chart, colorful emoji category list and a flat 54px blue button" /></a>
  <a href="examples/seongsu-pop-landing-demo.html"><img src="examples/seongsu-pop-landing.png" width="32%" alt="seongsu-pop-landing preview: warm paper pop-up landing page with oversized black Korean display type, an ink poster, and a hairline info bar" /></a>
  <a href="examples/editorial-card-news-demo.html"><img src="examples/editorial-card-news.png" width="32%" alt="editorial-card-news preview: 1080×1350 card-news slide on warm paper with teal checkmarks and one amber highlight" /></a>
</p>

<p align="center">
  <a href="examples/kr-social-auth-demo.html"><img src="examples/kr-social-auth.png" width="88%" alt="kr-social-auth v1.8 preview: Korean social login and terms-consent bottom sheet verified against the official design guides — Kakao #FEE500 r12 button (#191919 label), Naver login designated green #03A94D r8 button (white N and label), Apple #000000 'Apple로 로그인' button, a dark '최근 로그인' speech-bubble tooltip over Kakao, and an email login secondary button. The consent sheet shows 전체 동의, a [필수]/[선택] 44px checklist with chevrons to the terms, and disabled and active CTA states; the desktop 1280px login modal sits on a dimmed page" /></a>
</p>

<p align="center"><sub>All eight previews are rendered straight from the rules in their skill — one self-contained HTML file per demo in <a href="examples/">examples/</a>.</sub></p>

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

Works with **OpenAI Codex**, **ChatGPT**, **Claude Code**, **Cursor**, Gemini CLI, and any agent
that can read Markdown from your repo.

### Option B — Use a `SKILL.md` agent skill

Install everything with the skills CLI:

```bash
npx skills add pyojeonglim/kr-design-skills
```

Or copy the skill folder into your agent's skills directory by hand:

```bash
git clone https://github.com/pyojeonglim/kr-design-skills.git

# Codex / generic agents
mkdir -p .agents/skills
cp -r kr-design-skills/skills/editorial-card-news .agents/skills/

# Claude Code
mkdir -p .claude/skills
cp -r kr-design-skills/skills/editorial-card-news .claude/skills/
```

For **Cursor**, add the same folder under `.cursor/rules/` or reference the file from your project
rules. Then ask:

```text
Use the editorial-card-news skill to turn these 5 facts into a 6-slide Korean card-news set.
```

### Option C — Clone and browse

```bash
git clone https://github.com/pyojeonglim/kr-design-skills.git
cd kr-design-skills
```

Open any file in [`examples/`](examples/) in a browser to see the system rendered live.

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

## What's inside

```text
kr-design-skills/
├── LICENSE
├── README.md
├── README.ko.md
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── skill-proposal.md
├── examples/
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
5. Open a pull request with a one-line description of the Korean UI problem it solves.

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
