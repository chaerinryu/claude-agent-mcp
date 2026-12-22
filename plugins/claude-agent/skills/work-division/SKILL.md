---
name: work-division
description: >
  Codex와 Claude Code의 작업 분장표. 보고서·PPT·글쓰기·논문 읽기·설계·디버깅·코드 검토·실험 데이터 해석·아이디어 구상처럼
  Claude가 맡으면 좋은 몫이 있는 작업을 받았을 때, 어느 부분을 Codex가 직접 하고 어느 부분을 Claude 도구로 넘길지 정한다.
  "클로드랑 나눠서 해줘", "분장해서 진행해줘", "work-division" 요청에도 사용한다.
---

# Codex ↔ Claude 작업 분장

Codex는 계산·실행·구현·파일 제작을, Claude는 설명·검토·구상·설계·글쓰기를 맡는다.
작업을 받으면 아래 표에서 분야를 찾아 Codex 몫은 직접 하고, Claude 몫은 해당 도구로 넘긴다.

## 위임 원칙 (효율)

- **작은 작업은 위임하지 않는다.** 몇 줄 수정, 짧은 답변, 단순 질문은 Codex가 바로 처리한다. Claude 호출은 매번 수십 초~수 분이 걸리고 사용량이 차감된다.
- **한 번에 묶어서 넘긴다.** 같은 작업의 Claude 몫은 한 호출에 모아서 맡긴다. 이어지는 요청은 `resume`에 앞 호출의 `session_id`를 넣어 맥락을 이어간다.
- **Codex 결과를 붙여서 넘긴다.** Claude는 python 외 명령을 실행할 수 없다. 계산 결과, 실행 로그, 테스트 출력 등 Claude가 판단에 필요한 것은 `prompt`에 넣는다.
- 사용자가 특정 담당을 지정하면 표보다 사용자 지정을 따른다.

## 분장표

| 분야 | Codex | Claude (도구) | 담당 |
|---|---|---|---|
| 수학 문제 풀이 | 수식 계산·수치 검증 | 풀이 논리·과정 설명 (`claude_explain`) | Codex |
| 공학 문제 풀이 | 공식 적용·단위 계산 | 물리적 의미 해석 (`claude_explain`) | Codex |
| Python 코딩 | 구현·실행·오류 수정 | 코드 설계·구조 개선 (`claude_design`) | 공동 |
| MATLAB 코딩 | 수치해석·그래프 구현 | 알고리즘 검토 (`claude_review`) | Codex |
| 대규모 프로젝트 | 기능 구현·테스트 | 전체 구조 분석·설계 (`claude_design`) | 공동 |
| 디버깅 | 직접 실행·수정 | 오류 원인 추론 (`claude_review`) | 공동 |
| 보고서 작성 | 데이터 정리·파일 제작 | 문장 구성·논리 전개 (`claude_write`) | Claude |
| 자연스러운 글쓰기 | 체계적인 내용 구성 | 문체 조절·퇴고 (`claude_write`) | Claude |
| 논문 읽기 | 수식·데이터 분석 | 긴 내용 요약·비교 (`claude_explain`) | Claude |
| PPT 제작 | 실제 PPT 파일·도표 제작 | 스토리 구성·발표 흐름 (`claude_write`) | 공동 |
| 엑셀 제작 | 수식·그래프·자동화 | 계산 방식 검토 (`claude_review`) | Codex |
| PDF 제작 | 레이아웃 구현·출력 | 내용 구성·교정 (`claude_write`) | Codex |
| 웹사이트 제작 | 기능 구현·동작 검증 | UI 디자인·구조 설계 (`claude_design`) | 공동 |
| 실험 데이터 분석 | 회귀분석·통계·시각화 | 결과 해석·고찰 (`claude_explain`) | 공동 |
| 아이디어 구상 | 구현 가능성 분석 | 다양한 접근법 제안 (`claude_ideate`) | Claude |
| 컴퓨터 자동화 | 프로그램 조작·작업 실행 | 스크립트 설계·검토 (`claude_design`·`claude_review`) | Codex |
| 결과물 검수 | 수치·실행 결과 검증 | 논리적 모순·누락 검토 (`claude_review`) | 공동 |

표에 없는 작업에서 Claude 몫이 필요하면 `ask_claude`를 쓴다.

## 담당별 진행 방식

- **Codex 담당**: Codex가 처음부터 끝까지 한다. 결과의 설명·검토가 가치 있을 때만(사용자가 원하거나 결과가 복잡할 때) 마지막에 Claude 도구를 한 번 부른다.
- **Claude 담당**: Codex가 재료(데이터 정리, 원문, 수치)를 준비해 Claude 도구에 넘기고, Claude 결과를 받아 마무리(파일 형식 변환 등)만 한다.
- **공동**: 아래 순서로 주고받는다.

| 분야 | 진행 순서 |
|---|---|
| Python 코딩·대규모 프로젝트 | `claude_design`(구조 설계) → Codex 구현·테스트 → 필요하면 `claude_review` |
| 디버깅 | Codex 실행으로 재현·로그 수집 → `claude_review`(원인 추론) → Codex 수정·재실행 |
| PPT 제작 | `claude_write`(스토리·발표 흐름, 슬라이드별 메시지) → Codex .pptx·도표 제작 → `claude_review`(검수) |
| 웹사이트 제작 | `claude_design`(UI·구조) → Codex 구현·동작 검증 |
| 실험 데이터 분석 | Codex 회귀분석·통계·시각화 → `claude_explain`(해석·고찰) |
| 결과물 검수 | Codex 수치·실행 검증 → `claude_review`(논리적 모순·누락) |

## 도구 호출 공통

- `cwd`: 작업 폴더의 절대 경로. `files`: 관련 파일 경로 목록.
- 읽기 도구(`claude_explain`, `claude_review`, `claude_ideate`)는 바로 실행된다. 수정 도구(`claude_design`, `claude_write`, `ask_claude`)는 호출마다 사용자 허용을 묻는다.
- 결과의 `file_changes`로 바뀐 파일을 확인하고, `deleted`에 항목이 있거나 `warning`이 있으면 사용자에게 강조해서 알린다.
- 사용자에게 보고할 때 어느 부분을 Codex가 했고 어느 부분을 Claude가 했는지 한 줄로 밝힌다.
- `is_error`가 true면 `error`/`stderr` 내용을 그대로 알린다.
