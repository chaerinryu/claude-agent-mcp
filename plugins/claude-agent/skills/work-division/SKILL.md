---
name: work-division
description: >
  Codex와 Claude Code의 작업 분장표. 보고서·PPT·글쓰기·논문 읽기·설계·디버깅·코드 검토·실험 데이터 해석·아이디어 구상처럼
  CFD·FEA 해석 검토·해석 결과 해석, 연료전지·수전해 성능 분석, 열관리 계산, 3D 모델·도면, 학회 논문,
  AutoCAD·Inventor·ANSYS·MATLAB 작업처럼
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
- **공학 결과는 교차 검토한다.** 해석 설정·계산 결과·결론처럼 틀리면 비용이 큰 결과는, 만든 쪽이 아닌 다른 쪽이 한 번 더 본다(Codex가 계산하면 `claude_review`, Claude가 설계하면 Codex가 실행으로 검증).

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
| CFD 해석 설정 | 케이스·메시 파일 작성, 해석 실행 | 물리 모델·난류 모델·경계조건·수렴 기준 검토 (`claude_review`) | 공동 |
| CFD·FEA 후처리 | 결과 추출·컨투어·그래프 제작 | 유동·응력·열전달 현상의 물리적 해석 (`claude_explain`) | 공동 |
| 격자 독립성·V&V | 격자별 해석·GCI 계산 | 검증 계획·판정 기준 검토 (`claude_review`) | Codex |
| 연료전지·수전해 성능 분석 | 분극곡선·EIS 피팅, 손실 분리 계산 | 전기화학적 의미·열화 원인 해석 (`claude_explain`) | 공동 |
| 열관리 1D 계산 | ε-NTU·LMTD 계산, 물성 조회(CoolProp) | 가정·상관식 적용 범위 검토 (`claude_review`) | Codex |
| 구조 해석(FEA) | 모델·하중·경계조건 구성, 해석 실행 | 하중 경로·경계조건 타당성, 결과 해석 (`claude_review`·`claude_explain`) | 공동 |
| 해석·CAD 자동화 | ANSYS(APDL·Workbench·Fluent 저널·PyAnsys), AutoLISP, iLogic 구현·실행 | 매크로·파이프라인 구조 설계 (`claude_design`) | 공동 |
| DOE·민감도 분석 | 실험계획 생성·해석 일괄 실행·회귀 | 인자 선정·결과 해석 (`claude_ideate`·`claude_explain`) | 공동 |
| 무차원수·차원해석 | 무차원수 계산·상관식 적용 | 지배 현상 판단·스케일링 해석 (`claude_explain`) | Codex |
| 3D 모델·도면 | Inventor(iLogic·API)로 모델링·도면, AutoCAD(AutoLISP·스크립트, DXF는 ezdxf)로 2D 도면 작성, STEP·DXF·PDF 출력 확인 | 설계 의도·요구사항·파라미터 구조 정리 (`claude_design`), 도면·형상 이미지 검토 (`claude_review`) | Codex |
| 문헌 조사 | 논문 속 수식·데이터 추출·재현 | 여러 논문 요약·비교, 연구 공백 정리 (`claude_explain`) | Claude |
| 학회 논문·연구 보고서 | 그림·표 제작, LaTeX 빌드 | 구성·논리 전개·학술 문체 (`claude_write`) | Claude |
| MATLAB → Python 이식 | 코드 변환·실행·결과 일치 확인 | 이식 구조 설계, 수치 차이 원인 검토 (`claude_design`·`claude_review`) | Codex |

표에 없는 작업에서 Claude 몫이 필요하면 `ask_claude`를 쓴다.

### 주요 소프트웨어 (AutoCAD, Inventor, ANSYS, MATLAB)

| 소프트웨어 | Codex | Claude (도구) |
|---|---|---|
| AutoCAD | AutoLISP·스크립트(.scr)·.NET 작성과 실행, ezdxf로 DXF 생성·수정, 도면 출력 | 도면 작성 규칙·레이어 구조 설계 (`claude_design`), AutoLISP 검토 (`claude_review`), 도면 이미지 검토 (`claude_review`) |
| Inventor | iLogic 규칙·COM API(Python win32com)로 파라메트릭 모델·도면 생성, 결과 확인 | 파라미터·형상 구조와 iLogic 규칙 설계 (`claude_design`), 규칙 검토 (`claude_review`) |
| ANSYS (Mechanical·Fluent·Workbench) | APDL·Fluent 저널·Workbench 스크립트·PyAnsys(PyMAPDL·PyFluent) 작성과 실행, 결과 추출·후처리 | 해석 설정 검토 (`claude_review`), 결과의 물리적 해석 (`claude_explain`), 자동화 구조 설계 (`claude_design`) |
| MATLAB | `.m` 스크립트 작성, `matlab -batch` 실행, Simulink 모델 조작, 그래프 출력 | 알고리즘·수치 기법 검토 (`claude_review`), 결과 해석 (`claude_explain`) |

