# 5주차. 미션 4·5·6 렌더링 성능 진단과 최적화

## 풀이와 검증 자료

| 미션 | 풀이 | 주요 검증 |
| --- | --- | --- |
| 4. 대시보드 | [mission4.html](ppinppini/mission4.html) | Performance, Paint Flashing, 웹폰트, Reflow 통제 실험 |
| 5. 예약·영수증 | [mission5.html](ppinppini/mission5.html) | Network·Elements·클릭 타임라인, 모달 키보드, 인쇄 PDF |
| 6. 장바구니·결제 | [mission6.html](ppinppini/mission6.html) | 초기 이미지 요청, 수량 변경 페인트, 할인·결제 피드백, 캐시 |

[캡처와 상세 해석을 담은 보고서](ppinppini/report.html) · [측정 증거 폴더](ppinppini/devtools)

HTML은 저장소를 내려받아 브라우저에서 열면 된다. 외부 폰트·이미지·지도는 네트워크 연결이 필요하다. `.json.gz` 파일은 Chrome DevTools의 Performance → Load trace로 열 수 있다. 이전 보조 계측과 실제 DevTools 기록을 구분했으며, 아래 결과는 2026-12-15 로컬 단일 실험이다.

## Mission 4 — 대시보드

### 문제와 수정

- 카드 64개와 주문 4행을 유지하고 Grid·반응형 배치를 적용했다.
- 넓은 그림자와 불필요한 filter를 줄이고 전환 속성을 transform으로 한정했다. 전체 카드에 will-change를 지정하지 않았다.
- 웹폰트 swap·preconnect, 화면 밖 주문 패널의 content-visibility를 적용했다.
- 누락된 sprite 파일 의존성을 없애고 카드 높이를 확보했다.

### 실측과 해석

CPU/Network 제한 없이 동일한 창에서 아래·위 2페이지 스크롤을 기록했다. 원본 8.482초, 풀이 7.070초로 유휴 구간 길이와 실제 보이는 카드 수는 다르다.

| Main 이벤트 | 원본 | 풀이 |
| --- | ---: | ---: |
| Paint 합계 | 3.365ms / 10회 | 1.221ms / 13회 |
| Layout 합계 | 0.879ms / 4회 | 1.115ms / 6회 |

- Paint 시간은 줄었지만 횟수는 늘었다. 55~60 FPS 달성이나 Composite 전용 처리로 전환됐다는 주장은 하지 않는다.
- Paint Flashing을 켠 풀이 스크롤 순간값은 34.8 fps였다. 유휴 시간과 오버레이 영향을 포함하므로 지속 FPS로 해석하지 않는다.
- 3G/캐시 비활성화 폰트 캡처: 원본 4.54초 프레임은 텍스트가 보이지 않았고, 풀이 2.07초 프레임은 폰트 완료 전에도 텍스트가 보였다.
- 별도 통제 실험에서 같은 카드 64개의 폭을 바꾸고 동기 치수를 읽었다. 120회 × 5라운드 Layout 합계 중앙값은 inline-block 25.303ms, Grid 22.483ms였다. 순서를 번갈아 실행했으며 라운드별 역전이 있어 Grid의 보편적인 우위를 의미하지 않는다.

[원본 trace](ppinppini/devtools/mission4-base-trace.json.gz) · [풀이 trace](ppinppini/devtools/mission4-solution-trace.json.gz) · [Reflow trace](ppinppini/devtools/mission4-layout-control.json.gz)

## Mission 5 — 예약 확인과 영수증

### 요구사항 반영

- 폰트 swap·preconnect, 히어로 preload·fetchpriority=high와 이미지 크기/비율 예약.
- 썸네일 lazy·decoding=async·srcset/sizes. native lazy만으로는 4개가 미리 요청돼 IntersectionObserver로 갤러리 진입 시 src/srcset을 연결하도록 보완.
- 갤러리 content-visibility로 화면 밖 렌더링 비용 제한.
- 초기 400ms, 인쇄 350ms, 상세 300ms, 지도 250ms의 의미 없는 동기 대기 제거.
- 인쇄 로딩 문구/disabled를 먼저 표시한 뒤 프레임을 양보하고 인쇄. 복사·공유 pending 상태와 지도 로딩 안내/대체 링크 제공.
- dialog의 이름·Escape·포커스 복귀 및 Tab/Shift+Tab 순환 적용.
- 인쇄 CSS로 이미지와 조작 버튼을 숨기고 금액을 정렬. 캘린더 파일은 CRLF 줄바꿈으로 수정.

### 검증

| 항목 | 결과 |
| --- | --- |
| 초기 이미지 요청 | 5개 → 히어로 1개, 썸네일 4개는 스크롤 후 |
| CLS | 0.682066 → 0.000000 |
| LCP | 5.950초 → 7.611초 — 개선 확인 안 됨 |
| 풀이 click dispatch | 상세 2.396ms / 지도 4.047ms / 인쇄 0.403ms |
| 인쇄 PDF | 원본 3쪽 → 풀이 1쪽 |
| 기능 | 복사 완료, 토글, 상세 모달, 공유 대안, 지도, 인쇄, 캘린더 다운로드 확인 |
| 키보드 | 공유 모달 Tab 순환, Escape 닫기, 호출 버튼으로 포커스 복귀 확인 |

