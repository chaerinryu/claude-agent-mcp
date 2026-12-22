---
name: work-division
description: >
  Codex와 Claude Code의 작업 분장표. 보고서·PPT·글쓰기·논문 읽기·설계·디버깅·코드 검토·실험 데이터 해석·아이디어 구상,
  CFD·FEA 해석 검토와 결과 해석, 연료전지·수전해 성능 분석, 열관리 계산, 3D 모델·도면, 학회 논문,
  AutoCAD·Inventor·ANSYS·MATLAB 작업처럼 Claude가 맡으면 좋은 몫이 있는 작업을 받았을 때, 어느 부분을 Codex가 직접 하고 어느 부분을 Claude 도구로 넘길지 정한다.
  "클로드랑 나눠서 해줘", "분장해서 진행해줘", "work-division" 요청에도 사용한다.
---

# Codex ↔ Claude 작업 분장

Codex는 계산·실행·구현·파일 제작을, Claude는 설명·검토·구상·설계·글쓰기를 맡는다.
작업을 받으면 아래 표에서 분야를 찾아 Codex 몫은 직접 하고, Claude 몫은 해당 도구로 넘긴다.

## 위임 원칙

- **작은 작업은 위임하지 않는다.** 몇 줄 수정, 짧은 답변, 단순 질문은 Codex가 바로 처리한다. Claude 호출은 수십 초~수 분이 걸리고 사용량이 차감된다.
- **한 번에 묶어서 넘긴다.** 같은 작업의 Claude 몫은 한 호출에 모으고, 이어지는 요청은 `resume`으로 맥락을 잇는다.
- **Codex 결과를 붙여서 넘긴다.** Claude는 python 외 명령을 실행할 수 없으므로 계산 결과·로그·출력을 `prompt`에 넣는다.
- **공학 결과는 교차 검토한다.** 해석 설정·계산 결과·결론처럼 틀리면 비용이 큰 결과는 만든 쪽이 아닌 다른 쪽이 한 번 더 본다.
- 사용자가 담당을 지정하면 표보다 사용자 지정을 따른다.

## 분장표

### 공통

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

### 기계공학 (연료전지·수전해, 차체·구조, 열유체, CFD)

| 분야 | Codex | Claude (도구) | 담당 |
|---|---|---|---|
| CFD 해석 설정 | 케이스·메시 작성, 해석 실행 | 물리 모델·경계조건·수렴 기준 검토 (`claude_review`) | 공동 |
| CFD·FEA 후처리 | 결과 추출·컨투어·그래프 | 현상의 물리적 해석 (`claude_explain`) | 공동 |
| 격자 독립성·V&V | 격자별 해석·GCI 계산 | 검증 계획·판정 기준 검토 (`claude_review`) | Codex |
| 연료전지·수전해 성능 분석 | 분극곡선·EIS 피팅, 손실 분리 | 전기화학적 의미·열화 원인 해석 (`claude_explain`) | 공동 |
| 열관리 1D 계산 | ε-NTU·LMTD 계산, 물성 조회 | 가정·상관식 적용 범위 검토 (`claude_review`) | Codex |
| 구조 해석(FEA) | 모델·하중·경계조건 구성, 해석 실행 | 경계조건 타당성, 결과 해석 (`claude_review`·`claude_explain`) | 공동 |
| DOE·민감도 분석 | 실험계획·일괄 해석·회귀 | 인자 선정·결과 해석 (`claude_ideate`·`claude_explain`) | 공동 |
| 무차원수·차원해석 | 무차원수 계산·상관식 적용 | 지배 현상·스케일링 해석 (`claude_explain`) | Codex |
| 문헌 조사 | 수식·데이터 추출·재현 | 여러 논문 요약·비교 (`claude_explain`) | Claude |
| 학회 논문·연구 보고서 | 그림·표 제작, LaTeX 빌드 | 구성·논리 전개·학술 문체 (`claude_write`, model `opus`) | Claude |
| MATLAB → Python 이식 | 코드 변환·결과 일치 확인 | 이식 구조 설계, 수치 차이 원인 검토 (`claude_design`·`claude_review`) | Codex |

### 주요 소프트웨어 (3D 모델·도면, 해석·CAD 자동화 포함)

