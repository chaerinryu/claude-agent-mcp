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

| 도구 | Claude가 맡는 일 | 파일 수정 | 허용 확인 |
|---|---|---|---|
| `claude_explain` | 풀이 논리 설명, 물리적 의미 해석, 실험 결과 해석·고찰, 논문 요약·비교 | 안 함 | 자동 |
| `claude_review` | 알고리즘·계산 방식·스크립트 검토, 오류 원인 추론, 논리적 모순·누락 검토 | 안 함 | 자동 |
| `claude_ideate` | 다양한 접근법 제안 | 안 함 | 자동 |
| `claude_design` | 코드 설계·구조 개선, 전체 구조 설계, UI·구조 설계, 스크립트 설계 | 함 | 호출마다 |
| `claude_write` | 문장 구성·논리 전개, 문체 조절·퇴고, PPT 스토리·발표 흐름, 내용 구성·교정 | 함 | 호출마다 |
| `ask_claude` | 분장표에 없는 그 밖의 요청 | 함 | 호출마다 |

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

### 참고

- 작은 작업(몇 줄 수정, 짧은 답변)은 Codex가 위임 없이 바로 처리한다.
- Claude는 작업 폴더 안 파일만 다루고, 명령은 `python`만 실행할 수 있다(PPT·Word·Excel·차트용). 빌드·테스트 등은 Codex가 실행한다.
- 결과에 만든·고친·지운 파일 목록이 함께 온다.
- Claude 도구를 호출하면 Claude 사용량이 차감된다.

## 업데이트

Codex에서 `$claude-agent:update` 실행 → Codex를 다시 시작
