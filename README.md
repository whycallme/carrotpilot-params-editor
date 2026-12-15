# carrotpilot 설정 편집기 (carrotpilot-params-editor)

carrotpilot 설정(params_backup JSON)을 불러와 보고·편집·비교하고, 위키 722문서·260설정(위키 문서 232 + 코드 기반 28)을 함께 찾아보는 **단일 HTML 도구**. 위키 출처: [ajouatom/openpilot](https://github.com/ajouatom/openpilot).
빌드·설치 없이 `index.html` 하나로 동작합니다 (markdown 렌더러 `marked` 내장, 외부 CDN 없음).

## 사용법

1. `index.html` 을 브라우저로 연다 (더블클릭).
2. 왼쪽 트리에서 문서를 고르거나 상단 검색창에 키워드(한글·영문 문서명) 입력.
3. 오른쪽에 위키 본문이 표시된다. 본문은 열 때 `raw.githubusercontent.com/wiki/ajouatom/openpilot/` 에서 가져오므로 **인터넷 연결 필요**.

### 상단 버튼

| 버튼 | 기능 |
|---|---|
| 설정 JSON 열기 | 당근에서 내보낸 `params_backup*.json` 불러오기 (창에 끌어놓아도 됨) |
| JSON 저장 | 수정한 설정을 JSON 으로 저장 |
| 비교·기록 | 두 설정 JSON 비교, 설정 변경 기록·요약 |
| 모두접기 / 모두펴기 | 트리 일괄 접기·펴기 |
| ★만 보기 | 즐겨찾기한 문서만 표시 |
| ● 기본값과 다름 | 기본값과 다른 설정만 표시 |
| ◆ 수정됨 | 불러온 값에서 수정한 설정만 표시 |

가운데 구분선을 끌어 트리/본문 폭을 조절할 수 있다.

### 당근웹 설정창 설명 반영

`carrot_settings.json`의 `title`/`descr`을 `WEBDESC`(index.html)로 내장해, CarrotPilot 232개 설정 페이지 상단에 “당근웹 설정창” 패널을 추가합니다. 제목·설명·기본값/범위를 보여 주고, `descr`이 비어 있는 9개는 “당근웹 설정창에 설명이 없습니다.”로 표시합니다. 28개 RAW 페이지는 `renderRaw()`의 `당근웹 설정창` 행에서 Device 탭 5개는 “Device 탭에 표시됨”, 23개는 “표시되지 않음(내부)”을 명시합니다.

### 시트 상세 설명 (`sync_sheet.py`)

구글 시트의 `(기본)전체 파라미터`·`(부분)기술상세`를 `SHEETDESC`로 내장해 설정 페이지 맨 위에 표시합니다(시트 우선, 당근웹 설명은 접힘). 시트를 고친 뒤 `python sync_sheet.py` 를 실행하면 갱신됩니다(`openpyxl` 필요, 로컬 xlsx 경로를 인자로 줄 수도 있음).

### 문서 없는 설정값의 코드 기반 설명

위키 문서가 없는 28개 설정은 `CODE_INFO`(index.html)에 코드 근거를 담고, `renderRaw()`가 문서 자리 대신 설명 페이지를 그립니다. 페이지 상단에 `위키 문서 없음` / `carrot-web 코드 기반` 배지를 표시하고, 저장 형식·코드 기본값·노출 위치·현재 파일 값·근거 경로를 보여 준 뒤 기존 설정 편집 패널을 붙입니다. 상단 바에는 `코드 설명 28`이 표시됩니다.

- Device 탭에 노출되는 5개(`LanguageSetting`, `OpenpilotEnabledToggle`, `DisengageOnAccelerator`, `IsMetric`, `LongitudinalPersonality`)는 `당근웹 설정 > Device` → `정보`/`토글`에 있습니다. Device 탭은 정보/네트워크/토글/소프트웨어/개발자 5개 그룹으로 표시되며, 이 28개 문서에 해당하는 항목만 잎으로 둡니다(나머지 그룹은 0/안내).
- `Device` 트리의 5개 그룹(정보/네트워크/토글/소프트웨어/개발자)은 당근웹 Device 탭의 모든 항목으로 채워집니다(`DEV:` 잎). 항목을 누르면 설명 페이지가 열리고, 파라미터로 저장되는 항목은 `JSON 기록`, 실행 중 정보·동작 버튼·임시 값은 `JSON 설정에 기록되지 않는 참고 항목`으로 표시합니다. `Device 탭 전체 메뉴`(`DEVICE:`)는 전체 41개 항목을 한 페이지에 요약합니다.
- 나머지 23개는 `당근웹 설정 > CarrotPilot` 안의 `웹 메뉴에 없음`에 있습니다. 이 노드는 `sync_tree.py`가 `carrot_settings.json` menu 밖의 항목으로 다시 채웁니다.
- 기존 `문서 없는 설정값`, 최상위 `장치 설정(Device 탭)`, `설정 이해하기`/`전체 설정` 노드는 제거했습니다.
- 현재 집계: `사용 설명서` 275, `당근웹 설정` 266(설명서 5 + CarrotPilot 256 + Device 5), `CarrotPilot` 256, `Device` 5(정보 1 + 토글 4). 헤더는 `722문서 · 260설정 · 코드 설명 28`.

### 롱컨 전용 설정 표시

비롱컨(순정 SCC) 차량에서는 효과가 없는 롱컨 전용 설정 14개에 `롱컨` 태그를 붙입니다. 항목의 `롱컨` 배지를 누르면 롱컨 항목만 필터되어 보이고(다시 누르면 해제), 설정 페이지 상단에도 같은 안내가 표시됩니다.

- 주행튜닝 · 롱컨 PID: `LongTuningKpV`, `LongTuningKiV`, `LongTuningKf`, `StoppingAccel`, `VEgoStopping`, `LongActuatorDelay`
- 당근크루즈 감속: `CarrotCruiseDecel`, `CarrotCruiseAtcDecel`
- 정지·출발 · 신호정지: `StopDistanceCarrot`, `TrafficStopDistanceAdjust`, `AChangeCostStarting`, `TrafficLightDetectMode`
- 소프트홀드: `AutoCruiseControl`(소프트홀드 기능만), `SoftHoldOnCancel`

근거는 carrotpilot([ajouatom/openpilot](https://github.com/ajouatom/openpilot)) 코드와 위키이며, 판정 이유는 `index.html`의 `LONGCON` 데이터에 있다. 공짜 롱컨과 배선개조 롱컨 모두에 해당한다.

## 데이터 저장

즐겨찾기·패널 폭·불러온 설정·변경 기록은 **브라우저 localStorage / IndexedDB** 에만 저장된다 (서버 전송 없음). 브라우저 데이터를 지우면 사라지므로 중요한 설정은 `JSON 저장` 으로 따로 보관할 것.

## 구조

```
index.html   # 앱 전체 (HTML + CSS + JS + 문서 목록 데이터)
README.md
```

## 개발

- 프레임워크·빌드 단계 없음. `index.html` 을 직접 수정하고 브라우저에서 새로고침.
- 문서 목록은 `data-doc` 속성의 `button.leaf` 항목, 설정 비교 로직은 `<script>` 하단부.
- 변경은 `git commit` 으로 기록한다.

## 출처

위키 내용의 저작권은 원저작자([ajouatom/openpilot](https://github.com/ajouatom/openpilot))에 있으며, 이 저장소는 목차·검색 도구만 제공한다.
