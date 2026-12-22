---
name: update
description: >
  claude-agent 플러그인을 GitHub의 최신 버전으로 업데이트한다.
  "update", "claude-agent 업데이트해줘", "플러그인 최신으로 바꿔줘"처럼 요청하면 사용한다.
  처음 설치·환경 준비에는 setup 을, Codex↔Claude 작업 분장에는 work-division 을 쓴다.
---

# claude-agent 업데이트

업데이트 절차는 스크립트 하나가 모두 처리한다. 아래 명령 **하나만** 실행하고, 절차를 PowerShell로 직접 옮겨 쓰지 않는다.

```
python "<ROOT>/scripts/update.py"
```

- `<ROOT>` = 이 SKILL.md가 있는 폴더의 두 단계 위 폴더(지금 설치된 플러그인 폴더). 경로를 그대로 넣고 따옴표로 감싼다.
- **샌드박스 밖에서 실행한다.** 권한 상승을 요청하고, 이유는 "GitHub에서 플러그인 최신 버전 내려받기 및 ~/.codex 아래 플러그인 재설치"로 적는다.
  Windows 샌드박스는 별도 계정으로 실행되어 사용자 PATH의 `python`, `codex`가 보이지 않는다.

## 결과 전달

스크립트 출력(`[claude-agent update]`로 시작하는 줄)을 사용자에게 그대로 전달한다.

- 종료 코드 0: 업데이트 완료 또는 이미 최신. 업데이트했다면 **Codex를 다시 시작해야** 적용된다고 알린다.
- 종료 코드 2: 플러그인 폴더가 사용 중이라 설치하지 못했다. 출력에 나온 수동 설치 순서를 안내한다.
- 종료 코드 1: 실패. 출력 내용을 그대로 알린다.

## 하지 않는 것

- 실패했을 때 다른 방법(스크립트 단계를 PowerShell로 다시 짜기 등)을 임의로 시도하지 않는다.
- `codex app-server daemon stop`을 실행하지 않는다. 이 스킬을 실행하고 있는 Codex가 종료된다.
- Claude 분장 도구를 호출하지 않는다.
