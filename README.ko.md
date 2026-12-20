[English](README.md) · **한국어**

<h1 align="center">kr-design-skills</h1>

<p align="center">
  <strong>AI 코딩 에이전트는 한국형 UI를 2021년식 보라색 그라데이션 템플릿처럼 만듭니다.<br />이 저장소는 한국 제품 팀처럼 만들게 합니다.</strong><br />
  <sub>바로 꽂아 쓰는 <code>DESIGN.md</code> 디자인 시스템 &amp; AI 디자인 엔지니어링 스킬 8종 · 카카오·네이버·Apple 공식 가이드 1:1 대조 · 의존성 없는 한국형 UI 린터 포함.</sub>
</p>

<p align="center">
  <a href="https://github.com/pyojeonglim/kr-design-skills/stargazers"><img src="https://img.shields.io/github/stars/pyojeonglim/kr-design-skills?style=flat&color=171512&label=Stars&logo=github&logoColor=white" alt="GitHub Stars" /></a>
  <img src="https://img.shields.io/badge/Skills-8-C4502A?style=flat" alt="Skills Count: 8" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-171512?style=flat" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/Compatible-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Cursor%20%C2%B7%20Antigravity%20%C2%B7%20Gemini%20CLI-3182F6?style=flat" alt="Compatible: Claude Code · Codex · Cursor · Antigravity · Gemini CLI" />
  <a href="commits/main"><img src="https://img.shields.io/github/last-commit/pyojeonglim/kr-design-skills?label=Last%20Update&style=flat&color=171512" alt="Last Update" /></a>
  <img src="https://img.shields.io/badge/kr__lint-5%20rules-0E6B63?style=flat" alt="kr_lint: 5 rules" />
</p>

해외 AI 디자인 자료는 대부분 서구권 SaaS 감성에 맞춰져 있습니다. 한국 제품 UI와 장표는 결이
다릅니다. 프리텐다드 기반의 타이포그래피, `word-break: keep-all` 한글 줄바꿈,
`1,234,000원` 숫자 표기, 색을 하나만 쓰는 핀테크식 절제, 인스타그램 카드뉴스, 피그마 프레임을
그대로 한국형 프로덕션 UI 코드로 바꾸는 규칙, 결론 한 줄 액션 타이틀과 KPI 박스로 읽히는
한국 기업 제안서·IR 발표 장표, 성수 팝업 랜딩페이지, 해외 어드민 템플릿에 한글·원화를
넣어도 표와 숫자 열이 무너지지 않는 한국형 SaaS 대시보드, 네이버 스타일 화이트 카드와 그린
포인트로 만든 주문서·결제·배송조회 화면, 카카오·네이버·Apple 공식 디자인 가이드를 1:1 대조한
한국형 소셜 로그인 버튼과 약관 동의 바텀시트처럼 **현장에서 바로 써먹는** 문법이 따로 있습니다.

**`kr-design-skills`는 그 디자인 언어를 바로 복사해 쓸 수 있게 정리한 스타터 팩입니다.**
프로젝트에 파일 하나만 넣으면 코딩 에이전트가 흔한 보라색 그라데이션 템플릿 대신
한국형 UI를 처음부터 제대로 만듭니다. `examples/`의 모든 데모는 함께 들어 있는
`kr_lint.py`에서도 **0 errors · 0 warnings**로 통과합니다.

```sh
npx skills add pyojeonglim/kr-design-skills
```

```sh
python3 scripts/kr_lint.py examples/*.html   # 9 files · 0 errors · 0 warnings
```