- 이 프로그램들은 사용자 PC에 설치된 라이선스로 실행된다. Codex 샌드박스 안에서는 프로그램이나 라이선스를 찾지 못할 수 있으니, 실행이 막히면 샌드박스 밖 실행 허용을 요청한다.
- 프로그램 GUI를 직접 조작하기보다 스크립트·매크로·API로 처리하고, 결과 파일(DXF·IPT·IDW·RST·CSV·PNG)로 확인한다.
- Claude는 이 프로그램들을 실행할 수 없다. Claude에게는 스크립트·매크로 파일, 로그, 결과 수치·이미지를 넘긴다.

**3D 모델·도면은 Codex가 맡는다.** 모델링과 도면 출력은 스크립트를 실행하고 결과 파일(STEP·DXF·PNG)을 확인해야 하는 작업이라 실행 환경이 있는 Codex가 한다. Claude는 시작 전 설계 의도·제약 정리와, 완성된 도면·렌더링 이미지 검토만 맡는다.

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
| CFD·FEA 해석 | Codex 케이스 초안 → `claude_review`(설정 검토) → Codex 해석 실행·후처리 → `claude_explain`(결과 해석) |
| 연료전지·수전해 성능 분석 | Codex 분극곡선·EIS 피팅·손실 분리 → `claude_explain`(전기화학적 의미·열화 원인) |
| 해석·CAD 자동화 | `claude_design`(구조·파라미터 정의) → Codex 매크로 구현·실행 → 필요하면 `claude_review` |
| DOE·민감도 분석 | `claude_ideate`(인자·수준 선정) → Codex 실험계획·일괄 해석·회귀 → `claude_explain`(결과 해석) |
| 3D 모델·도면 | (복잡할 때만) `claude_design`(설계 의도·파라미터) → Codex 모델링·도면 출력 → `claude_review`(도면 이미지 검토) |
| 학회 논문 | Codex 그림·표·결과 정리 → `claude_write`(본문, model `opus`) → Codex LaTeX 빌드 → `claude_review`(최종 검수) |

## 모델 선택

도구마다 기본 모델이 있다. 작업 난도와 비용에 따라 `model` 인자로 바꾼다.

| 도구 | 기본 모델 | 바꾸는 경우 |
|---|---|---|
| `claude_explain` | `opus` | 단순 요약·대량 정리는 `sonnet`, 아주 가벼운 정리는 `haiku` |
| `claude_review` | `opus` | 중요한 해석 설정·설계 검토는 `fable` |
| `claude_ideate` | `opus` | — |
| `claude_design` | `opus` | 아주 크고 어려운 구조 설계는 `fable` |
| `claude_write` | `sonnet` | 학회 논문·대외 보고서는 `opus` |
| `ask_claude` | `opus` | 작업에 맞게 |

- `fable`은 가장 강력하지만 비용이 크고 오래 걸린다. 사용자가 원하거나 틀리면 비용이 큰 작업에만 쓴다.
- 결과의 `model`에 실제로 쓴 모델이 나온다.
- Codex 쪽도 무거운 수치 계산·해석 설정·디버깅은 상위 모델로, 일상 작업은 기본 모델로 진행하면 된다.

## 도구 호출 공통

- 인자
  - `prompt`: 맡길 내용. 대상·목적과 Codex가 낸 결과(수치·로그·출력)를 함께 적는다.
  - `cwd`: 작업 폴더의 절대 경로. Claude는 이 안의 파일만 다룬다.
  - `files`: 관련 파일 경로 목록(선택).
  - `resume`: 같은 작업을 이어갈 때 앞 호출의 `session_id`(선택).
  - `model`: `fable`·`opus`·`sonnet`·`haiku` 또는 전체 이름(선택). 비우면 위 "모델 선택"의 기본 모델.
  - `timeout_sec`: 제한 시간(초). 기본 900, 최대 1800.
- 읽기 도구(`claude_explain`, `claude_review`, `claude_ideate`)는 바로 실행된다. 수정 도구(`claude_design`, `claude_write`, `ask_claude`)는 호출마다 사용자 허용을 묻는다.
- 결과의 `file_changes`로 바뀐 파일을 확인하고, `deleted`에 항목이 있거나 `warning`이 있으면 사용자에게 강조해서 알린다.
- 사용자에게 보고할 때 어느 부분을 Codex가 했고 어느 부분을 Claude가 했는지 한 줄로 밝힌다.
- `is_error`가 true면 `error`/`stderr` 내용을 그대로 알린다.
