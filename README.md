# 한국 AI 데이터센터 찾기

PeeringDB에 등록된 한국 데이터센터(`https://www.peeringdb.com/api/fac?country=KR`)를 지도와 목록으로 검색하는 단일 HTML 페이지.

- 이름·운영사·도시·주소 검색, 운영사·전력(400/480 VAC)·변전소 이중화 필터
- 전국 / 수도권 지도 (점 크기 = 연결 네트워크 수, 좌표 없는 시설은 도시 중심에 빈 점)
- **임대 가능**: 영업 연락처를 공개했거나 "임대" 버튼으로 표시한 시설
- **AI DC**: PeeringDB에 AI 여부 항목이 없어 "AI" 버튼으로 직접 표시
- **연락함**: 연락해 본 시설은 목록·지도에서 빼서 아래 "연락한 곳"에 모으고 메모를 남긴다. 임대 표시 끄기, 연락함 옮기기·되돌리기는 확인 창을 거친다.

배포본은 claude.ai 아티팩트로 올라가 있고, 임대·AI 표시는 아티팩트 공유 저장소(`lease`, `aidc`, `contacted` 컬렉션)에 저장된다.
로컬에서 `index.html`을 열면 표시는 저장되지 않는다(AI 표시만 브라우저 localStorage).

## 파일

| 파일 | 역할 |
|---|---|
| `template.html` | 페이지 원본 (`__GEO__`, `__DATA__` 자리표시) |
| `build.py` | 데이터를 넣어 `index.html` 생성 |
| `data/fac.json` | PeeringDB 응답 사본 (2026-12-14 수신, 47곳) |
| `data/skorea_provinces_geo_simple.json` | 시도 경계, 통계청 2013 ([southkorea-maps](https://github.com/southkorea/southkorea-maps)) |
| `data/marks.json` | 공유 저장소의 AI DC·임대 표시·연락 기록 사본 |
| `index.html` | 빌드 결과 |

## 데이터 갱신

```sh
curl -s -f "https://www.peeringdb.com/api/fac?country=KR" -o data/fac.json
python build.py
```

새 시설에 좌표가 없고 도시가 `build.py`의 `CITY` 표에 없으면 빌드가 KeyError로 멈춘다. 도시 중심 좌표를 표에 추가할 것.
헤더 문구 "47곳 중 43곳이 수도권에"는 `template.html`에 고정돼 있어 데이터가 바뀌면 직접 고친다.

## 표시 목록

`data/marks.json`은 공유 저장소의 `aidc`(AI DC), `lease`(임대 가능), `contacted`(연락 기록과 메모)를 내보낸 사본이다. 페이지는 이 파일을 읽지 않는다. 기록용이다. `at`은 표시한 시각(epoch ms).
