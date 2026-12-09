# claude-agent-mcp

Codex에서 Claude Code에 코딩 작업을 맡기는 플러그인이다. 설치하면 `claude -p`를 감싼 MCP 서버(`ask_claude_read`, `ask_claude_edit` 도구)와 스킬이 Codex에 등록된다.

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

## 스킬

Codex에서 `$claude-agent:<스킬 이름>`으로 실행하거나, 아래 예시처럼 말로 요청한다.

| 스킬 | 언제 쓰나 | Claude 권한 | 허용 확인 |
|---|---|---|---|
| `claude-plan` | 코드를 바꾸기 전에 방향을 잡을 때 | 읽기 | 묻지 않음 |
| `claude-review` | 작성한 코드를 다른 시각으로 검토받을 때 | 읽기 | 묻지 않음 |
| `claude-edit` | 코드를 실제로 작성·수정하게 할 때 | 읽기·수정 | 호출마다 물음 |
| `setup` | 처음 설치한 뒤 환경을 준비할 때 | - | - |
| `update` | 플러그인을 최신 버전으로 바꿀 때 | - | - |

### claude-plan: 구현 계획·원인 분석

- 새 기능 설계, 버그 원인 분석, 리팩터링 범위 파악
- Claude가 관련 코드를 읽고 현재 구조, 단계별 계획, 수정할 파일·함수, 위험 요소와 테스트 방법을 정리한다.
- 예: `$claude-agent:claude-plan 로그인 실패 시 재시도 기능 추가 계획 세워줘`

### claude-review: 코드 리뷰

- 커밋 전 변경 사항, 특정 파일, Codex가 방금 작성한 코드 검토
- 범위를 정하지 않으면 현재 `git diff`를 대상으로 한다.
- 버그, 예외·경계 조건 누락, 보안 문제를 심각도 순으로 `파일:줄`과 함께 받는다. Codex가 각 지적이 실제 문제인지 확인해 덧붙인다.
- 예: `$claude-agent:claude-review 방금 고친 거 리뷰받아줘`

### claude-edit: 코드 작성·수정

- 기능 구현, 버그 수정, 리팩터링, 테스트 코드 작성
- 요청에 대상 파일·함수, 기대 동작, 에러·테스트 로그, 제약(건드리면 안 되는 파일 등)을 구체적으로 적을수록 결과가 좋다.
- Claude가 파일을 고치면 Codex가 `git diff`로 변경을 검토하고 테스트를 실행한다. 테스트가 실패하면 로그를 붙여 같은 세션으로 다시 맡긴다.
- `claude-plan`으로 계획을 받은 뒤 "그대로 구현해줘"라고 하면 같은 맥락으로 이어간다.
- 예: `$claude-agent:claude-edit src/auth.py 토큰 만료 시 예외 처리 추가해줘`

### 공통

- Claude는 작업 폴더 안 파일만 다루고, 명령(빌드·테스트 등)은 실행하지 못한다. 실행·검증은 Codex가 한다.
- 호출하면 Claude 사용량이 차감된다.

## 업데이트

Codex에서 `$claude-agent:update` 실행 → Codex를 다시 시작
