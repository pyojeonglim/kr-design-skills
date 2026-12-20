# Changelog

`kr-design-skills`의 주요 변경 기록입니다. 버전은 [Semantic Versioning](https://semver.org/lang/ko/)을 따르고, 형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)에 맞췄습니다. English summary of the latest release is at the top.

## [v1.9.0] — 2026-12-20

**Benchmark-inspired renewal: Korean UI linter, interactive showcase, and v1.9 README.**
Popular open-source design-skill repos (`hallmark`, `taste-skill`, `unslop`, `oil-ui`) were benchmarked for their hook, showcase and "don'ts" structure — then rewritten in `kr-design-skills`' own identity: Korean UI/slide production grammar + 1:1 verification against official Korean guides.

### Added

- **`scripts/kr_lint.py`** — zero-dependency Python 3 Korean UI linter (standard library only, executable). Parses `<style>`, inline styles and CSS variables (`var(--x)`) to resolve real button colors.
  - **KR101** `keep-all`: `word-break: keep-all` required on Korean pages; `break-all` is an error.
  - **KR102** `tabular-nums`: `N원` / `N%` / `N건` text requires `font-variant-numeric: tabular-nums` (or `tnum`).
  - **KR103** AI slop: purple gradients (`#7c3aed`/`#8b5cf6` + `#3b82f6`), standalone violet palettes, colored glow `box-shadow` (blur ≥ 24px) and 4+ layer shadow stacks.
  - **KR104** Korean brand spec: Kakao `#FEE500` + `#191919`, Naver login designated `#03A94D` vs brand `#03C75A` / pay `#00DE5A` misuse, `#00DE5A` payment CTA with a light label.
  - **KR105** Korean web font & `lang="ko"` (Pretendard or another Korean font).
  - CLI: file/directory/glob paths, default `examples/*.html`, `--json`, `--quiet`, `--no-color`, `--version`; exit codes `0` / `1` (errors) / `2` (usage).
  - Verified on all 9 example HTML files: **0 errors · 0 warnings · 38 passed · 7 skipped**. A synthetic negative fixture triggered all five rules.
- **`examples/index.html`** — interactive showcase: warm editorial card grid of all 8 demos with preview image, one-line description, `Demo HTML` / `Skill Spec` links, copy-to-clipboard install command and a `kr_lint` rule band. Passes `kr_lint` with 0 errors · 0 warnings; responsive (3-col desktop → 2-col tablet → 1-col mobile) with no horizontal overflow.
- **`CHANGELOG.md`** — this file (v1.0 → v1.9).

### Changed

- **`README.md` / `README.ko.md` v1.9 — full renewal**
  - Top 3-second hook: Stars (dynamic) · Skills Count 8 · License MIT · Compatible (Claude Code · Codex · Cursor · Antigravity · Gemini CLI) · Last Update · kr_lint badges; sharp one-line tagline; copy-paste `npx skills add pyojeonglim/kr-design-skills` box and `kr_lint` command.
  - **Hero showcase**: replaced the long vertical stack of 88%-wide images with a compact 2-column HTML `<table>` grid — 8 previews, one-line description, `Demo HTML` and `Skill Spec` links per card.
  - **"Why `kr-design-skills`? — AI Slop vs K-UI Production"** comparison table covering 6 breakages: `break-all` Hangul breaks, ragged numbers, Western purple gradient, wrong Kakao/Naver button colors & specs, PPT walls of text, Figma `position:absolute` soup.
  - **8 skill catalog** retained with the **Copy-Paste Prompt Recipes** section — one ready-to-send prompt per skill in English and Korean.
  - **`kr_lint.py`** rule table, usage examples, sample output and exit codes.
  - **Install options per agent** as `<details>`: `npx skills add`, Claude Code (`.claude/skills/`), Codex (`.agents/skills/`), Cursor (`.cursor/skills/`), Antigravity (`.agents/skills/`), Gemini CLI (`.gemini/skills/`), plus the skills CLI fallback.
  - Kept: `AGENTS.md` vs `DESIGN.md` vs `SKILL.md` table, Quick Start (Options A/B/C), MIT license notice, Contributing.
  - File tree updated with `scripts/kr_lint.py`, `examples/index.html`, `CHANGELOG.md`.

### Changed (repo metadata)

- GitHub About description rewritten for search discovery (Korean UI design skills · DESIGN.md · let agents build Korean product UI · kr_lint included).
- Topics: `design-system`, `claude-code`, `codex`, `cursor`, `agent-skills`, `korean-ui`, `design-md`, `skill-md`, `ui-design`, `pretendard` (plus retained `ai-skills`, `chatgpt`, `design-engineering`, `korean`).

## [v1.8.0] — 2026-12-20

### Added

- **`kr-social-auth`** skill (`DESIGN.md`) + `examples/kr-social-auth-demo.html` / `.png` — Korean social login (Kakao · Naver · Apple · Toss) and terms-consent bottom sheet, verified 1:1 against official design guides: Kakao `#FEE500`/`#191919` r12, Naver login designated `#03A94D` r8 (distinct from brand `#03C75A`), Apple `#000000` 43% title rule, `최근 로그인` tooltip, 44px consent checklist, mixed/disabled/active CTA, 440px desktop modal.

## [v1.7.0] — 2026-12-20

### Changed

- **`kr-checkout-ui`** redesigned against real 2025–26 Naver Pay / Naver Shopping screens: `#F5F6F8` canvas, white 12px cards with section titles on the canvas, `#00DE5A` CTAs with **black** labels, `#DEF9E6` soft buttons, `#03C75A` brand marks, G pay money box, flat 44px payment rows, delivery timeline and desktop 2-column order form. `examples/kr-checkout-ui-demo.html` / `.png` re-rendered.

## [v1.6.0] — 2026-12-20

### Added

- **`kr-checkout-ui`** skill (`SKILL.md`) + example — Korean 주문서 · 결제 · 주문 완료 · 주문 상세/배송조회 screens with fixed bottom CTA, Korean amount/point/address/carrier formatters and Playwright checklist.

## [v1.5.0] — 2026-12-20

### Added

- **`kr-saas-dashboard`** skill (`SKILL.md`) + example — Korean B2B admin/back-office settlement dashboard and fixes for foreign Tailwind/Shadcn admin templates: `keep-all`, `tabular-nums` right-aligned won columns, non-wrapping status badges, `table-layout: fixed` + `<colgroup>`, Slate neutral + semantic palette, 240px sidebar shell, KPI cards with 전월 대비 badges, stacked revenue chart and Korean data table.

## [v1.4.0] — 2026-12-20

### Added

- **`kr-proposal-pptx`** skill (`SKILL.md`) + example — 16:9 Korean proposal/report/IR slide anatomy: action title 24–28pt → key-message callout bar → 2/3-up cards and 36–48pt KPI boxes → before/after table; HTML deck → Playwright PDF and `python-pptx` native `.pptx` helpers (Hangul `a:ea` font, table borders).

## [v1.3.0] — 2026-12-20

### Added

- **`figma-to-kr-ui`** skill (`SKILL.md`) + example — Figma MCP/link/node JSON → Korean production UI code: Figma Variables → `--kr-*` tokens, Auto Layout → Flex/Grid (no `position:absolute`), Pretendard mapping, `keep-all` + `tabular-nums`, Korean money/date/phone formatting, 390px WCAG AA checklist.

## [v1.2.0] — 2026-12-20

### Changed

- **`toss-clean-ui`** upgraded to Toss-grade fidelity against official Toss App Store screenshots: `#F2F4F6` canvas, shadowless borderless white 24px cards, plain header icons, underline tabs (no pill chips), emoji category rows, slim capsule bars without speech-bubble chart labels, flat 54px `#3182F6` CTA, updated `DESIGN.md` v1.2 and demo still.

## [v1.1.0] — 2026-12-20

### Added

- Live, self-contained HTML demo previews for the first three skills: `examples/editorial-card-news-demo.html`, `examples/seongsu-pop-landing-demo.html`, `examples/toss-clean-ui-demo.html` and their PNG previews.
- Benchmark-inspired README layout (preview gallery, skill table, quick start).

## [v1.0.0] — 2026-12-20

### Added

- Initial repository: `kr-design-skills` with 3 Korean design-engineering skills — `toss-clean-ui` (`DESIGN.md`), `editorial-card-news` (`SKILL.md`), `seongsu-pop-landing` (`DESIGN.md`).
- Bilingual README (`README.md`, `README.ko.md`), MIT `LICENSE`, `.github/ISSUE_TEMPLATE/skill-proposal.md`.
