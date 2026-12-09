---
name: setup
description: >
  claude-agent 플러그인을 설치한 뒤 MCP 서버(ask_claude_read, ask_claude_edit)가 쓸 가상환경과 패키지를 처음 준비하거나 다시 준비한다.
  "setup", "claude-agent 설치해줘", "MCP 환경 세팅해줘", "설치 다시 해줘"처럼 요청하면 사용한다.
  업데이트에는 update 를, 리뷰·계획·수정 작업에는 각 스킬을 쓴다.
---

# claude-agent 환경 준비

MCP 서버 등록은 플러그인 설치가 이미 했다. 이 스킬은 서버가 쓸 가상환경(`~/.claude-agent-mcp/venv`)과 패키지를 준비한다.
준비 절차는 스크립트 하나가 모두 처리한다. 아래 명령 **하나만** 실행하고, 절차를 PowerShell로 직접 옮겨 쓰지 않는다.

```
python "<ROOT>/scripts/setup.py"
```

- `<ROOT>` = 이 SKILL.md가 있는 폴더의 두 단계 위 폴더(설치된 플러그인 폴더). 경로를 그대로 넣고 따옴표로 감싼다.
- **샌드박스 밖에서 실행한다.** 권한 상승을 요청하고, 이유는 "사용자 홈 폴더에 가상환경 생성 및 패키지 다운로드, 사용자 PATH의 Python 사용"으로 적는다.
  Windows 샌드박스는 별도 계정으로 실행되어 사용자 PATH에만 있는 `python`이 보이지 않는다.
  샌드박스 안에서 `python`을 찾지 못한 것은 설치되지 않았다는 뜻이 아니다.
- 샌드박스 밖에서도 `python` 명령이 없으면 Python 3.10 이상을 설치해 달라고 알리고 멈춘다.

## 결과 전달

스크립트 출력(`[claude-agent setup]`으로 시작하는 줄)을 사용자에게 그대로 전달한다.

- 종료 코드 0: 준비 완료. **Codex를 다시 시작해야** `claude-agent` 서버가 연결되고 `/mcp`로 확인할 수 있다고 알린다.
- 종료 코드 3: 준비는 끝났지만 `~/.codex/config.toml`에 예전 방식 등록이 남아 있다.
  사용자에게 지울지 묻고, 허용하면 샌드박스 밖에서 `codex mcp remove claude-agent`를 실행한다. 그다음 Codex를 다시 시작하라고 알린다.
- 종료 코드 1: 실패. 출력 내용을 그대로 알린다.

준비가 끝나면 다음도 알린다.
- 쓸 수 있는 스킬: `claude-review`(리뷰), `claude-plan`(계획), `claude-edit`(파일 수정), `update`(업데이트)
- `ask_claude_read`(리뷰·계획)는 바로 실행되고, `ask_claude_edit`(파일 수정)은 호출마다 허용을 묻는다. 호출하면 Claude 사용량이 차감된다.

## 하지 않는 것

- 실패했을 때 다른 설치 방법(전역 pip 설치, 다른 Python 사용, 스크립트 단계를 PowerShell로 다시 짜기 등)을 임의로 시도하지 않는다.
- Python, Claude Code 자체는 설치하지 않는다.
- `.env`를 만들거나 읽지 않는다.
- `ask_claude_read`, `ask_claude_edit`을 호출하지 않는다.
