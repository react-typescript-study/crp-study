# 3주차. 브라우저 생명주기와 렌더링 최적화

## 브라우저 생명주기 이벤트

브라우저는 페이지를 로드하고, 사용자와 상호작용하고, 페이지를 떠나는 과정에서 여러 이벤트를 발생시킨다. 필요한 자원이 준비되는 시점을 구분하면 초기화 작업을 불필요하게 늦추지 않을 수 있다.

| 이벤트 | 발생 시점과 용도 |
| --- | --- |
| `DOMContentLoaded` | HTML 파싱과 지연 스크립트 실행이 끝난 뒤 발생. DOM을 이용하는 초기화 작업에 활용 |
| `load` | 문서와 로드를 기다리는 이미지·스타일시트·iframe 등 종속 리소스의 로딩이 끝난 뒤 발생 |
| `beforeunload` | 페이지를 떠나려 할 때 저장하지 않은 변경 사항에 대한 경고에 활용 |
| `unload` | 문서가 언로드될 때 발생할 수 있으나 실행이 보장되지 않아 중요한 작업에 의존하면 안 됨 |

### DOMContentLoaded와 load의 차이

- `DOMContentLoaded`는 DOM 구조가 준비되는 시점이다. 이미지나 `async` 스크립트 로딩 완료는 기다리지 않는다
- `defer` 스크립트와 일반적인 모듈 스크립트의 다운로드·실행은 기다린다
- CSS 로딩을 직접 기다리지는 않지만, 지연 스크립트가 스타일시트를 기다리면 이벤트도 간접적으로 늦어질 수 있다
- `load`는 더 많은 리소스를 기다리므로 DOM 조작만 필요한 초기화를 여기에 연결하면 시작이 늦어진다
- 지연 로딩된 리소스는 `load`의 대기 대상에서 제외될 수 있다. 웹폰트 준비가 필요하다면 `document.fonts.ready`처럼 목적에 맞는 API로 확인한다

```javascript
document.addEventListener("DOMContentLoaded", () => {
  console.log("HTML 파싱과 DOM 준비 완료");
});

window.addEventListener("load", () => {
  console.log("문서와 load 대기 대상 리소스 로딩 완료");
});
```

→ DOM 준비와 전체 리소스 준비를 구분하고, 작업에 필요한 시점에 실행한다.

### beforeunload와 unload의 한계

`beforeunload`는 작성 중인 내용이 있을 때 이탈 경고를 띄우는 용도로 사용한다.

- 저장하지 않은 변경이 있을 때만 리스너를 등록하고, 저장 후에는 해제한다
- 경고창 표시에는 사용자 상호작용 등 브라우저 조건이 있으며, 표시 문구도 브라우저가 정한다
- 모바일 앱 강제 종료 같은 상황에서는 이벤트 자체가 발생하지 않을 수 있다

`unload` 역시 항상 실행되지 않으며, 이벤트 안에서 시작한 일반적인 네트워크 요청이 끝까지 수행된다고 보장할 수 없다. 중요한 데이터 저장을 페이지 종료 순간에만 맡기면 안 된다.

### sendBeacon으로 분석 데이터 전송하기

`navigator.sendBeacon()`은 응답을 직접 처리할 필요가 없는 소량의 분석 데이터를 비동기 POST 요청으로 보내는 데 적합하다.

강의 캡처는 `unload`에서 호출하지만, 실제로는 `visibilitychange`에서 문서가 `hidden`이 되는 시점을 활용하는 편이 권장된다.

```javascript
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "hidden") {
    navigator.sendBeacon(
      "/analytics",
      JSON.stringify({ event: "page-hidden", timestamp: Date.now() }),
    );
  }
});
```

- 반환값 `true`는 전송 큐에 들어갔다는 의미이며, 서버 수신 성공을 확인한 결과가 아니다
- `hidden`은 탭 전환에도 발생하므로 페이지 종료와 동일하게 해석하면 안 된다
- 중복 전송 가능성과 서버 측 처리도 고려해야 하며, 중요한 데이터는 사용 중에 저장한다

