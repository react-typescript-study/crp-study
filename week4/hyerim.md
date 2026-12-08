# mission 1

```html
<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>Mission 10-1</title>
    <style>
      /* 👇 전역 규칙(문제 유발): 시안과 충돌 */
      h1 {
        color: #000;
        font-size: 28px;
      }

      p {
        color: #666;
        font-size: 14px;
        line-height: 1.4;
      }

      .landing > h1 {
        color: #1e3a8a;
        font-size: 32px;
        font-weight: bold;
        margin: 0;
        margin-bottom: 16px;
      }
    </style>
  </head>
  <body>
    <main class="landing">
      <h1>서비스 오픈 예정</h1>
      <p>시안과 다르게 보이는 스타일을 DevTools로 분석하세요.</p>
    </main>
  </body>
</html>
```

## 풀이와 느낀 점

- 시안의 제목 스타일(**남색(#1e3a8a), 32px, 굵게, 아래 여백 16px**)은 원본 CSS에 지정되어 있지 않았다. 색상과 크기는 전역 `h1` 규칙에 따라 검은색과 28px로 표시됐고, 굵기와 여백에는 브라우저 기본 스타일이 적용됐다.
- 문제에서 “전역 규칙을 완전히 제거하지 않아도 되지만, **영향 범위를 안전하게 좁히는 방식**으로 해결하세요.”라고 했다. 그래서 전역 규칙을 유지하고, `.landing > h1` 선택자로 랜딩 제목에만 시안 스타일을 적용했다.

# Mission 2

```html
<!doctype html>
<html lang="ko" data-theme="dark">
  <head>
    <meta charset="UTF-8" />
    <meta name="color-scheme" content="dark light" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Mission 2</title>
    <style>
      html {
        color-scheme: light;
        --page-bg: #ffffff;
      }

      html[data-theme="dark"] {
        color-scheme: dark;
        --page-bg: #111827;
      }

      body, h1, h3, p, ul {
        margin: 0;
      }

      body {
        padding: 24px;
        background: var(--page-bg);
        color: CanvasText;
        font-family: system-ui, sans-serif;
      }

      .page-header {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 16px;
        margin-block-end: 24px;
      }

      .pricing {
        --plan-space: 16px;
        --plan-font: 16px;
        --plan-badge-height: 24px;
        --plan-text: #0f172a;
        --plan-accent: #115e59;
        --plan-on-accent: #ffffff;

        max-width: 1100px;
        margin: 40px auto 60px;
      }

      .pricing__grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(min(100%, 240px), 1fr));
        gap: var(--plan-space);
      }

      [data-theme="dark"] .pricing {
        --plan-text: #f1f5f9;
        --plan-accent: #5eead4;
        --plan-on-accent: #111827;
      }

      .plan {
        position: relative;
        display: flex;
        flex-direction: column;
        gap: var(--plan-space);
        padding: var(--plan-space);
        padding-block-start: calc(var(--plan-space) * 2 + var(--plan-badge-height));
        border-radius: 12px;
        color: var(--plan-text);
        font-size: var(--plan-font);
        line-height: 1.5;
      }

      .plan--pro {
        outline: 2px solid var(--plan-accent);
        outline-offset: -2px;
        overflow: hidden;
      }

      .plan > h3 {
        font-size: 20px;
      }

      .plan__price {
        font-size: 32px;
        font-weight: 700;
      }

      .plan > ul {
        padding-inline-start: var(--plan-space);
      }

      .plan__cta,
      .plan__badge,
      .plan__ribbon {
        background: var(--plan-accent);
        color: var(--plan-on-accent);
      }

      .plan__cta {
        margin-block-start: auto;
        padding: var(--plan-space);
        border: 0;
        border-radius: 10px;
        font: inherit;
        font-weight: 700;
        cursor: pointer;
      }

      .plan__badge,
      .plan__ribbon {
        position: absolute;
        inset-block-start: var(--plan-space);
        inset-inline-end: var(--plan-space);
        font-size: 12px;
        line-height: var(--plan-badge-height);
      }

      .plan__badge {
        padding-inline: 8px;
        border-radius: 12px;
      }

      .plan__ribbon {
        inset-inline-end: -32px;
        inline-size: 128px;
        transform: rotate(45deg);
        text-align: center;
        font-weight: 700;
      }
    </style>
  </head>
  <body>
    <header class="page-header">
      <h1>봄맞이 프로모션</h1>
      <button id="theme" type="button" aria-pressed="true">다크 모드</button>
    </header>
    <main class="pricing">
      <section class="pricing__grid" aria-label="봄맞이 프로모션 가격표">
        <article class="plan">
          <span class="plan__badge">-20%</span>
          <h3>Basic</h3>
          <p class="plan__price">₩9,900</p>
          <p>개인/취미용. 소규모 프로젝트에 적합.</p>
          <ul>
            <li>월 1GB 트래픽</li>
            <li>커뮤니티 지원</li>
          </ul>
          <button class="plan__cta" type="button">지금 시작</button>
        </article>

        <article class="plan plan--pro">
          <span class="plan__ribbon">인기</span>
          <h3>Pro</h3>
          <p class="plan__price">₩19,900</p>
          <p>팀 협업, 대시보드 제작에 추천.</p>
          <ul>
            <li>월 10GB 트래픽</li>
            <li>이메일 지원</li>
            <li>애널리틱스</li>
          </ul>
          <button class="plan__cta" type="button">업그레이드</button>
        </article>

        <article class="plan">
          <span class="plan__badge">-30%</span>
          <h3>Business</h3>
          <p class="plan__price">₩49,900</p>
          <p>기업/고트래픽 서비스용. SLA 포함.</p>
          <ul>
            <li>무제한 트래픽</li>
            <li>우선 지원</li>
            <li>전담 CSM</li>
          </ul>
          <button class="plan__cta" type="button">상담하기</button>
        </article>
      </section>
    </main>

    <script>
      const root = document.documentElement;
      const themeToggle = document.getElementById("theme");

      root.dataset.theme = localStorage.getItem("theme") || "dark";
      themeToggle.setAttribute("aria-pressed", String(root.dataset.theme === "dark"));
      themeToggle.addEventListener("click", () => {
        const isDark = root.dataset.theme !== "dark";
        const next = isDark ? "dark" : "light";
        root.dataset.theme = next;
        themeToggle.setAttribute("aria-pressed", String(isDark));
        localStorage.setItem("theme", next);
      });
    </script>
  </body>
</html>
```

## 요구사항 체크

- [x] **원본 Computed 값과 출처 5개 확인** — 제목 색 `#b6cfff` (`#pro h3`), 아래 패딩 `26px` (인라인), 가격 크기 `30px` (`#pro .price`), CTA 배경 `#0a8fff` (`.btn`), Pro 배지 `position: absolute` (`.badge`)와 `top: -14px` (인라인)을 확인했다.
- [x] **우선순위가 뒤집힌 사례** — 원본 CSS에서 Pro의 인라인 배경이 라이트 테마 카드 배경보다 우선했고, `#pro h3`의 `!important`가 공통 제목 색보다 우선했다. 가격에는 더 구체적인 `#pro .price` 규칙이 적용됐다.
- [x] **디자인 토큰** — 제목·가격·설명은 같은 글자색을 상속받고 크기와 굵기로 구분했다. 색이나 간격을 여러 단계로 나눌 필요는 없다고 보고, 테마별 색과 공통 간격·기본 글자 크기만 변수로 묶었다.
- [x] **컴포넌트 스코프** — 같은 역할의 카드는 내부 간격도 같아야 한다고 봤다. Pro의 인라인 패딩과 배경을 걷어내고, 공통 `.plan`에 패딩을 한 번만 지정했다. 카드 배경은 투명하게 두었고, 플랜명은 별도 클래스 없이 `.plan > h3`으로 통일했다.
- [x] **라이트·다크 명도 대비** — CSS 색상으로 계산한 가격표 본문 대비는 라이트 **17.85:1**, 다크 **16.19:1**이다. CTA 대비는 라이트 **7.58:1**, 다크 **11.99:1**이다. 모두 WCAG AA 일반 텍스트 기준인 **4.5:1**을 충족한다. 큰 텍스트 기준은 **3:1**이다. [WCAG 대비 기준](https://www.w3.org/TR/WCAG22/#contrast-minimum) · [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
  - 브랜드 색으로 두 테마를 만들 때는 Material Theme Builder에 기준 색을 넣으면 라이트·다크 팔레트가 함께 나온다. 이 가격표에서는 각 테마의 `primary`를 CTA 배경색, `onPrimary`를 CTA 글자색 후보로 사용할 수 있다. [Material Theme Builder](https://material-foundation.github.io/material-theme-builder/)
- [x] **Pro 카드 강조** — 공통 스타일은 유지하고 `.plan--pro`로 외곽선과 인기 리본을 추가했다.
- [x] **리본과 할인 배지 배치** — `.plan`을 위치 기준으로 삼고, 할인 배지는 카드 안쪽에, Pro 리본은 모서리에 배치했다.
- [x] **전역 CTA 스타일 충돌 제거** — 같은 역할의 버튼은 색상·패딩·모서리를 공유하는 편이 일관적이라고 봤다. 가격표에서 전역 `.btn` 클래스와 Pro의 인라인 모서리 스타일을 빼고, 세 버튼에 `.plan__cta`를 적용했다.
- [x] **수정 후 카드 간 수치 비교** — Chrome의 `getComputedStyle()`로 세 카드의 같은 역할끼리 글자 크기, 줄 높이, 패딩이 일치하는 것을 확인했다. 예를 들어 CTA는 세 카드 모두 글자 크기 `16px`, 줄 높이 `24px`, 패딩 `16px`이다.

## BEM에서 `__`와 `--`의 차이

| 표기 | 용도 | 예시 |
| --- | --- | --- |
| `블록__요소` | 블록의 구성 요소 | `plan__price`는 가격, `plan__cta`는 CTA 버튼 |
| `블록--변형` | 블록의 상태나 스타일 변형 | `plan--pro`는 강조한 플랜 카드 |
| `블록__요소--변형` | 구성 요소의 상태나 스타일 변형 | `plan__cta--secondary`는 보조 버튼 스타일의 예 |

변형 클래스는 기본 클래스와 함께 쓴다. `class="plan plan--pro"`에서 `plan`은 공통 카드 스타일을 적용하고, `plan--pro`는 Pro의 강조 스타일을 추가한다.

`__`는 요소가 어느 블록에 속하는지를 나타낸다. 가격을 카드 안에서 다른 요소로 한 번 더 감싸도 `plan__price`라는 이름은 그대로 쓸 수 있다.

# Mission 3

## 원본에서 확인한 점

**CLS (HUD)** · AS-IS **0.311** → TO-BE **0.000**

| 원인 | 원본에서 일어난 일 | 개선 방법 |
| --- | --- | --- |
| 이미지 | 800ms 뒤 비어 있던 `#image-mount`에 이미지를 추가하고, 2,300ms 뒤 높이를 1,200px로 바꾼다. | 첫 렌더링부터 컨테이너에 `aspect-ratio: 2 / 1`을 적용한다. 이미지가 생성되기 전에도 컨테이너 너비에 맞춰 높이가 확보된다. 처음부터 `<img>`가 있다면 `width`와 `height` 속성으로도 비율을 예약할 수 있다. 여기서는 빈 컨테이너 자체를 스켈레톤으로 쓰고, 로드한 이미지를 같은 영역에 채운다. |
| 광고·공지 | 1,500ms 타이머가 실행되면 상단 광고가 들어온다. 2,600ms 타이머에서는 `card1.parentNode.insertBefore(notice, card1)`가 공지를 같은 부모 아래의 `#card1` 바로 앞에 넣는다. 공간을 미리 확보하지 않은 상태에서 공지가 문서 흐름에 추가되면 카드와 그 아래 콘텐츠가 밀린다. | 광고와 공지 영역을 처음부터 배치하고 정해진 높이 안에서 내용만 채운다. |
| 배너 | 2초 뒤 JS가 `.move`를 붙인다. 기본 `left`가 `auto`라서 `260px`로 바뀔 때 이 코드의 `left` 전환은 보간되지 않는다. | 기본 상태에 `transition: transform 400ms ease`를 두고 `.move`에서 `translateX()`를 적용한다. 2초 뒤 시각적 위치만 바뀐다. |
| 웹폰트 | 시스템 폰트 목록만 있고 `@font-face`나 외부 폰트 CSS가 없어 웹폰트 교체가 재현되지 않는다. | `<link rel="stylesheet">`로 폰트 파일 주소와 `@font-face`가 담긴 Google Fonts CSS를 가져오고, `body`의 `font-family`로 사용할 글꼴과 대체 순서를 지정한다. 브라우저는 텍스트에 필요한 폰트 파일을 요청한다. `display=swap`으로 폰트가 도착할 때까지 대체 글꼴을 보여준다. 줄 높이를 지정해 한 줄의 높이를 유지하되, 글자 폭에 따라 줄바꿈은 달라질 수 있다. `prefetch`는 이후 탐색에 쓸 리소스를 미리 받아 두는 힌트다. |

## 개선 코드

```html
<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>CLS 미션 - 개선</title>
    <link
      rel="stylesheet"
      href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700&amp;display=swap"
    />
    <style>
      body {
        margin: 0;
        padding: 24px;
        font-family: "Noto Sans KR", system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
        line-height: 24px;
      }

      h1 {
        line-height: 1.5;
      }

      .hud {
        position: fixed;
        z-index: 9999;
        top: 12px;
        right: 12px;
        padding: 10px 12px;
        border-radius: 8px;
        background: #111;
        color: #fff;
        font: 14px / 1.5 system-ui, sans-serif;
        font-variant-numeric: tabular-nums;
      }

      .hero {
        position: relative;
        display: grid;
        place-items: center;
        aspect-ratio: 2 / 1;
        background: #e9ecef;
      }

      .hero > img {
        position: absolute;
        inset: 0;
        display: block;
        width: 100%;
        height: 100%;
        object-fit: cover;
      }

      .slot {
        box-sizing: border-box;
        display: grid;
        place-items: center;
        padding: 12px;
        text-align: center;
        background: #e9ecef;
      }

      #ad {
        height: 120px;
        font-weight: 700;
      }

      #ad[data-loaded] {
        background: #ffe066;
      }

      #notice {
        height: 72px;
      }

      .card {
        margin-top: 16px;
        padding: 12px;
        border-radius: 8px;
        background: #f3f3f3;
      }

      .banner {
        display: grid;
        place-items: center;
        width: 120px;
        height: 40px;
        margin-top: 24px;
        background: #ff6b6b;
        color: #fff;
        transform: translateX(0);
        transition: transform 400ms ease;
      }

      .banner.move {
        transform: translateX(clamp(0px, calc(100vw - 184px), 260px));
      }
    </style>
  </head>
  <body>
    <div class="hud">CLS: <span id="cls">0.000</span></div>
    <div class="slot" id="ad"></div>
    <div class="hero" id="image-mount" aria-busy="true"></div>

    <h1>레이아웃 시프트 개선</h1>
    <p>늦게 로딩되는 콘텐츠의 공간을 미리 확보한다.</p>
    <div class="slot" id="notice"></div>
    <div class="card" id="card1">이미지가 로딩되어도 카드 위치는 그대로다.</div>
    <div class="banner" id="banner">BUY</div>

    <script>
      // CLS HUD
      (function measureCLS() {
        let clsValue = 0;
        const clsEl = document.getElementById("cls");
        if ("PerformanceObserver" in window) {
          const po = new PerformanceObserver((list) => {
            for (const entry of list.getEntries()) {
              if (!entry.hadRecentInput) {
                clsValue += entry.value;
                clsEl.textContent = clsValue.toFixed(3);
              }
            }
          });
          try {
            po.observe({ type: "layout-shift", buffered: true });
          } catch (e) {
            console.warn("layout-shift 관찰 불가:", e);
          }
        }
      })();

      setTimeout(() => {
        const mount = document.getElementById("image-mount");
        const image = new Image();
        image.alt = "산과 호수가 보이는 풍경";
        image.onload = () => {
          mount.replaceChildren(image);
          mount.setAttribute("aria-busy", "false");
        };
        image.onerror = () => {
          mount.textContent = "이미지를 불러오지 못했습니다.";
          mount.setAttribute("aria-busy", "false");
        };
        image.src =
          "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Fronalpstock_big.jpg/1280px-Fronalpstock_big.jpg";
      }, 800);

      setTimeout(() => {
        const ad = document.getElementById("ad");
        ad.textContent = "광고 영역";
        ad.dataset.loaded = "";
      }, 1500);

      setTimeout(() => {
        document.getElementById("banner").classList.add("move");
      }, 2000);

      setTimeout(() => {
        document.getElementById("notice").textContent = "공지: 상품 배송 안내";
      }, 2600);
    </script>
  </body>
</html>
```

## DevTools에서 확인하는 방법

1. **폰트 요청**은 Network에서 확인한다. `Disable cache`를 켜고 느린 네트워크로 설정한 뒤 새로고침한다. Google Fonts CSS는 **CSS** 필터에서, 실제 폰트 파일은 **Font** 필터에서 확인한다. 요청의 **Timing**과 워터폴을 보면 폰트가 언제 도착했는지 알 수 있다.
2. **실제로 그린 글꼴**은 Elements에서 제목을 선택하고 **Computed → Rendered Fonts**에서 확인한다. 폰트 요청을 차단했을 때와 허용했을 때를 비교하면 대체 글꼴에서 웹폰트로 바뀌는지 확인할 수 있다. 선언된 `font-family`에는 후보 목록이 표시된다. [Chrome의 Rendered Fonts](https://developer.chrome.com/blog/devtools-answers-what-font-is-that)
3. **시프트 위치와 점수**는 Performance에서 확인한다. 두 HTML을 같은 뷰포트와 네트워크 설정에서 각각 새로고침하며 기록한다. 이미지와 폰트 로딩이 끝날 때까지 페이지와 상호작용하지 않고 기다린다. **Layout shifts** 트랙에서 다이아몬드를 선택하고, 움직인 요소와 전후 위치, 개별 점수를 확인한다. HUD 값과 함께 Performance의 CLS가 **0.10 이하**인지 확인한다. [Chrome DevTools Performance](https://developer.chrome.com/docs/devtools/performance/reference#layout-shifts)
