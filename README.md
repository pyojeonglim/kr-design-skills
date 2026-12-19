# kr-design-skills

**Korean-inspired `DESIGN.md` systems & AI Design Engineering skills for Codex, Claude Code, Cursor, and ChatGPT.**

[![MIT License](https://img.shields.io/badge/license-MIT-171512?style=flat)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-C4502A?style=flat)](../../issues/new/choose)
[![Skills](https://img.shields.io/badge/skills-3-3182F6?style=flat)](#included-skills--design-systems)

**English** · [한국어](README.ko.md)

---

Most AI design resources are written for Western SaaS aesthetics. Korean product UI has its own
grammar: Pretendard-scale typography, `word-break: keep-all` Hangul line breaks, `₩1,234,000`
tabular numerals, one-accent fintech calm, editorial card-news for Instagram, and Seongsu-style
pop-up pages that convert from a phone.

**`kr-design-skills` is a small, opinionated starter pack of those design languages** — ready to
drop into a project so your coding agent builds Korean-feeling UI on the first try instead of a
generic purple-gradient template.

- **`DESIGN.md`** — a plain Markdown design system the agent reads: tokens, type scale, spacing,
  components, do's and don'ts. No Figma export, no JSON schema.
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

Copy the skill folder into your agent's skills directory:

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

---

## Included Skills & Design Systems

| Skill | Type | Best for | What you get | File |
|---|---|---|---|---|
| **`toss-clean-ui`** | `DESIGN.md` | Korean fintech apps, money & data screens, clean product UI | White canvas, cool grey surface steps, one crisp blue accent (`#3182F6`), Pretendard scale, 8px grid, zero-clutter card rules, 52px mobile CTA, CSS tokens | [`skills/toss-clean-ui/DESIGN.md`](skills/toss-clean-ui/DESIGN.md) |
| **`editorial-card-news`** | `SKILL.md` | Instagram / social carousels, 4:5 card-news, info slides | 1080×1350 output contract, one-message-per-slide rule, neutral editorial palette (no political red/blue), checklist & table layouts, Korean copy rules, starter HTML, pre-publish checklist | [`skills/editorial-card-news/SKILL.md`](skills/editorial-card-news/SKILL.md) |
| **`seongsu-pop-landing`** | `DESIGN.md` | Pop-up stores, exhibitions, creator studios, launch pages | Warm paper off-white canvas, oversized black display type, 12-column editorial grid, hairline rules instead of shadows, mobile sticky CTA, program table & RSVP block, motion & a11y rules | [`skills/seongsu-pop-landing/DESIGN.md`](skills/seongsu-pop-landing/DESIGN.md) |

### Which one should I pick?

- **Building a Korean app screen or dashboard?** → `toss-clean-ui`
- **Posting a swipeable info carousel on Instagram?** → `editorial-card-news`
- **Launching an offline event, pop-up, or studio?** → `seongsu-pop-landing`

---

## What's inside each file

```text
kr-design-skills/
├── LICENSE
├── README.md
├── README.ko.md
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── skill-proposal.md
└── skills/
    ├── toss-clean-ui/
    │   └── DESIGN.md
    ├── editorial-card-news/
    │   └── SKILL.md
    └── seongsu-pop-landing/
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
