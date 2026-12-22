# claude-agent-mcp

Codex와 Claude Code가 잘하는 일을 나눠 맡게 하는 Codex 플러그인이다. Codex는 계산·실행·구현·파일 제작을, Claude는 설명·검토·구상·설계·글쓰기를 맡는다. 설치하면 분장 스킬(`work-division`)과 `claude -p`를 감싼 MCP 도구가 Codex에 등록된다.

## 준비

- Python 3.10 이상
- Claude Code 설치 및 로그인

## 설치

1. 마켓플레이스 등록
   ```
   codex plugin marketplace add chaerinryu/claude-agent-mcp
   ```
2. 플러그인 설치
   ```
   codex plugin add claude-agent@claude-agent-mcp
   ```
3. Codex를 다시 시작하고 `$claude-agent:setup` 실행
   - 가상환경(`~/.claude-agent-mcp/venv`)을 만들고 패키지를 설치한다.
   - 명령마다 샌드박스 밖 실행 허용을 물으면 허용한다.
4. Codex를 다시 시작하고 `/mcp`에서 `claude-agent: connected` 확인

## 사용법

Codex에 평소처럼 작업을 요청하면, Codex가 `work-division` 스킬의 분장표를 보고 자기 몫은 직접 하고 Claude 몫은 아래 도구로 넘긴다.
분장을 명시하고 싶으면 `$claude-agent:work-division` 또는 "클로드랑 나눠서 해줘"라고 요청한다.

### Claude 도구

| 도구 | Claude가 맡는 일 | 파일 수정 | 허용 확인 | 기본 모델 |
|---|---|---|---|---|
| `claude_explain` | 풀이 논리 설명, 물리적 의미 해석, 실험·해석 결과 해석·고찰, 논문 요약·비교 | 안 함 | 자동 | opus |
| `claude_review` | 알고리즘·계산 방식·스크립트 검토, 오류 원인 추론, 논리적 모순·누락 검토, CFD·FEA 설정 검토, 도면 검토 | 안 함 | 자동 | opus |
| `claude_ideate` | 다양한 접근법 제안, DOE 인자 선정 | 안 함 | 자동 | opus |
| `claude_design` | 코드·프로젝트·UI·스크립트 설계, 해석 자동화 매크로 설계, 3D 모델 설계 의도 정리 | 함 | 호출마다 | opus |
| `claude_write` | 문장 구성·논리 전개, 문체 조절·퇴고, PPT 스토리·발표 흐름, 내용 구성·교정, 학회 논문 | 함 | 호출마다 | sonnet |
| `ask_claude` | 분장표에 없는 그 밖의 요청 | 함 | 호출마다 | opus |

도구마다 `model` 인자로 모델을 바꿀 수 있다(`fable`, `opus`, `sonnet`, `haiku` 또는 전체 이름). Codex에 "클로드 fable로 검토해줘"처럼 요청하면 된다.

### 분장표

| 분야 | Codex | Claude | 담당 |
|---|---|---|---|
| 수학 문제 풀이 | 수식 계산·수치 검증 | 풀이 논리·과정 설명 | Codex |
| 공학 문제 풀이 | 공식 적용·단위 계산 | 물리적 의미 해석 | Codex |
| Python 코딩 | 구현·실행·오류 수정 | 코드 설계·구조 개선 | 공동 |
| MATLAB 코딩 | 수치해석·그래프 구현 | 알고리즘 검토 | Codex |
| 대규모 프로젝트 | 기능 구현·테스트 | 전체 구조 분석·설계 | 공동 |
| 디버깅 | 직접 실행·수정 | 오류 원인 추론 | 공동 |
| 보고서 작성 | 데이터 정리·파일 제작 | 문장 구성·논리 전개 | Claude |
| 자연스러운 글쓰기 | 체계적인 내용 구성 | 문체 조절·퇴고 | Claude |
| 논문 읽기 | 수식·데이터 분석 | 긴 내용 요약·비교 | Claude |
| PPT 제작 | 실제 PPT 파일·도표 제작 | 스토리 구성·발표 흐름 | 공동 |
| 엑셀 제작 | 수식·그래프·자동화 | 계산 방식 검토 | Codex |
| PDF 제작 | 레이아웃 구현·출력 | 내용 구성·교정 | Codex |
| 웹사이트 제작 | 기능 구현·동작 검증 | UI 디자인·구조 설계 | 공동 |
| 실험 데이터 분석 | 회귀분석·통계·시각화 | 결과 해석·고찰 | 공동 |
| 아이디어 구상 | 구현 가능성 분석 | 다양한 접근법 제안 | Claude |
| 컴퓨터 자동화 | 프로그램 조작·작업 실행 | 스크립트 설계·검토 | Codex |
| 결과물 검수 | 수치·실행 결과 검증 | 논리적 모순·누락 검토 | 공동 |

