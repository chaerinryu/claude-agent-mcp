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

## 업데이트

Codex에서 `$claude-agent:update` 실행 → Codex를 다시 시작
