---
name: update
description: >
  claude-agent 플러그인을 GitHub의 최신 버전으로 업데이트한다.
  "update", "claude-agent 업데이트해줘", "플러그인 최신으로 바꿔줘"처럼 요청하면 사용한다.
  처음 설치·환경 준비에는 setup 을, 리뷰·계획·수정 작업에는 각 스킬을 쓴다.
---

# claude-agent 업데이트

아래 단계를 순서대로 실행한다. 단계마다 결과를 확인하고, 실패하면 그 자리에서 멈춘다.

**이 스킬의 모든 명령은 샌드박스 밖에서 실행한다.** 각 명령을 실행할 때 권한 상승(샌드박스 밖 실행)을 요청하고,
이유는 "GitHub에서 플러그인 최신 버전 내려받기 및 ~/.codex 아래 플러그인 재설치"로 적는다.

- `<ROOT>` = 이 SKILL.md가 있는 폴더의 두 단계 위 폴더(지금 설치된 플러그인 폴더)
- `<DATA>` = 환경변수 `CLAUDE_AGENT_MCP_HOME` 값, 없으면 `~/.claude-agent-mcp`
- `<VENV_PY>` = Windows는 `<DATA>\venv\Scripts\python.exe`, Mac·Linux는 `<DATA>/venv/bin/python`

**plugin.json은 반드시 아래 명령으로 읽는다.** 파일은 BOM 없는 UTF-8이라, Windows PowerShell 5.1의
`Get-Content`/`ConvertFrom-Json`으로 읽으면 한글이 깨져 JSON 파싱이 실패한다.
```
"<VENV_PY>" -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))['version'])" "<plugin.json 경로>"
```

## 0. 확인

1. `<VENV_PY>`가 없으면 아직 환경 준비 전이다. `$claude-agent:setup`을 먼저 실행하라고 알리고 멈춘다.
2. 지금 버전: 위 명령으로 `<ROOT>/.codex-plugin/plugin.json`의 `version` 값을 읽어 `<OLD>`로 기억한다.
3. 지금 패키지 목록: `<ROOT>/requirements.txt` 내용을 기억해 둔다.

## 1. 최신 버전 내려받기

```
codex plugin marketplace upgrade claude-agent-mcp
```
- 출력의 `Installed marketplace root: <MARKET>` 경로를 기억한다.
- 최신 버전: 위 명령으로 `<MARKET>/plugins/claude-agent/.codex-plugin/plugin.json`의 `version` 값을 `<NEW>`로 읽는다.
- `<NEW>`가 `<OLD>`와 같으면 "이미 최신 버전(<OLD>)입니다"라고 알리고 끝낸다.

## 2. 플러그인 다시 설치

```
codex plugin add claude-agent@claude-agent-mcp
```
- 출력의 `Installed plugin root: <NEW_ROOT>` 경로를 기억한다.
- "다른 프로세스가 파일을 사용 중"(os error 32) 오류가 나면 실행 중인 MCP 서버가 예전 플러그인 폴더를 잡고 있는 것이다.
  사용자에게 다음을 안내하고 멈춘다.
  1. Codex를 완전히 종료한다.
  2. 터미널에서 `codex app-server daemon stop` 을 실행한다.
  3. 터미널에서 `codex plugin add claude-agent@claude-agent-mcp` 를 실행한다.

## 3. 패키지 확인

`<NEW_ROOT>/requirements.txt`가 0단계에서 기억한 내용과 다를 때만 실행한다. 같으면 건너뛴다.
```
"<VENV_PY>" -m pip install -r "<NEW_ROOT>/requirements.txt"
```
- 실행 중인 서버가 쓰는 파일이 잠겨 실패하면, Codex를 종료하고 `$claude-agent:setup`을 다시 실행하라고 안내한다.

## 4. 완료 안내

사용자에게 다음을 알린다.
- `<OLD>` → `<NEW>`로 업데이트했다.
- **Codex를 다시 시작해야** 새 버전의 MCP 서버와 스킬이 적용된다. 그 전까지는 예전 서버가 돈다.

## 하지 않는 것

- `codex app-server daemon stop`을 직접 실행하지 않는다. 이 스킬을 실행하고 있는 Codex가 종료된다.
- 다른 마켓플레이스나 플러그인을 업그레이드하지 않는다.
- `ask_claude_read`, `ask_claude_edit`을 호출하지 않는다.
