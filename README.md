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

### 문서 없는 설정값의 코드 기반 설명

위키 문서가 없는 28개 설정은 `CODE_INFO`(index.html)에 코드 근거를 담고, `renderRaw()`가 문서 자리 대신 설명 페이지를 그립니다. 페이지 상단에 `위키 문서 없음` / `carrot-web 코드 기반` 배지를 표시하고, 저장 형식·코드 기본값·노출 위치·현재 파일 값·근거 경로를 보여 준 뒤 기존 설정 편집 패널을 붙입니다. 상단 바에는 `코드 설명 28`이 표시됩니다.

- Device 탭에 노출되는 5개(`LanguageSetting`, `OpenpilotEnabledToggle`, `DisengageOnAccelerator`, `IsMetric`, `LongitudinalPersonality`)는 `장치 설정(Device 탭)` → `정보`/`토글`에 있습니다.
- 나머지 23개는 `웹 메뉴에 없음`에 있습니다. 이 노드는 `sync_tree.py`가 `carrot_settings.json` menu 밖의 항목으로 다시 채웁니다.
- 기존 `문서 없는 설정값` 노드는 제거했습니다.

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