기계공학(연료전지·수전해, 차체·구조, 열유체, CFD) 작업:

| 분야 | Codex | Claude | 담당 |
|---|---|---|---|
| CFD 해석 설정 | 케이스·메시 작성, 해석 실행 | 물리 모델·경계조건·수렴 기준 검토 | 공동 |
| CFD·FEA 후처리 | 결과 추출·컨투어·그래프 | 현상의 물리적 해석 | 공동 |
| 격자 독립성·V&V | 격자별 해석·GCI 계산 | 검증 계획·판정 기준 검토 | Codex |
| 연료전지·수전해 성능 분석 | 분극곡선·EIS 피팅, 손실 분리 | 전기화학적 의미·열화 원인 해석 | 공동 |
| 열관리 1D 계산 | ε-NTU·LMTD 계산, 물성 조회 | 가정·상관식 적용 범위 검토 | Codex |
| 구조 해석(FEA) | 모델·하중·경계조건 구성, 해석 실행 | 경계조건 타당성, 결과 해석 | 공동 |
| 해석·CAD 자동화 | ANSYS·AutoLISP·iLogic 매크로 구현·실행 | 매크로·파이프라인 구조 설계 | 공동 |
| DOE·민감도 분석 | 실험계획·일괄 해석·회귀 | 인자 선정·결과 해석 | 공동 |
| 무차원수·차원해석 | 무차원수 계산·상관식 적용 | 지배 현상·스케일링 해석 | Codex |
| 3D 모델·도면 | Inventor(iLogic·API)·AutoCAD(AutoLISP)로 모델링·도면 출력 | 설계 의도 정리, 도면 이미지 검토 | Codex |
| 문헌 조사 | 수식·데이터 추출·재현 | 여러 논문 요약·비교 | Claude |
| 학회 논문·연구 보고서 | 그림·표 제작, LaTeX 빌드 | 구성·논리 전개·학술 문체 | Claude |
| MATLAB → Python 이식 | 코드 변환·결과 일치 확인 | 이식 구조 설계, 수치 차이 원인 검토 | Codex |

주요 소프트웨어(AutoCAD, Inventor, ANSYS, MATLAB)는 Codex가 스크립트·매크로·API(AutoLISP, iLogic, APDL·PyAnsys, `matlab -batch`)로 실행하고, Claude는 그 스크립트와 결과를 설계·검토·해석한다. 프로그램은 사용자 PC에 설치된 라이선스로 실행된다.

### 참고

- 작은 작업(몇 줄 수정, 짧은 답변)은 Codex가 위임 없이 바로 처리한다.
- Claude는 작업 폴더 안 파일만 다루고, 명령은 `python`만 실행할 수 있다(PPT·Word·Excel·차트용). 빌드·테스트 등은 Codex가 실행한다.
- 결과에 만든·고친·지운 파일 목록이 함께 온다.
- Claude 도구를 호출하면 Claude 사용량이 차감된다.

## 업데이트

Codex에서 `$claude-agent:update` 실행 → Codex를 다시 시작