## 렌더링 차단 리소스와 스크립트 로딩

### CSS와 JavaScript가 로딩을 지연시키는 방식

- CSS는 화면을 그리는 데 필요한 스타일 정보를 제공하며, 렌더링을 차단할 수 있다
- HTML 파서가 일반적인 동기 `<script>`를 만나면 다운로드와 실행을 기다리느라 HTML 파싱이 멈출 수 있다
- 스크립트 실행 시간이 길면 메인 스레드를 점유해 사용자 입력과 화면 업데이트도 지연시킬 수 있다

→ 리소스를 다운로드하는 시간과 JavaScript를 실행하는 시간을 구분해서 병목을 확인한다.

### 일반 script, async, defer 비교

아래 비교는 HTML에 작성한 외부 클래식 스크립트 기준이다.

| 방식 | 다운로드 | 실행 시점 | 실행 순서 | 활용 |
| --- | --- | --- | --- | --- |
| 일반 `<script src>` | 파싱을 멈추고 다운로드를 기다릴 수 있음 | 다운로드 후 해당 위치에서 실행 | 문서 순서 | 즉시 실행이 필요한 경우 |
| `async` | HTML 파싱과 병렬 | 다운로드가 끝나 실행 가능해지면 실행. 실행 중 파싱을 막을 수 있음 | 보장하지 않음 | 다른 스크립트에 의존하지 않는 분석·광고 코드 |
| `defer` | HTML 파싱과 병렬 | HTML 파싱 완료 후, `DOMContentLoaded` 전에 실행 | 문서 순서 보장 | DOM을 사용하거나 실행 순서가 필요한 코드 |

```html
<head>
  <script src="vendor.js" defer></script>
  <script src="main.js" defer></script>
  <script src="analytics.js" async></script>
</head>
```

- `vendor.js` → `main.js` 순서로 실행한다
- `analytics.js`는 두 스크립트와의 실행 순서를 가정하면 안 된다
- `async`와 `defer`는 다운로드 대기를 줄이는 수단이며, 스크립트 실행 비용 자체를 없애지는 않는다

### body 하단 배치의 한계

스크립트를 `body` 끝에 배치하면 앞선 DOM 요소를 사용할 수 있지만, 리소스 발견 시점이 늦어질 수 있다. 브라우저의 선행 스캐너가 이를 완화할 수 있어도, 늦게 전달되거나 동적으로 삽입되는 리소스까지 모두 해결하지는 못한다.

→ DOM과 실행 순서가 필요한 외부 스크립트는 `head`의 `defer`, 독립적인 스크립트는 `async`를 고려한다.

## Speculative Parsing과 리소스 선행 탐색

브라우저는 메인 HTML 파싱이 스크립트 때문에 멈춰 있어도, 선행 스캔으로 뒤쪽 HTML에 있는 리소스를 발견하고 요청할 수 있다.

1. HTML의 토큰을 스캔해 `<link>`, `<script>`, `<img>` 등의 리소스를 찾는다
2. 발견한 리소스의 다운로드를 미리 시작한다
3. 메인 파싱이 재개되면 준비된 리소스를 활용해 대기 시간을 줄인다

- 별도의 DOM 트리를 완성하거나 스크립트를 미리 실행하는 과정은 아니다
- 브라우저 내부에서 자동으로 수행되며, 개발자가 직접 켜는 기능은 아니다
- 선행 다운로드가 가능해도 동기 스크립트의 파싱 차단 자체가 사라지는 것은 아니다

→ 브라우저가 자원을 일찍 발견할 수 있도록 중요한 리소스를 HTML에 명시하고, 필요한 곳에 리소스 힌트를 제공한다.

## preload·prefetch·preconnect

