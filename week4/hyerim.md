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
