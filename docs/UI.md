# UI

The look of this project. Later changes should reuse these parts.

## Layout desktop

At 1440 x 900: one full-height main area, 1440px wide with 96px padding on all sides, on a flat #eef3f6 background. The text block starts 96px from the left edge, is left-aligned and is vertically centred. The heading is 72px bold with a 1.1 line height on one line. The 20px message sits 24px below it. No other elements and no scrolling. This layout applies from 48rem (768px at the default font size) upward.

## Layout mobile

At 390 x 844: one full-height main area, 390px wide with 24px padding on all sides, leaving 342px for text. The text block starts 24px from the left edge, is left-aligned and is vertically centred. The heading is 36px bold with a 1.1 line height. The 20px message sits 16px below it. Text wraps naturally if the device font is wide. No scrolling.

## Components

1.
- **Name:** Page foundation
- **Markup:**

```
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Welcome</title>
  <!-- Place the style element from step 2 here. -->
</head>
<body>
  <!-- Place the Greeting component here. -->
</body>
</html>
```
- **Styles:**

```
:root {
  color-scheme: light;
  --color-background: #eef3f6;
  --color-heading: #14303d;
  --color-message: #3f5966;
  --font-family: system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --size-heading: 2.25rem;
  --size-message: 1.25rem;
  --space-page: 1.5rem;
  --space-text: 1rem;
}

body {
  margin: 0;
  background: var(--color-background);
  font-family: var(--font-family);
}

@media (min-width: 48rem) {
  :root {
    --size-heading: 4.5rem;
    --space-page: 6rem;
    --space-text: 1.5rem;
  }
}
```

2.
- **Name:** Greeting
- **Markup:**

```
<main>
  <h1>Hello, welcome!</h1>
  <p>We're glad you're here.</p>
</main>
```
- **Styles:**

```
main {
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 100vh;
  min-height: 100svh;
  padding: var(--space-page);
}

h1 {
  margin: 0;
  color: var(--color-heading);
  font-size: var(--size-heading);
  font-weight: 700;
  line-height: 1.1;
}

p {
  margin: var(--space-text) 0 0;
  color: var(--color-message);
  font-size: var(--size-message);
  line-height: 1.5;
}
```

## Values

1.
- **Name:** --color-background
- **Value:** #eef3f6

2.
- **Name:** --color-heading
- **Value:** #14303d

3.
- **Name:** --color-message
- **Value:** #3f5966

4.
- **Name:** --font-family
- **Value:** system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif

5.
- **Name:** --size-heading
- **Value:** 2.25rem (36px) below 48rem; 4.5rem (72px) from 48rem

6.
- **Name:** --size-message
- **Value:** 1.25rem (20px) at every width

7.
- **Name:** --space-page
- **Value:** 1.5rem (24px) below 48rem; 6rem (96px) from 48rem

8.
- **Name:** --space-text
- **Value:** 1rem (16px) below 48rem; 1.5rem (24px) from 48rem

## States

- **Normal:** The heading "Hello, welcome!" and the message "We're glad you're here." are visible as soon as the HTML is displayed.
- **Hover:** Cannot occur as a distinct state: the page has no links, buttons or other interactive elements, so nothing changes under the pointer.
- **Focus:** Cannot occur: the page has no focusable elements. Do not add tabindex to static text.
- **Disabled:** Cannot occur: the page has no controls that could be disabled.
- **Loading:** Cannot occur as a separate state: the page fetches no data and all content and styles arrive in one HTML file.
- **Empty:** Cannot occur: the greeting is fixed text in the file and does not depend on data.
- **Error:** Cannot occur inside the page: it runs no code, submits nothing and makes no requests. If the file itself is unavailable, the browser or host shows its own error.

## Texts

- Browser tab title: Welcome
- Heading: Hello, welcome!
- Message: We're glad you're here.

## Accessibility

- Labels: the document language is English (lang="en"), the title is "Welcome", and the single h1 names the page content. No ARIA labels are needed because there are no controls or images.
- Landmark and reading order: one main landmark containing the h1 and then the paragraph, matching the visual order.
- Focus order: none, because the page has no focusable elements.
- Heading contrast: #14303d on #eef3f6 is about 12.3:1, above the 4.5:1 WCAG AA minimum for normal text.
- Message contrast: #3f5966 on #eef3f6 is about 6.6:1, above the 4.5:1 WCAG AA minimum.
- Text sizes use rem, so they follow the visitor's font-size setting. The viewport tag does not restrict zoom.
- There is no motion, so no reduced-motion rule is needed.