| 힌트 | 목적 | 활용 예시 |
| --- | --- | --- |
| `preload` | 현재 페이지에서 필요한 리소스를 일찍 다운로드 | 주요 이미지, 웹폰트 |
| `prefetch` | 이후 탐색에서 필요할 가능성이 있는 리소스를 미리 가져오도록 힌트 제공 | 다음 페이지의 스크립트 |
| `preconnect` | 외부 출처와의 연결 준비 | CDN·폰트 서버의 DNS 조회, TCP·TLS 연결 준비 |

```html
<head>
  <link rel="preload" href="hero.jpg" as="image" />
  <link
    rel="preload"
    href="main-font.woff2"
    as="font"
    type="font/woff2"
    crossorigin
  />
  <link rel="prefetch" href="next-page.js" />
  <link rel="preconnect" href="https://cdn.example.com" crossorigin />
</head>
```

### preload

- `as`로 리소스 종류를 알려 브라우저가 적절한 요청을 준비하도록 한다
- 다운로드를 앞당기는 것이며, 스크립트를 실행하거나 스타일시트를 적용하는 선언을 대체하지 않는다
- 웹폰트는 실제 폰트 요청과 CORS 모드를 맞추기 위해 같은 출처라도 `crossorigin`을 지정한다
- 실제로 곧 사용할 핵심 리소스에 적용한다. 너무 많이 지정하면 필요한 다른 요청과 경쟁할 수 있다

### prefetch와 preconnect

- `prefetch`는 다음 화면에 쓸 자원을 준비하는 용도이며, 브라우저 상황에 따라 수행되지 않을 수 있다
- 현재 페이지를 직접 렌더링하는 선언은 아니지만, 네트워크 자원을 쓰므로 비용이 전혀 없는 것은 아니다
- `preconnect`는 연결을 준비할 뿐 파일 자체를 다운로드하지 않는다
- 곧 요청할 출처에만 적용해 불필요한 연결을 줄인다

## crossorigin의 역할

`crossorigin`은 지원하는 요소에서 CORS 요청과 자격 증명 처리 방식을 지정한다.

| 값 | 의미 |
| --- | --- |
| `anonymous` 또는 빈 값 | CORS 요청을 사용하며, 교차 출처 요청에는 쿠키 등 자격 증명을 보내지 않음 |
| `use-credentials` | 교차 출처에도 자격 증명을 포함하는 CORS 요청 사용 |

- `anonymous`도 같은 출처 요청에서는 자격 증명을 포함할 수 있다
- 속성을 붙이는 것만으로 서버의 CORS 정책을 우회할 수 없다
- 모든 개인정보를 차단하거나 사이트 간 캐시 공유를 보장하는 속성으로 이해하면 안 된다
- 폰트 preload에서는 실제 요청과 모드를 맞춰 미리 받은 자원이 재사용되도록 하는 것이 중요하다

## iframe 지연 로딩

화면 아래에 있는 광고나 외부 콘텐츠를 처음부터 모두 로드하면 초기 네트워크·렌더링 비용이 커진다. 바로 필요하지 않은 iframe은 `loading="lazy"`로 로딩을 늦출 수 있다.

```html
<iframe
  src="https://example.com"
  title="외부 콘텐츠"
  loading="lazy"
  width="600"
  height="400"
></iframe>
```

- 브라우저가 뷰포트와의 거리 등을 기준으로 로딩 시점을 결정한다
- 반드시 화면에 보인 뒤에만 요청하는 것은 아니며, 가까워지면 미리 로드할 수 있다
- `width`·`height`로 공간을 확보해 로딩 후 화면이 밀리는 현상을 줄인다
- 초기 화면에 꼭 필요한 콘텐츠와 나중에 필요한 콘텐츠를 구분해서 적용한다

## 참고 자료

- [Notion CRP — Section 3 캡처](https://app.notion.com/p/CRP-41afa38ec9168026b81acb947d5033df)
- [MDN: DOMContentLoaded](https://developer.mozilla.org/en-US/docs/Web/API/Document/DOMContentLoaded_event)
- [MDN: sendBeacon](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon)
- [MDN: preload](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/preload)
- [MDN: crossorigin](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/crossorigin)