로드 비교는 양쪽 3G + Disable cache, CPU 제한 없음. 무작위 이미지에서 고정 seed 이미지로 바뀌어 콘텐츠·용량도 다르다. LCP를 코드 변경만으로 비교하거나 개선했다고 결론 내리지 않는다.

원본 지도 click dispatch는 251.610ms였다. 원본 상세(6,183ms)와 인쇄(7,367ms)는 alert/print 대기를 포함하므로 풀이와 직접 배수 비교하지 않는다. click dispatch는 INP가 아니며, 인쇄를 비동기로 옮겨도 PDF 생성 자체의 비용은 남는다.

클릭 비교 trace는 갤러리 진입 감지·Tab 순환·ICS 줄바꿈 최종 보완 전 기록이다. 클릭 핸들러의 동기 대기 제거는 동일하며 최종 로딩은 별도 Record and reload로 다시 확보했다. 최종 보완 후 키보드·다운로드 기능도 재검증했다.

[원본 trace](ppinppini/devtools/mission5-base-trace.json.gz) · [클릭 비교 trace](ppinppini/devtools/mission5-solution-trace.json.gz) · [최종 로드 trace](ppinppini/devtools/mission5-solution-load-trace.json.gz) · [실제 인쇄 PDF](ppinppini/devtools/mission5-receipt.pdf)

![미션 5 최종 초기 로딩](ppinppini/devtools/mission5-solution-network-initial.png)

## Mission 6 — 장바구니와 결제

### 요구사항 반영

- 상품 50개와 상품별 i×1,000원 가격 유지.
- 모든 이미지 lazy·async, 크기 120×90 및 aspect-ratio, srcset/sizes, 첫 이미지 high 힌트, 상품별 고정 seed 적용.
- 카드 content-visibility 및 예상 높이로 화면 밖 비용 제한. 캐시의 실제 사용 여부는 서버 응답을 확인.
- 수량은 120ms 디바운스 및 change 시 1~99 정수 보정. 리스트를 재생성하지 않고 합계만 갱신.
- 할인/결제 문구·disabled·aria-disabled·aria-busy를 먼저 반영하고 300/600ms 비동기 시뮬레이션. 처리 중 모든 관련 입력을 잠가 중복 처리와 금액 변경 방지.

### 검증

| 항목 | 결과 |
| --- | --- |
| 초기 상품 이미지 URL | 50 → 13개. 풀이에서 하단 버튼까지 이동한 전체 기록은 24개 |
| CLS | 0.286407 → 0.000000 |
| LCP | 450 → 535ms — 개선 확인 안 됨 |
| 풀이 click dispatch | 할인 1.189ms / 결제 1.347ms |
| 상태 표시 | 실제 녹화의 클릭 후 약 105ms/104ms 프레임에 검증 중/결제 처리 중 표시 |
| 금액 | 1,275,000 → 첫 상품 수량 2: 1,276,000 → SAVE10: 1,226,000원 |
| 캐시 | 별도 캐시 허용 재방문에서 disk cache 확인 |

양쪽 No throttling, CPU 제한 없음, Disable cache. 원본 할인/결제 click dispatch 전체 시간은 4,404ms/8,009ms이나 알림 대기가 포함된다. 원본 코드의 500/800ms 동기 대기와 긴 작업을 확인했다. 풀이 결제는 시뮬레이션으로 실제 청구하지 않는다.

Paint Flashing에서 원본의 수량 입력 시 리스트 전체 재페인트는 재현되지 않았다. 제공된 base에는 수량 입력 시 전체 리스트를 다시 만드는 핸들러가 없어 “전체 repaint 제거”로 과장하지 않는다. 순간 캡처만으로 페인트 비용 감소를 정량화하지 않는다.

[원본 trace](ppinppini/devtools/mission6-base-trace.json.gz) · [풀이 trace](ppinppini/devtools/mission6-solution-trace.json.gz) · [5·6 집계 JSON](ppinppini/devtools/mission56-metrics.json)

![할인 클릭 후 약 105ms 실제 프레임](ppinppini/devtools/mission6-coupon-filmstrip.jpg)
![결제 클릭 후 약 104ms 실제 프레임](ppinppini/devtools/mission6-pay-filmstrip.jpg)

## 풀이와 느낀 점

- 최적화 속성을 넣는 것과 실제 측정에서 개선되는 것은 다르다. lazy만으로는 근처 썸네일이 즉시 요청됐고, LCP도 이번 실험에서는 낮아지지 않았다.
- DevTools의 긴 구간에는 브라우저 대화상자 대기도 포함될 수 있다. 클릭 핸들러 시간·INP·스레드 실행 시간을 구분해야 한다.
- 이미지 크기 예약과 블로킹 제거는 각각 레이아웃 안정성과 반응성을 개선했다. 기능 검증과 성능 측정, 확인하지 못한 목표를 분리해 기록했다.

## 참고자료

- [미션 5 요구사항](https://www.inflearn.com/courses/lecture?courseId=338418&tab=curriculum&type=MISSION&unitId=340694)
- [미션 6 요구사항](https://www.inflearn.com/courses/lecture?courseId=338418&tab=curriculum&type=MISSION&unitId=340695)
- 강의에서 다운로드한 missions의 base.html·answer.html 및 직접 수집한 DevTools 기록
