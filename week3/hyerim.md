# 3주차. 브라우저 생명주기와 실전 렌더링 최적화 전략

## 브라우저 생명주기

### 브라우저 생명주기 이벤트란?

HTML 파싱, 리소스 로딩, 페이지 이탈 등 문서 상태가 바뀔 때 브라우저가 발생시키는 이벤트다.

| 이벤트 | 발생 시점 | 사용 예 |
| --- | --- | --- |
| `DOMContentLoaded` | HTML 파싱과 지연 스크립트 실행이 끝났을 때 | DOM을 읽거나 초기화 |
| `load` | 스타일시트, 스크립트, 이미지 등 리소스 로딩이 끝났을 때. 지연 로딩 리소스는 제외 | 이미지까지 준비된 뒤 실행할 작업 |
| `beforeunload` | 현재 문서를 떠나기 직전 | 저장하지 않은 편집 내용이 있을 때 이탈 경고 |
| `unload` | 문서가 해제될 때 쓰던 이벤트 | 예전 코드에서 종료 시점에 사용 |

이 이벤트들을 처음 봐서 프레임워크나 라이브러리, 브라우저가 백그라운드에서 알아서 처리해 주는 줄 알았는데, 실제 코드에서 여전히 쓰이는 이벤트였다.

브라우저가 이벤트를 발생시키면, 개발자는 필요한 작업을 이벤트 핸들러로 등록해 실행한다. HTML 파싱이 끝난 뒤 DOM을 초기화할 때는 `DOMContentLoaded`, 저장하지 않은 변경이 있을 때 페이지 이탈을 경고하려면 `beforeunload`를 쓴다.