| 소프트웨어 | Codex | Claude (도구) |
|---|---|---|
| AutoCAD | AutoLISP·스크립트(.scr) 작성과 실행, ezdxf로 DXF 생성·수정, 도면 출력 | 도면 규칙·레이어 구조 설계 (`claude_design`), AutoLISP·도면 이미지 검토 (`claude_review`) |
| Inventor | iLogic·COM API로 파라메트릭 모델·도면 생성 | 파라미터 구조·iLogic 규칙 설계 (`claude_design`)와 검토 (`claude_review`) |
| ANSYS | APDL·Fluent 저널·Workbench 스크립트·PyAnsys 작성과 실행, 결과 추출 | 해석 설정 검토 (`claude_review`), 결과 해석 (`claude_explain`), 자동화 구조 설계 (`claude_design`) |
| MATLAB | `.m` 스크립트 작성, `matlab -batch` 실행, Simulink, 그래프 | 알고리즘·수치 기법 검토 (`claude_review`), 결과 해석 (`claude_explain`) |

- 3D 모델·도면은 Codex 담당이다. Claude는 복잡할 때 설계 의도·파라미터 정리와 완성된 도면 이미지 검토만 맡는다.
- 프로그램은 사용자 PC의 라이선스로 실행된다. 샌드박스 안에서 프로그램을 찾지 못하면 샌드박스 밖 실행 허용을 요청한다.
- GUI 조작보다 스크립트·API로 처리하고 결과 파일로 확인한다. Claude에게는 스크립트·로그·결과 수치·이미지를 넘긴다.

표에 없는 작업에서 Claude 몫이 필요하면 `ask_claude`를 쓴다.

## 담당별 진행 방식

- **Codex 담당**: Codex가 끝까지 한다. 설명·검토가 가치 있을 때만 마지막에 Claude 도구를 한 번 부른다.
- **Claude 담당**: Codex가 재료(정리된 데이터, 원문, 수치)를 준비해 넘기고, Claude 결과를 받아 마무리만 한다.
- **공동**: 기본 순서는 `Claude 설계·구상` → `Codex 실행·제작` → `Claude 해석·검토`다. 다음은 예외다.
  - 디버깅: Codex 재현·로그 수집 → `claude_review`(원인 추론) → Codex 수정·재실행
  - CFD·FEA: Codex 케이스 초안 → `claude_review`(설정 검토) → Codex 해석·후처리 → `claude_explain`(결과 해석)
  - 실험 데이터·연료전지 성능: Codex 분석·피팅 → `claude_explain`(해석)
  - PPT·논문: `claude_write`(구성·본문) → Codex 파일·도표 제작 → `claude_review`(검수)

## 모델 선택

| 도구 | 기본 모델 | 바꾸는 경우 |
|---|---|---|
| `claude_explain` | `opus` | 단순 요약은 `sonnet`, 아주 가벼운 정리는 `haiku` |
| `claude_review` | `opus` | 중요한 해석 설정·설계 검토는 `fable` |
| `claude_ideate` | `opus` | — |
| `claude_design` | `opus` | 아주 크고 어려운 설계는 `fable` |
| `claude_write` | `sonnet` | 학회 논문·대외 보고서는 `opus` |
| `ask_claude` | `opus` | 작업에 맞게 |

`fable`은 가장 강력하지만 비용이 크고 느리다. 사용자가 원하거나 틀리면 비용이 큰 작업에만 쓴다.

## 도구 호출 공통

- 인자: `prompt`(맡길 내용과 Codex 결과), `cwd`(작업 폴더 절대 경로), `files`(관련 파일, 선택), `resume`(이어갈 `session_id`, 선택), `model`(선택, 비우면 기본 모델), `timeout_sec`(기본 900, 최대 1800).
- `cwd`로 드라이브 루트, 홈 폴더와 그 상위, 시스템 폴더, 인증·설정 폴더는 쓸 수 없다. 프로젝트 폴더를 지정한다.
- 읽기 도구(`claude_explain`, `claude_review`, `claude_ideate`)는 바로 실행되고, 수정 도구(`claude_design`, `claude_write`, `ask_claude`)는 호출마다 사용자 허용을 묻는다.
- 변경 확인은 작업 폴더가 git 저장소일 때만 한다(`git rev-parse --is-inside-work-tree`).
  - 수정 도구 호출 전: `git status`에 커밋하지 않은 변경이 있으면 먼저 커밋할지 묻는다.
  - 호출 후(읽기 도구 포함): `git status`·`git diff --stat`으로 바뀐 파일을 알리고, 지워진 파일은 강조한다.
  - git 저장소가 아니면 변경 확인을 하지 않는다.
- 보고할 때 어느 부분을 Codex가, 어느 부분을 Claude가 했는지 한 줄로 밝힌다.
- `is_error`가 true면 `error`/`stderr` 내용을 그대로 알린다.
