---
name: setup
description: >
  claude-agent 플러그인을 설치한 뒤 MCP 서버(ask_claude_read, ask_claude_edit)가 쓸 가상환경과 패키지를 처음 준비하거나 다시 준비한다.
  "setup", "claude-agent 설치해줘", "MCP 환경 세팅해줘", "설치 다시 해줘"처럼 요청하면 사용한다.
  리뷰·계획·수정 작업 자체에는 사용하지 않는다.
---

# claude-agent 환경 준비

MCP 서버 등록은 플러그인이 한다. 이 스킬은 서버가 쓸 가상환경(venv)을 플러그인 밖 데이터 폴더에 만든다.
아래 단계를 순서대로 실행한다. 단계마다 결과를 확인하고, 실패하면 그 자리에서 멈춘다.
경로는 아래 값을 그대로 넣고 따옴표로 감싼다.

**이 스킬의 모든 명령은 샌드박스 밖에서 실행한다.** 각 명령을 실행할 때 권한 상승(샌드박스 밖 실행)을 요청하고,
이유는 "사용자 홈 폴더에 가상환경 생성 및 패키지 다운로드, 사용자 PATH의 Python 사용"으로 적는다.
Windows 샌드박스는 별도 계정으로 명령을 실행하므로 사용자 PATH에만 있는 `python`이 보이지 않고 `~`도 다른 폴더를 가리킨다.
샌드박스 안에서 `python`을 찾지 못한 것은 설치되지 않았다는 뜻이 아니다.

- `<ROOT>` = 이 SKILL.md가 있는 폴더의 두 단계 위 폴더(플러그인 폴더, `launch.py`와 `requirements.txt`가 있는 곳)
- `<DATA>` = 환경변수 `CLAUDE_AGENT_MCP_HOME` 값, 없으면 `~/.claude-agent-mcp` (플러그인 업데이트 후에도 남는다)
- `<VENV_PY>` = Windows는 `<DATA>\venv\Scripts\python.exe`, Mac·Linux는 `<DATA>/venv/bin/python`

## 0. 확인

1. **Python 3.10 이상**: `mcp` 2.x의 요구 사항이다. 플러그인이 `python` 명령으로 서버를 띄우므로 `python`으로 확인한다.
   - `python --version` (샌드박스 밖에서)
   - 샌드박스 밖에서도 없거나 3.10 미만일 때만 Python 3.10 이상을 설치해 달라고 알리고 멈춘다.
2. **Claude Code**: `claude --version`
   - 없으면 Claude Code를 설치하고 로그인해 달라고 알리고 멈춘다. MCP 도구가 이 명령을 실행한다.
3. `<ROOT>/launch.py`, `<ROOT>/requirements.txt`가 있는지 확인한다. 없으면 `<ROOT>`를 잘못 잡은 것이니 찾은 경로를 알리고 멈춘다.

## 1. 가상환경

`<VENV_PY>`가 이미 있으면 이 단계를 건너뛴다. 없으면 만든다.
```
python -m venv "<DATA>/venv"
```

## 2. 패키지 설치

```
"<VENV_PY>" -m pip install -r "<ROOT>/requirements.txt"
```
- 인터넷에서 패키지를 내려받으므로 Codex가 네트워크 허용을 물을 수 있다.
- 실패하면 오류 메시지의 마지막 부분을 그대로 알리고 멈춘다.

설치 확인:
```
"<VENV_PY>" -c "import mcp.server.mcpserver; print('ok')"
```

## 3. 예전 등록 정리

플러그인 이전 방식으로 `~/.codex/config.toml`에 직접 등록한 서버가 남아 있으면 같은 이름의 서버가 두 개 뜬다.
1. `~/.codex/config.toml`에 `[mcp_servers.claude-agent]` 항목이 있는지 확인한다.
2. 있으면 그 항목을 보여 주고, 지울지 사용자에게 묻는다. 허용하면 지운다.
   ```
   codex mcp remove claude-agent
   ```

## 4. 완료 안내

사용자에게 다음을 알린다.
- 준비가 끝났고, **Codex를 다시 시작해야** `claude-agent` 서버가 연결된다. `/mcp`로 확인할 수 있다.
- 쓸 수 있는 스킬: `claude-review`(리뷰), `claude-plan`(계획), `claude-edit`(파일 수정)
- `ask_claude_read`(리뷰·계획)는 바로 실행되고, `ask_claude_edit`(파일 수정)은 호출마다 허용을 묻는다.
- 호출하면 Claude 사용량이 차감된다.

## 실패했을 때

- 멈춘 단계(0~3)와 오류 메시지를 그대로 알린다.
- 다른 설치 방법(전역 pip 설치, 다른 Python 사용 등)을 임의로 시도하지 않는다.
- 다시 실행해도 안전하다. 이미 된 단계는 건너뛰거나 같은 결과로 덮어쓴다.

## 하지 않는 것

- Python, Claude Code 자체는 설치하지 않는다.
- `.env`를 만들거나 읽지 않는다.
- `ask_claude_read`, `ask_claude_edit`을 호출하지 않는다.
