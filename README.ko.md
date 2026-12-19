# kr-design-skills

**Codex · Claude Code · Cursor · ChatGPT를 위한 한국형 `DESIGN.md` 디자인 시스템 & AI 디자인 엔지니어링 스킬 모음**

[![MIT License](https://img.shields.io/badge/license-MIT-171512?style=flat)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-C4502A?style=flat)](../../issues/new/choose)
[![Skills](https://img.shields.io/badge/skills-3-3182F6?style=flat)](#포함된-스킬--디자인-시스템)

[English](README.md) · **한국어**

---

해외 AI 디자인 자료는 대부분 서구권 SaaS 감성에 맞춰져 있습니다. 한국 제품 UI는 결이
다릅니다. 프리텐다드 기반의 타이포그래피, `word-break: keep-all` 한글 줄바꿈,
`₩1,234,000` 숫자 표기, 색을 하나만 쓰는 핀테크식 절제, 인스타그램 카드뉴스,
성수 팝업 랜딩페이지처럼 **폰에서 바로 써먹는** 문법이 따로 있습니다.

**`kr-design-skills`는 그 디자인 언어를 바로 복사해 쓸 수 있게 정리한 스타터 팩입니다.**
프로젝트에 파일 하나만 넣으면 코딩 에이전트가 흔한 보라색 그라데이션 템플릿 대신
한국형 UI를 처음부터 제대로 만듭니다.

- **`DESIGN.md`** — 에이전트가 읽는 마크다운 디자인 시스템. 컬러·타입 스케일·간격·컴포넌트·
  해도 되는 것/안 되는 것까지 담은 순수 텍스트. 피그마 내보내기나 JSON 스키마가 필요 없습니다.
- **`SKILL.md`** — 입력 → 규칙 → 결과물 형식 → 체크리스트로 이어지는 반복 가능한 에이전트 스킬.

전부 MIT 라이선스입니다. 복사하고, 고치고, 바로 쓰세요.

---

## 빠른 시작

### 방법 A — `DESIGN.md` 바로 쓰기 (10초)

아무 `DESIGN.md`나 프로젝트 루트에 복사한 뒤 에이전트에게 이렇게 말하면 됩니다.

```bash
# 예시: 깔끔한 한국형 핀테크 UI
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/kr-design-skills/main/skills/toss-clean-ui/DESIGN.md \
  -o DESIGN.md
```

```text
DESIGN.md를 읽고 모바일 중심 소비 요약 페이지를 만들어줘.
카테고리별 카드 하나씩, 하단 고정 CTA 버튼 포함.
파일의 모든 토큰과 규칙을 그대로 따라야 해.
```

**OpenAI Codex**, **ChatGPT**, **Claude Code**, **Cursor**, Gemini CLI 등 마크다운을 읽을 수 있는
에이전트라면 모두 동작합니다.

### 방법 B — `SKILL.md` 에이전트 스킬로 쓰기

스킬 폴더를 에이전트의 skills 디렉터리에 복사합니다.

```bash
git clone https://github.com/pyojeonglim/kr-design-skills.git

# Codex / 범용 에이전트
mkdir -p .agents/skills
cp -r kr-design-skills/skills/editorial-card-news .agents/skills/

# Claude Code
mkdir -p .claude/skills
cp -r kr-design-skills/skills/editorial-card-news .claude/skills/
```

**Cursor**는 같은 폴더를 `.cursor/rules/`에 두거나 프로젝트 규칙에서 파일을 참조하게 하면 됩니다.

```text
editorial-card-news 스킬로 아래 사실 5개를 6장짜리 한국어 카드뉴스로 만들어줘.
```

### 방법 C — 클론해서 구경하기

```bash
git clone https://github.com/pyojeonglim/kr-design-skills.git
cd kr-design-skills
```

---

## 포함된 스킬 & 디자인 시스템

| 스킬 | 종류 | 이럴 때 | 들어 있는 것 | 파일 |
|---|---|---|---|---|
| **`toss-clean-ui`** | `DESIGN.md` | 한국형 핀테크 앱, 금액·데이터 화면, 깔끔한 제품 UI | 흰 캔버스, 쿨그레이 표면 단계, 단일 파랑 포인트(`#3182F6`), 프리텐다드 스케일, 8px 그리드, 군더더기 없는 카드 규칙, 52px 모바일 CTA, CSS 토큰 | [`skills/toss-clean-ui/DESIGN.md`](skills/toss-clean-ui/DESIGN.md) |
| **`editorial-card-news`** | `SKILL.md` | 인스타·소셜 카드뉴스, 4:5 정보 슬라이드 | 1080×1350 결과물 규격, 슬라이드당 한 메시지 규칙, 정치색 빨강·파랑을 피한 중립 에디토리얼 팔레트, 체크리스트·표 레이아웃, 한국어 카피 규칙, HTML 시작 템플릿, 배포 전 체크리스트 | [`skills/editorial-card-news/SKILL.md`](skills/editorial-card-news/SKILL.md) |
| **`seongsu-pop-landing`** | `DESIGN.md` | 팝업스토어, 전시, 크리에이터 스튜디오, 런칭 랜딩 | 따뜻한 종이빛 배경, 큰 검정 디스플레이 타이포, 12컬럼 에디토리얼 그리드, 그림자 대신 헤어라인 구분선, 모바일 하단 고정 CTA, 프로그램 표·예약 폼, 모션·접근성 규칙 | [`skills/seongsu-pop-landing/DESIGN.md`](skills/seongsu-pop-landing/DESIGN.md) |

### 어떤 걸 골라야 할까요?

- **한국형 앱 화면이나 대시보드를 만들 때** → `toss-clean-ui`
- **인스타에 올릴 정보성 카드뉴스를 만들 때** → `editorial-card-news`
- **오프라인 행사·팝업·스튜디오를 홍보할 때** → `seongsu-pop-landing`

---

## 파일 구성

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

이 저장소의 좋은 `DESIGN.md`는 항상 다음을 포함합니다.

1. **프론트매터 토큰** — 컬러, 타이포그래피, 간격, 둥근 모서리, 그림자, 모션, 브레이크포인트
2. **디자인 원칙** — 이 디자인을 단번에 알아보게 하는 5~6가지 규칙
3. **한국어 타이포그래피 규칙** — `keep-all`, 한글 행간, 고정폭 숫자, 원화 표기
4. **레이아웃·간격 그리드** — "적당히"가 아니라 실제 px 값
5. **컴포넌트 스펙** — 버튼, 카드, 인풋, 내비게이션, 시그니처 컴포넌트
6. **Do's & Don'ts** — 에이전트가 절대 만들면 안 되는 것

---

## 기여하기

**여러분만의 `DESIGN.md`나 한국형 UI 스킬을 공유해 주세요!** PR과 이슈 모두 환영합니다.

1. **(선택) 먼저 제안하기:** [스킬 · DESIGN.md 제안 템플릿](../../issues/new?template=skill-proposal.md)으로 이슈를 엽니다.
2. 이 저장소를 **포크**하고 `skills/<케밥-케이스-이름>/` 폴더를 새로 만듭니다.
3. `DESIGN.md`(디자인 시스템) 또는 `SKILL.md`(에이전트 워크플로)를 작성하고, README 표에 한 줄 추가합니다.
4. **구체적인 토큰**(hex, px, rem, 폰트명), 한국어 타이포그래피 규칙, 최소 1개의 "안 되는 것" 목록을 꼭 넣습니다.
5. 어떤 한국형 UI 문제를 푸는 스킬인지 한 줄 설명과 함께 PR을 올립니다.

이런 제안이 좋습니다: 한국형 커머스 상세 페이지, 공공서비스 신청 폼, 한국어 AI 채팅 UI,
학원·SaaS 대시보드, 배달 앱 패턴, 에디토리얼 매거진 레이아웃 등.

타사의 독점 에셋·브랜드 로고·공유 권한이 없는 디자인은 올리지 마세요. 이 저장소의 디자인
시스템은 공개된 한국형 UI 패턴에서 영감을 받은 독립적인 해석이며, 특정 브랜드와 제휴하거나
보증받은 것이 아닙니다.

---

## 라이선스

[MIT](LICENSE) © 2026 Pyojeong Lim

---

메인테이너 [@pyojeonglim](https://github.com/pyojeonglim) — Design Engineer & AI Researcher.
도움이 되셨다면 ⭐ 스타로 더 많은 한국·글로벌 빌더에게 보여 주세요.