명령 한 줄로 이 저장소의 모든 스킬을 코딩 에이전트에 설치합니다. 파일을 직접 복사하거나
Claude Code / Codex / Cursor / Antigravity / Gemini CLI에 따로 설치하고 싶다면
[에이전트별 설치 옵션](#에이전트별-설치-옵션)을 보세요.

---

## 한눈에 보는 쇼케이스 — 8개 스킬

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/figma-to-kr-ui-demo.html"><img src="examples/figma-to-kr-ui.png" alt="figma-to-kr-ui 미리보기: 왼쪽 어두운 Figma Inspector 스펙 패널(Variables가 --kr-* CSS 토큰으로 매핑, Pretendard 700 24/32, position:absolute 14 → 0)에서 화살표로 이어진 390px 한국형 예약 확인 화면. 12월 20일 (일) 오후 2:00, 010-4821-7350, 24,000원과 파란 54px 버튼" width="100%" /></a><br />
      <strong><code>figma-to-kr-ui</code></strong> · <code>SKILL.md</code><br />
      Figma 프레임을 <code>position:absolute</code> 없이 한국형 프로덕션 UI 코드로 변환.<br />
      <a href="examples/figma-to-kr-ui-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/figma-to-kr-ui/SKILL.md">Skill Spec</a>
    </td>
    <td width="50%" valign="top">
      <a href="examples/toss-clean-ui-demo.html"><img src="examples/toss-clean-ui.png" alt="toss-clean-ui 미리보기: #F2F4F6 쿨그레이 배경 위 그림자 없는 흰색 24px 카드에 1,234,000원 금액과 슬림 막대 차트, 컬러 이모지 카테고리 목록, 하단 54px 파란 버튼이 있는 토스풍 소비 화면" width="100%" /></a><br />
      <strong><code>toss-clean-ui</code></strong> · <code>DESIGN.md</code><br />
      토스급 핀테크 화면: 쿨그레이 캔버스, 그림자 없는 카드, 고정폭 원화 숫자.<br />
      <a href="examples/toss-clean-ui-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/toss-clean-ui/DESIGN.md">Skill Spec</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/editorial-card-news-demo.html"><img src="examples/editorial-card-news.png" alt="editorial-card-news 미리보기: 따뜻한 종이빛 바탕의 1080×1350 한국어 카드뉴스 슬라이드. 청록 체크 표시와 앰버 강조 한 곳" width="100%" /></a><br />
      <strong><code>editorial-card-news</code></strong> · <code>SKILL.md</code><br />
      슬라이드당 한 메시지, 1080×1350 인스타 카드뉴스.<br />
      <a href="examples/editorial-card-news-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/editorial-card-news/SKILL.md">Skill Spec</a>
    </td>
    <td width="50%" valign="top">
      <a href="examples/seongsu-pop-landing-demo.html"><img src="examples/seongsu-pop-landing.png" alt="seongsu-pop-landing 미리보기: 따뜻한 종이빛 배경에 큰 검정 한글 디스플레이 타이포, 잉크색 포스터, 헤어라인 정보 바가 있는 팝업 랜딩페이지" width="100%" /></a><br />
      <strong><code>seongsu-pop-landing</code></strong> · <code>DESIGN.md</code><br />
      성수 감성 팝업 랜딩: 종이빛 배경, 큰 한글 디스플레이 타이포, 모바일 하단 고정 CTA.<br />
      <a href="examples/seongsu-pop-landing-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/seongsu-pop-landing/DESIGN.md">Skill Spec</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/kr-proposal-pptx-demo.html"><img src="examples/kr-proposal-pptx.png" alt="kr-proposal-pptx 미리보기: 16:9 한국형 제안서 장표 3장 — 네이비 표지와 한 장 요약 카드(99.2%, 6개월, 8주), 액션 타이틀·콜아웃 바·3단 전략 비교 카드, 36pt KPI 숫자 박스와 도입 전·후 비교 표" width="100%" /></a><br />
      <strong><code>kr-proposal-pptx</code></strong> · <code>SKILL.md</code><br />
      16:9 한국형 제안서 장표: 액션 타이틀, 콜아웃 바, KPI 박스, 전·후 비교 표.<br />
      <a href="examples/kr-proposal-pptx-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/kr-proposal-pptx/SKILL.md">Skill Spec</a>
    </td>
    <td width="50%" valign="top">
      <a href="examples/kr-saas-dashboard-demo.html"><img src="examples/kr-saas-dashboard.png" alt="kr-saas-dashboard 미리보기: 240px 사이드바와 KPI 카드 4개(총 매출 128,450,000원·정산 건수 1,248건), 6개월 누적 막대 차트, 우측 정렬 원화 금액과 상태 뱃지가 있는 정산 내역 표가 있는 한국형 SaaS 대시보드" width="100%" /></a><br />
      <strong><code>kr-saas-dashboard</code></strong> · <code>SKILL.md</code><br />
      해외 템플릿에서도 한글·원화가 무너지지 않는 한국형 B2B 어드민·정산 대시보드.<br />
      <a href="examples/kr-saas-dashboard-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/kr-saas-dashboard/SKILL.md">Skill Spec</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/kr-checkout-ui-demo.html"><img src="examples/kr-checkout-ui.png" alt="kr-checkout-ui 미리보기: #F5F6F8 캔버스 위 흰 카드 12px, 검정 라벨의 #00DE5A 결제 버튼, G pay 포인트 박스, 배송 타임라인이 있는 390px 모바일 3화면과 1280px 데스크톱 주문서" width="100%" /></a><br />
      <strong><code>kr-checkout-ui</code></strong> · <code>SKILL.md</code><br />
      네이버 스타일 주문서 · 결제 · 주문 완료 · 배송조회 (2025–26 실제 화면 대조).<br />
      <a href="examples/kr-checkout-ui-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/kr-checkout-ui/SKILL.md">Skill Spec</a>
    </td>
    <td width="50%" valign="top">
      <a href="examples/kr-social-auth-demo.html"><img src="examples/kr-social-auth.png" alt="kr-social-auth 미리보기: 한국형 소셜 로그인과 약관 동의 바텀시트 — 카카오 #FEE500 r12 버튼(#191919 라벨), 네이버 로그인 #03A94D r8 버튼, Apple #000000 버튼, 최근 로그인 툴팁, 44px 체크리스트" width="100%" /></a><br />
      <strong><code>kr-social-auth</code></strong> · <code>DESIGN.md</code><br />
      카카오 · 네이버 · Apple 로그인 + 약관 바텀시트, 공식 가이드 1:1 대조.<br />
      <a href="examples/kr-social-auth-demo.html"><strong>Demo HTML</strong></a> · <a href="skills/kr-social-auth/DESIGN.md">Skill Spec</a>
    </td>
  </tr>
</table>

<p align="center"><sub>여덟 미리보기 모두 각 스킬의 규칙만으로 렌더링한 결과입니다 — <a href="examples/">examples/</a> 폴더의 독립 실행 HTML 파일 하나가 곧 데모이고, 카드 그리드로 모아 보는 <a href="examples/index.html">examples/index.html</a> 쇼케이스도 있습니다.</sub></p>

---

## Why `kr-design-skills`? — AI Slop vs K-UI Production

| 망가지는 지점 | 해외 AI 에이전트가 흔히 내놓는 결과 (AI Slop) | `kr-design-skills`가 강제하는 기준 (K-UI Production) | 해당 스킬 |
|---|---|---|---|
| **한글 어절 깨짐** | `word-break: break-all` 또는 미선언 → "결제하기"가 글자 중간에서 끊기고 한 음절 고아 줄 발생 | `word-break: keep-all` + `overflow-wrap: anywhere`, 한글 행간, `-0.02~-0.03em` 자간 | `figma-to-kr-ui`, `kr-saas-dashboard`, 전 스킬 |
| **숫자 들쭉날쭉** | 비례폭 숫자로 `1,234,000원` 열이 어긋나고 `₩`, `en-US` 날짜가 섞임 | `font-variant-numeric: tabular-nums`, 우측 정렬 원화 열, `1,234,000원`, `2026. 12. 20. 14:32`, `010-4821-7350` | `kr-saas-dashboard`, `toss-clean-ui`, `kr-checkout-ui` |
| **서구권 보라색 그라데이션** | `#7c3aed → #3b82f6` 히어로 그라데이션, 다중 컬러 글로우, 이모지 뱃지 템플릿 | 한 액센트 한국형 팔레트: `#F2F4F6` 위 토스 블루 `#3182F6`, 네이버 그린 `#03C75A`, 네이비+에메랄드, 종이빛+테라코타. 정치색 빨강·파랑 배제 | 전 스킬 8종 |
| **틀린 카카오/네이버 버튼** | 카카오 `#FFE812` r4에 흰 글씨, 네이버 로그인을 브랜드 `#03C75A`나 `#00DE5A`로 만들고 흰 라벨 | 카카오 `#FEE500` · 라벨 `#191919` · r12, 네이버 로그인 **지정색 `#03A94D`** · 흰 라벨 · r8, `#00DE5A` CTA는 **검정** 라벨 | `kr-social-auth`, `kr-checkout-ui` (+ `kr_lint` KR104) |
| **PPT 줄글 나열** | 글머리표만 쌓인 슬라이드, 10pt 다섯 줄 문단, 결론 없는 제목 | 16:9(1280×720) 액션 타이틀 24–28pt → 핵심 요약 콜아웃 바 → 2/3단 비교 카드 → 36–48pt KPI 숫자 박스 → 도입 전·후 비교 표 | `kr-proposal-pptx` |
| **피그마 `position:absolute` 남발** | 모든 레이어가 `position:absolute; left:137px; top:42px`, 3px 오프그리드 간격, 토큰 없음 | Auto Layout → Flex/Grid, 4/8px 그리드, Figma Variables → `--kr-*` CSS 토큰, 390px WCAG AA 체크리스트 | `figma-to-kr-ui` |

리뷰에서 걸러 내기엔 이미 늦습니다. `python3 scripts/kr_lint.py`가 HTML 파일 하나하나에
5가지 자동 검사(KR101–KR105)를 돌립니다 — 오류가 있으면 종료 코드 `1`, CI 연동은 `--json`.
자세한 내용은 [`kr_lint.py`](#kr_lintpy--한국형-ui-린터)를 보세요.

---

## 포함된 스킬 & 디자인 시스템

| 스킬 | 종류 | 이럴 때 | 들어 있는 것 | 파일 |
|---|---|---|---|---|
| **`figma-to-kr-ui`** | `SKILL.md` | Figma MCP·링크·노드 JSON의 프레임을 한국형 프로덕션 UI 코드로 변환 | 공식 Figma MCP, `cursor-talk-to-figma-mcp`, `figwright` 입력 방법론, Pretendard/Noto Sans KR/Spoqa CDN 매핑, `keep-all` + `tabular-nums` + `-0.02~-0.03em` 자간, Figma Variables → `--kr-*` 토큰, 4/8px 그리드, Auto Layout → Flex/Grid (`position:absolute` 금지), 금액·날짜·전화번호·빈 상태 한국식 포맷, 390px WCAG AA 체크리스트 | [`SKILL.md`](skills/figma-to-kr-ui/SKILL.md) · [미리보기](examples/figma-to-kr-ui.png) |
| **`toss-clean-ui`** | `DESIGN.md` | 한국형 핀테크 앱, 금액·데이터 화면, 깔끔한 제품 UI | 쿨그레이 캔버스(`#F2F4F6`), 그림자·테두리 없는 흰색 24px 카드, `1,234,000원` 표기, 평면 헤더 아이콘, 언더라인 탭, 컬러 이모지 카테고리, 슬림 캡슐 차트, 54px 플로팅 CTA, Pretendard 700/500 대비, CSS 토큰 | [`DESIGN.md`](skills/toss-clean-ui/DESIGN.md) · [미리보기](examples/toss-clean-ui.png) |
| **`editorial-card-news`** | `SKILL.md` | 인스타·소셜 카드뉴스, 4:5 정보 슬라이드 | 1080×1350 결과물 규격, 슬라이드당 한 메시지 규칙, 정치색 빨강·파랑을 피한 중립 에디토리얼 팔레트, 체크리스트·표 레이아웃, 한국어 카피 규칙, HTML 시작 템플릿, 배포 전 체크리스트 | [`SKILL.md`](skills/editorial-card-news/SKILL.md) · [미리보기](examples/editorial-card-news.png) |
| **`seongsu-pop-landing`** | `DESIGN.md` | 팝업스토어, 전시, 크리에이터 스튜디오, 런칭 랜딩 | 따뜻한 종이빛 배경, 큰 검정 디스플레이 타이포, 12컬럼 에디토리얼 그리드, 그림자 대신 헤어라인 구분선, 모바일 하단 고정 CTA, 프로그램 표·예약 폼, 모션·접근성 규칙 | [`DESIGN.md`](skills/seongsu-pop-landing/DESIGN.md) · [미리보기](examples/seongsu-pop-landing.png) |
| **`kr-proposal-pptx`** | `SKILL.md` | 한국 기업 제안서·보고서, 스타트업 IR 피치덱, 세미나 발표 장표 | 16:9(1280×720 / 1920×1080) 장표 해부도 — 액션 타이틀 24~28pt → 핵심 요약 콜아웃 바 → 2/3단 비교 카드·KPI 숫자 박스 36~48pt → 출처·페이지 번호, Pretendard·`keep-all`·`tabular-nums`, `#0F172A`/`#1E293B` 네이비 + 에메랄드/시안/인디고 포인트 1색(정치색 빨강·파랑 배제), 표·차트 규격, HTML 슬라이드 덱 → Playwright PDF, `python-pptx` 네이티브 `.pptx` 생성 헬퍼(한글 `a:ea` 폰트·표 테두리), 배포 전 체크리스트 | [`SKILL.md`](skills/kr-proposal-pptx/SKILL.md) · [미리보기](examples/kr-proposal-pptx.png) |
| **`kr-saas-dashboard`** | `SKILL.md` | 한국형 B2B SaaS 어드민·백오피스·정산·매출 대시보드, 해외 Tailwind/Shadcn 어드민 템플릿의 한글·원화 깨짐 수정 | 해외 템플릿 깨짐 원천 방지(`keep-all`, `tabular-nums` 우측 정렬 원화 열, 안 꺾이는 상태 뱃지, `table-layout: fixed` + `<colgroup>`), Slate 중립 + 에메랄드/앰버/인디고 의미색(정치색 빨강·파랑 배제), 앱 셸(240px 사이드바 + 60px 탑바), KPI 카드 4개(전월 대비 증감 뱃지), 정산·매출 추이 누적 차트 + 정산 현황 요약, 한국형 데이터 표(체크박스·사업자/서비스명+사업자등록번호·정산 상태 뱃지·`12,450,000원` 금액·처리일시·관리 액션), 한국식 포매터, Tailwind/Shadcn 매핑, 1440×900 Playwright 캡처 체크리스트 | [`SKILL.md`](skills/kr-saas-dashboard/SKILL.md) · [미리보기](examples/kr-saas-dashboard.png) |
| **`kr-checkout-ui`** | `SKILL.md` | 한국형 주문서·결제·주문 완료·주문 상세/배송조회(2025–26 네이버페이·네이버쇼핑 실제 화면 대조) — 모바일 390~430px 1열 + 데스크톱 2열 | `#F5F6F8` 캔버스 위 섹션 제목(17px) + 흰 카드 12px, 브랜드 그린 `#03C75A`(마크·라디오·체크)와 `#00DE5A` 결제 버튼(**검정 라벨**), `#DEF9E6` 보조 버튼(`전액사용`·`구매확정`), `#09AA5C`/`#007A34` 딥 그린, 틸 `#00A4A4` G pay 머니 박스 1개; 주문상품+즉시할인 라디오+주문금액 스트립, 배송지+배송 요청사항 셀렉트, 포인트 사용, 44px 플랫 결제수단 라디오 행, 하단 2단 결제 버튼, 주문 완료 화면, 주문 상세 카드·소프트 그린 배너·회색 버튼 그리드, 배송 타임라인(활성/완료/예정), `tabular-nums` 우측 정렬 원화, `keep-all`, 실측 대비표, Tailwind 매핑, Playwright 캡처 체크리스트 | [`SKILL.md`](skills/kr-checkout-ui/SKILL.md) · [미리보기](examples/kr-checkout-ui.png) |
| **`kr-social-auth`** | `DESIGN.md` | 한국형 소셜 로그인(카카오·네이버·Apple·토스)과 약관 동의 바텀시트, 데스크톱 로그인 모달 — 공식 디자인 가이드 1:1 대조 | 카카오 `#FEE500`·`#191919`·r12 고정, 네이버 로그인 **지정색 `#03A94D`**·흰 N 16px 이상·간격 8px·r8(브랜드 `#03C75A`와 구분), Apple `#000000`·`Apple로 로그인`·제목 높이의 43%(한글 광학 보정 17px), `최근 로그인` 말풍선 툴팁, `전체 동의`·`[필수]`/`[선택]` 44px 체크리스트·`›` 약관 보기·혼합/비활성/활성 CTA 상태, 56px r16 CTA, 440px 데스크톱 모달, 대비표, Tailwind 매핑, 검증 체크리스트 | [`DESIGN.md`](skills/kr-social-auth/DESIGN.md) · [미리보기](examples/kr-social-auth.png) |

### 어떤 걸 골라야 할까요?

- **Figma 프레임을 한국형 화면·컴포넌트 코드로 바꿀 때** → `figma-to-kr-ui`
- **한국형 앱 화면이나 대시보드를 만들 때** → `toss-clean-ui`
- **인스타에 올릴 정보성 카드뉴스를 만들 때** → `editorial-card-news`
- **오프라인 행사·팝업·스튜디오를 홍보할 때** → `seongsu-pop-landing`
- **한국 기업 제안서·보고서·IR 피치덱·발표 장표를 만들 때** → `kr-proposal-pptx`
- **한국형 어드민·백오피스·SaaS 대시보드를 만들거나 해외 어드민 템플릿의 한글·원화 깨짐을 고칠 때** → `kr-saas-dashboard`
- **한국형 주문서·결제·배송조회(네이버 스타일) 화면을 만들 때** → `kr-checkout-ui`
- **카카오·네이버·Apple 소셜 로그인 버튼과 약관 동의 바텀시트·로그인 모달을 만들 때** → `kr-social-auth`

---

## 복붙 1프롬프트 레시피

스킬을 설치한 뒤 Claude Code, Codex, Cursor, Antigravity, Gemini CLI, ChatGPT에 한 줄만
붙여넣으면 됩니다.

**`figma-to-kr-ui`** — Figma 프레임 → 한국형 프로덕션 UI

```text
figma-to-kr-ui 스킬로 이 Figma 프레임을 390px 한국형 프로덕션 화면으로 변환해줘. Variables는 --kr-* 토큰으로 매핑하고, Auto Layout은 position:absolute 없이 flex/grid로 바꾸고, keep-all + tabular-nums를 적용하고, 금액·날짜·전화번호를 한국식으로 포맷해줘.
```

**`toss-clean-ui`** — 토스급 핀테크 화면

```text
toss-clean-ui로 모바일 우선 소비 요약 화면을 만들어줘. #F2F4F6 캔버스, 그림자 없는 흰색 24px 카드, 1,234,000원 고정폭 숫자, 언더라인 탭, 54px 하단 고정 CTA를 지켜줘.
```

**`editorial-card-news`** — 1080×1350 인스타 카드뉴스

```text
editorial-card-news 스킬로 아래 사실 5개를 6장짜리 1080×1350 한국어 카드뉴스로 만들어줘. 슬라이드당 메시지 하나, 따뜻한 종이빛 팔레트, 청록 체크 표시, 앰버 강조 한 곳만 써줘.
```

**`seongsu-pop-landing`** — 팝업·전시 랜딩페이지

```text
seongsu-pop-landing으로 팝업스토어 랜딩페이지를 만들어줘. 따뜻한 종이빛 배경, 큰 검정 한글 디스플레이 타이포, 헤어라인 구분선, 프로그램 표, 모바일 하단 고정 예약 CTA를 넣어줘.
```

**`kr-proposal-pptx`** — 16:9 한국형 제안서 장표

```text
kr-proposal-pptx 스킬로 16:9 한국형 제안서 덱을 만들어줘. 결론 한 줄 액션 타이틀, 핵심 요약 콜아웃 바, 3단 전략 비교 카드, 36~48pt KPI 숫자 박스, 도입 전·후 비교 표를 넣고 HTML 슬라이드와 네이티브 .pptx로 내보내줘.
```

**`kr-saas-dashboard`** — 한국형 B2B 어드민·정산 대시보드

```text
kr-saas-dashboard로 한국형 B2B 정산 대시보드를 만들어줘. 240px 사이드바, 증감 뱃지가 있는 KPI 카드 4개, tabular-nums 우측 정렬 원화 열, 줄바꿈 안 되는 상태 뱃지, table-layout: fixed를 지켜줘.
```

**`kr-checkout-ui`** — 네이버 스타일 주문서·결제·배송조회

```text
kr-checkout-ui 스킬로 390px 네이버 스타일 주문서 → 결제 → 주문 완료 흐름을 만들어줘. #F5F6F8 캔버스, 흰 카드 12px, 검정 라벨의 #00DE5A 결제 버튼, G pay 포인트 박스, 배송 타임라인을 넣어줘.
```

**`kr-social-auth`** — 카카오·네이버·Apple 로그인 + 약관 바텀시트

```text
kr-social-auth로 한국형 소셜 로그인 화면을 만들어줘. 카카오 #FEE500/#191919 r12, 네이버 로그인 지정색 #03A94D r8, Apple #000000 43% 타이틀, 최근 로그인 툴팁, 44px 약관 동의 바텀시트를 지켜줘.
```

---

## `kr_lint.py` — 한국형 UI 린터

`scripts/kr_lint.py`는 AI 코딩 에이전트가 한국형 HTML에서 흔히 저지르는 실수를 잡아 주는
의존성 없는 Python 3 검사기입니다(표준 라이브러리만 사용). `<style>` 블록, 인라인 스타일,
CSS 변수(`var(--x)`)를 해석해 클래스로 칠한 버튼의 실제 색까지 확인합니다.

| 규칙 | 검사 | 실패 조건 |
|---|---|---|
| **KR101** | `keep-all` | 한국어 페이지에 `word-break: keep-all`이 없거나 `break-all` 선언(한글 어절 중간 끊김) |
| **KR102** | `tabular-nums` | `N원` / `N%` / `N건` 수치가 있는데 `font-variant-numeric: tabular-nums` 또는 `tnum` 미선언 |
| **KR103** | AI slop | 보라색 그라데이션(`#7c3aed`/`#8b5cf6` + `#3b82f6` 조합), 단독 바이올렛 팔레트, 컬러 글로우 `box-shadow`(blur ≥ 24px), 4겹 이상 그림자 스택 |
| **KR104** | brand spec | 카카오 버튼이 `#FEE500`/`#191919`가 아님, 네이버 로그인이 지정색 `#03A94D` 대신 `#03C75A`/`#00DE5A`, `#00DE5A` 결제 CTA에 밝은 라벨 |
| **KR105** | Korean font | `<html lang>` 누락 또는 `ko`가 아님, Pretendard 등 한국어 웹폰트 미선언 |

```sh
python3 scripts/kr_lint.py                  # 기본값: examples/*.html
python3 scripts/kr_lint.py src/checkout.html
python3 scripts/kr_lint.py "src/**/*.html" --json
python3 scripts/kr_lint.py page.html --quiet   # 실패 파일과 요약만 출력
```

`examples/kr-social-auth-demo.html` 실행 결과 예시:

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

- 대상: 데모 HTML 8개 + `examples/index.html` = **9 files · 0 errors · 0 warnings**.
- 종료 코드: `0` = 오류 없음(경고 허용), `1` = 오류 있음, `2` = 파일 없음/사용법 오류.
- `--json`은 CI용으로 `{ tool, version, files: [{ path, results: [{ code, label, status, detail, hints }] }], summary }`를 출력합니다.
- 검사 대상 페이지의 독자가 한국어이므로 규칙 설명·힌트는 한국어로 출력합니다.

---

## `AGENTS.md` vs `DESIGN.md` vs `SKILL.md`

| 파일 | 누가 읽나 | 무엇을 정의하나 | 이 저장소에서는 |
|---|---|---|---|
| `AGENTS.md` | 코딩 에이전트 | 프로젝트를 **어떻게 만드는지** — 명령, 구조, 저장소 규칙 | 이미 프로젝트에 있는 것을 씁니다 |
| `DESIGN.md` | 디자인 에이전트 | 프로젝트가 **어떻게 보여야 하는지** — 토큰, 타입 스케일, 간격, 컴포넌트, 해도 되는 것/안 되는 것 | `toss-clean-ui`, `seongsu-pop-landing`, `kr-social-auth` |
| `SKILL.md` | 에이전트 워크플로 | 반복 가능한 작업을 **어떻게 처리하는지** — 입력 → 하드 룰 → 결과물 규격 → 배포 전 체크리스트 | `editorial-card-news`, `figma-to-kr-ui`, `kr-proposal-pptx`, `kr-saas-dashboard`, `kr-checkout-ui` |

셋은 경쟁하지 않습니다. `AGENTS.md`가 코드베이스가 돌아가는 방식을 알려 주고,
`DESIGN.md`가 화면이 어떻게 보여야 하는지 알려 주며, `SKILL.md`는 파일 하나만으로 부족할 때
작업 흐름 전체를 묶어 줍니다. 이 저장소의 모든 파일은 순수 마크다운입니다 — 빌드 단계도,
JSON 스키마도 없습니다.

- **`DESIGN.md`** — 에이전트가 읽는 마크다운 디자인 시스템. 컬러·타입 스케일·간격·컴포넌트·
  해도 되는 것/안 되는 것까지 담았습니다.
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

**OpenAI Codex**, **ChatGPT**, **Claude Code**, **Cursor**, **Antigravity**, **Gemini CLI** 등 마크다운을
읽을 수 있는 에이전트라면 모두 동작합니다.

### 방법 B — `SKILL.md` 에이전트 스킬로 쓰기

스킬 CLI로 한 번에 설치합니다.

```bash
npx skills add pyojeonglim/kr-design-skills
```

또는 저장소를 클론해 에이전트의 skills 디렉터리에 복사합니다.

```bash
git clone https://github.com/pyojeonglim/kr-design-skills.git
```

#### 에이전트별 설치 옵션

<details>
<summary><b>Claude Code</b> — <code>.claude/skills/</code>(프로젝트) 또는 <code>~/.claude/skills/</code>(개인)</summary>

```bash
mkdir -p .claude/skills
cp -r kr-design-skills/skills/* .claude/skills/
```

스킬 CLI로도 설치할 수 있습니다: `npx skills add pyojeonglim/kr-design-skills`.
그다음 이렇게 요청하세요: `editorial-card-news 스킬로 아래 사실 5개를 6장짜리 한국어 카드뉴스로 만들어줘.`

</details>

<details>
<summary><b>Codex</b> — <code>.agents/skills/</code>(프로젝트) 또는 <code>~/.agents/skills/</code>(개인)</summary>

```bash
mkdir -p .agents/skills
cp -r kr-design-skills/skills/* .agents/skills/
```

Codex는 실행 위치부터 저장소 루트까지의 `.agents/skills/`를 찾고, 예전 `~/.codex/skills/`도
계속 읽습니다. 또는 `npx skills add pyojeonglim/kr-design-skills`.

</details>

<details>
<summary><b>Cursor</b> — <code>.cursor/skills/</code>(프로젝트) 또는 <code>~/.cursor/skills/</code>(개인)</summary>

```bash
mkdir -p .cursor/skills
cp -r kr-design-skills/skills/* .cursor/skills/
```

Cursor는 호환을 위해 `.agents/skills/`, `.claude/skills/`, `~/.agents/skills/`도 읽습니다.
프로젝트 규칙을 선호하면 같은 폴더를 `.cursor/rules/`에 두거나 프로젝트 규칙에서 파일을
참조하게 하면 됩니다.

</details>

<details>
<summary><b>Antigravity</b> — <code>.agents/skills/</code>(워크스페이스 기본) 또는 <code>~/.agents/skills/</code>(전역)</summary>

```bash
mkdir -p .agents/skills
cp -r kr-design-skills/skills/* .agents/skills/
```

Antigravity는 기본적으로 `.agents/skills/`를 읽으며 예전 `.agent/skills/`도 지원합니다.
전역 스킬 폴더는 `~/.agents/skills/` 또는 `~/.gemini/config/skills/`(우선 적용)입니다.

</details>

<details>
<summary><b>Gemini CLI</b> — <code>.gemini/skills/</code>(워크스페이스) 또는 <code>~/.gemini/skills/</code>(사용자)</summary>

```bash
mkdir -p .gemini/skills
cp -r kr-design-skills/skills/* .gemini/skills/
```

Gemini CLI는 `.agents/skills/` 별칭도 찾습니다. GitHub에서 스킬 하나만 설치하려면
`gemini skills install https://github.com/pyojeonglim/kr-design-skills --path skills/kr-checkout-ui --consent`를
실행하고, `/skills list`로 확인합니다.

</details>

<details>
<summary><b>그 밖의 에이전트 (skills CLI)</b> — <code>npx skills add pyojeonglim/kr-design-skills</code></summary>

skills CLI가 안내하는 에이전트를 선택하면 이 저장소의 모든 스킬이 설치됩니다. 프로젝트
루트에서 실행하면 프로젝트 범위, 전역 플래그를 붙이면 개인 범위로 설치됩니다.

</details>

### 방법 C — 클론해서 구경하기

```bash
git clone https://github.com/pyojeonglim/kr-design-skills.git
cd kr-design-skills
```

브라우저로 [`examples/index.html`](examples/index.html)을 열면 8개 스킬을 카드 그리드로 한눈에
미리 보고 클릭해 열 수 있는 쇼케이스가 나옵니다. `examples/*-demo.html`을 직접 열어도 됩니다.
`python3 scripts/kr_lint.py`로 모든 데모를 로컬에서 검증할 수 있습니다.

---

## 파일 구성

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
5. `examples/<이름>-demo.html`을 추가하고 `python3 scripts/kr_lint.py examples/*.html`을 돌려 오류 0으로 통과시킵니다.
6. 어떤 한국형 UI 문제를 푸는 스킬인지 한 줄 설명과 함께 PR을 올립니다.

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