React나 Vue로 만든 SPA에서 `/products`에서 `/cart`로 이동하면, 라우터는 주소를 갱신하고 이미 열려 있는 문서에서 화면에 해당하는 DOM을 바꾼다. 브라우저가 HTML 문서를 다시 파싱하는 과정이 없어서 `DOMContentLoaded`는 다시 발생하지 않는다. 화면별 초기화는 컴포넌트가 마운트되거나 경로가 바뀌는 시점에 처리한다. `/cart`에서 새로고침하면 브라우저가 HTML 문서를 다시 불러와 파싱하므로 `DOMContentLoaded`가 다시 발생한다. [MDN History API](https://developer.mozilla.org/en-US/docs/Web/API/History_API/Working_with_the_History_API)

### `DOMContentLoaded`와 CSS 로딩

`DOMContentLoaded`는 HTML 파싱과 `defer` 및 기본 모듈 스크립트 실행이 끝난 뒤 발생한다. 이미지나 `async` 스크립트 로딩과는 독립적이다. 먼저 선언된 스타일시트 때문에 지연 스크립트 실행이 밀리면 이벤트도 늦어진다. [MDN DOMContentLoaded](https://developer.mozilla.org/en-US/docs/Web/API/Document/DOMContentLoaded_event)

### `unload`를 잘 쓰지 않는 이유

강의에서는 `unload`를 예전에는 썼지만 요즘은 잘 쓰지 않는 이벤트로 소개했다. 예전에는 문서가 사라지기 직전을 편집 내용을 저장하고, 로그를 보내고, 리소스를 정리할 마지막 기회로 봤다. 모바일에서 백그라운드 탭이 종료되면 이 이벤트가 실행되지 않을 수 있고, Chrome에서도 기본적으로 발생하지 않는다. [Chrome의 unload 지원 중단](https://developer.chrome.com/blog/unload-deprecated-in-chrome)

### `unload`에서 하던 작업은 언제 처리하나?

- **편집 내용 저장**은 문서가 사라질 때 메모리에만 있던 변경을 잃지 않으려고 마지막에 한 번 저장했다. 지금은 입력이 바뀔 때 자동 저장하고, `visibilitychange`로 문서가 `hidden`이 될 때 남은 변경을 저장할 수 있다. `beforeunload`는 미저장 변경이 있을 때 이탈을 경고하는 데 쓴다. [Chrome의 unload 대안](https://developer.chrome.com/docs/web-platform/deprecating-unload#alternatives_to_unload_events)
- **사용 로그 전송**은 페이지를 떠날 때까지의 체류 시간과 활동을 모아 한 번에 보내려고 했다. 지금은 `visibilitychange`에서 `hidden`을 확인한 뒤 `navigator.sendBeacon()`으로 소량의 로그를 전송 대기열에 넣을 수 있다. 탭 전환도 `hidden`을 일으키므로 이 신호만으로 세션 종료를 판단하기는 어렵다. [MDN sendBeacon](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon)
- **리소스 정리**는 문서를 더 이상 쓰지 않는다고 보고, 앱에서 열어 둔 연결이나 구독을 해제하려고 했다. 지금은 페이지를 떠날 때 `pagehide`에서 정리하고, 뒤로 가기로 같은 문서가 복원되어 다시 필요하면 `pageshow`에서 준비할 수 있다. [Chrome의 unload 대안](https://developer.chrome.com/docs/web-platform/deprecating-unload#alternatives_to_unload_events)

## CSS 적용과 JavaScript 실행 시점

### 첫 화면과 나머지 CSS의 로딩 시점

스타일을 받기 전에 화면을 그리면 CSS가 도착했을 때 레이아웃이나 색상이 바뀔 수 있다. 브라우저는 렌더링을 차단하는 스타일시트가 준비될 때까지 첫 화면 표시를 미룬다.

첫 화면에 필요한 스타일은 **Critical CSS**로 먼저 제공한다. 나머지 CSS도 일반적인 `<link rel="stylesheet">`로 `<head>`에 두면 브라우저가 발견하는 대로 요청한다. 현재 화면에 적용되는 스타일시트라면 브라우저는 그 파일이 준비될 때까지 첫 렌더링을 미룰 수 있다. [web.dev 나머지 CSS 지연 로딩](https://web.dev/articles/defer-non-critical-css)

예를 들어 버튼을 처음 누르면 JavaScript가 `<head>`에 `<link rel="stylesheet" href="modal.css">`를 추가한다. `href`는 파일 주소이고, 이 예시에서 요청이 시작되는 시점은 `<link>`를 추가할 때다. 로드가 끝나면 모달을 연다. [MDN link 요소](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link)

처음 받은 HTML에 있는 요소는 HTML을 파싱하면서 DOM에 들어간다. 나중에 도착한 CSS가 적용되면 브라우저는 영향을 받는 요소의 스타일을 다시 계산한다. 크기나 위치가 바뀌면 Layout(리플로우)이 필요하고, 색상만 바뀌면 Layout 없이 다시 그릴 수 있다. 모달 HTML 자체를 나중에 불러오거나 JavaScript로 요소를 만들면, 그 요소는 모달을 열 때 DOM에 추가된다. [MDN 브라우저 렌더링 과정](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work)

### `async`와 `defer`의 차이

일반 외부 스크립트는 실행이 끝나야 HTML 파싱을 재개한다. `async`와 `defer`는 둘 다 HTML을 파싱하는 동안 스크립트 파일을 받을 수 있다.

```mermaid
flowchart LR
  Async["async"] --> AsyncFetch["HTML 파싱과 다운로드 병행"]
  AsyncFetch --> AsyncRun["파일이 준비되면 실행"]

  Defer["defer"] --> DeferFetch["HTML 파싱과 다운로드 병행"]
  DeferFetch --> DeferRun["파싱이 끝난 뒤 문서 순서대로 실행"]
  DeferRun --> DCL["DOMContentLoaded"]
```

`async`는 실행 순서를 보장하지 않는다. HTML 파싱 중에 실행이 시작되면 실행이 끝날 때까지 파싱이 멈춘다. DOM을 읽거나 다른 스크립트보다 뒤에 실행해야 하는 코드는 `defer`를 사용할 수 있다.

[MDN script 요소](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script)

## Resource Hints와 Speculative Parsing

### `preload`, `prefetch`, `preconnect`의 차이

| 기능 | 미리 준비하는 것 | 사용 예 |
| --- | --- | --- |
| `preload` | 현재 페이지에서 곧 필요한 파일 | CSS를 읽어야 주소를 알 수 있는 첫 화면의 폰트 |
| `prefetch` | 이후 탐색에서 쓸 가능성이 높은 파일 | 다음 페이지의 리소스 |
| `preconnect` | 외부 출처와 연결 | 곧 요청할 외부 API 서버나 CDN |

브라우저가 일찍 발견할수록 효과가 있어 보통 `head`에 둔다. HTTP `Link` 응답 헤더로도 전달할 수 있다. 너무 많은 파일을 미리 요청하면 중요한 요청과 네트워크 대역폭을 나눠 쓰게 된다.

### 외부 API 서버에 `preconnect` 걸기

```html
<link rel="preconnect" href="https://api.example.com" crossorigin />
```

외부 API를 곧 호출할 예정이라면 브라우저가 연결을 먼저 준비할 수 있다. HTTPS에서는 프로토콜에 따라 DNS 조회, 연결 설정, TLS 협상 등이 포함된다. 실제 API 요청은 이후에 별도로 보낸다.

### Speculative Parsing이란?

HTML 파서가 스크립트를 기다리는 동안 preload scanner가 뒤쪽 HTML에서 리소스 주소를 찾아 요청을 먼저 시작할 수 있다.

```html
<script src="/slow.js"></script>
<img src="/hero.webp" alt="대표 이미지" />
```

이 예시에서는 메인 파서가 `slow.js`에서 멈춰 있어도 preload scanner가 `hero.webp`를 먼저 요청할 수 있다. `<img>`가 DOM에 추가되는 시점은 스크립트 실행이 끝나고 메인 파서가 다시 움직인 뒤다. JavaScript가 실행된 뒤에야 알 수 있는 주소는 이 방식으로 발견하기 어렵다.

## Lazy Loading

### 이미지와 JavaScript의 Lazy Loading

필요한 시점까지 리소스 로딩을 미루는 방식이다. 이미지나 iframe에 `loading="lazy"`를 지정하면 뷰포트에 가까워졌을 때 로딩한다. JavaScript는 `import()`를 호출할 때 모듈을 불러와 실행할 수 있다.

```js
button.addEventListener("click", async () => {
  const { openEditor } = await import("./editor.js");
  openEditor();
});
```

이 예시에서는 사용자가 버튼을 눌렀을 때 에디터를 불러온다. `defer`는 HTML 파싱 중에 파일을 받으면서 실행만 파싱 뒤로 미룬다.

### 웹폰트는 언제 `preload`하나?

브라우저는 `@font-face`를 읽고 해당 글꼴이 실제로 필요해졌을 때 폰트 파일을 요청한다. 첫 화면에 중요한 폰트라면 `preload`로 파일 요청을 앞당길 수 있다.

```html
<link rel="preload" href="/fonts/main.woff2" as="font" type="font/woff2" crossorigin />
```

`font-display: swap`을 쓰면 로딩 중에는 대체 폰트로 표시하고, 파일이 도착하면 웹폰트로 바꾼다. 2주차에서 본 것처럼 두 폰트의 글자 폭이 다르면 교체할 때 줄바꿈이 바뀌어 Layout Shift가 생길 수 있다.

## Virtual List

### 화면에 보이는 항목만 렌더링하기

데이터가 10,000개여도 화면에 10개가 보이고 위아래에 각각 5개를 더 그리면, DOM에는 약 20개만 유지하면 된다. 전체 목록의 높이는 확보해 스크롤바를 유지하고, 스크롤 위치에 따라 그리는 항목을 바꾼다. DOM에 올라오는 행이 줄어들면 스타일 계산, Layout, Paint 부담도 줄어든다.

### 무한 스크롤과 Virtual List의 차이

| 기법 | 하는 일 |
| --- | --- |
| 무한 스크롤 | 목록 끝에 가까워질 때 다음 데이터를 가져온다. |
| Virtual List | 화면 근처의 항목만 DOM으로 유지한다. |

두 기법을 함께 쓰면 데이터를 조금씩 가져오면서 화면에 그리는 항목 수도 제한할 수 있다.
