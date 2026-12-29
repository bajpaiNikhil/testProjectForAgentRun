# UI

The look of this project. Later changes should reuse these parts.

## Layout desktop

At 1440 px: white page, full width, no outer container. Header: grid of 150 px brand, headline, and 'Ask for a quote' at the right, with 32 px side padding; the headline starts at x=182 and is at most 840 px wide. Directly below, the sheet spans all 1440 px in four columns: kind of data 182 px, raw 360 px, Labelling 449 px on yellow, Synthetic data 449 px on mint. The two coloured columns run unbroken from the head through all five rows, separated by 1 px lines. Next, the guide: 88 px above and below, text starting at x=202, four rows at most 1050 px wide, each with a situation on the left and the coloured answer on the right. Then the request area on #e7eeec: 72 px above and below, 202 px left and 32 px right padding, explanation about 497 px wide, 64 px gap, form 620 px wide. The footer is one wrapping line starting at x=202.

## Layout mobile

At 390 px: the header stacks brand above the 27 px headline with 14 px side padding; the header link is hidden. The sheet becomes two equal columns of 195 px, Labelling left on yellow and Synthetic data right on mint. The raw column and the 'Kind of data' head are hidden. Each kind of data is a full-width white line above its two examples. The guide has 56 px above and below and 14 px at the sides; each answer sits below its situation. The request area is one column of 362 px, with the explanation above the form; the two offer choices stay side by side. The footer wraps with 14 px side padding.

## Components

1.
- **Name:** Base and buttons
- **Markup:**

```
<a class="btn" href="#ask" data-offer="Labelling" data-want="A sample">Get a labelled sample</a>
<!-- Pattern only. The real buttons are already inside Examples sheet head and Request form. -->
```
- **Styles:**

```
:root{
--ink:#17211f;--paper:#fff;--lab:#ffef9f;--syn:#bfe9df;--line:#aebbb7;--ask-bg:#e7eeec;
--btn-hover:#38504a;--focus:#0a58ca;--mark-line:#b23a12;--lab-tag:#9b310d;--syn-tag:#0c574a;--field-line:#5d6d68;
--sans:"Helvetica Neue",Helvetica,Arial,sans-serif;--mono:ui-monospace,Menlo,Consolas,monospace;
--text-h1:42px;--text-h2:42px;--text-offer:27px;--text-rule:21px;--text-brand:20px;--text-lead:18px;--text-option:17px;--text-base:16px;--text-data:14px;--text-tag:13px;
--gutter:32px;--brand-col:150px;--key-col:182px;--text-start:202px;--cell-x:20px;--cell-y:11px;--guide-y:88px;--ask-y:72px;--ask-gap:64px;--form-gap:22px;--example-h:78px
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:var(--text-base)/1.4 var(--sans)}
h1,h2,p{margin:0}
.data{font-family:var(--mono);font-size:var(--text-data);line-height:1.5}
.lab{background:var(--lab)}
.syn{background:var(--syn)}
.btn{display:inline-block;background:var(--ink);color:var(--paper);text-decoration:none;font:600 var(--text-base)/1.2 var(--sans);padding:11px 16px;border:0;cursor:pointer}
.btn:hover{background:var(--btn-hover)}
:focus-visible{outline:3px solid var(--focus);outline-offset:3px}
```

2.
- **Name:** Bottle symbol
- **Markup:**

```
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="bot" viewBox="0 0 20 50"><path fill="currentColor" d="M7 0h6v13q6 4 6 11v26H1V24q0-7 6-11z"/><path fill="#fff" d="M1 29h18v11H1z"/></symbol></svg>
```
- **Styles:**

```
/* None: a hidden drawing reused by Row Photos. */
```

3.
- **Name:** Header
- **Markup:**

```
<header><a class="brand" href="#">Goldset</a><h1>Get your data labelled, or get new data made. Find your kind of data below.</h1><a href="#ask" data-want="A quote">Ask for a quote</a></header>
```
- **Styles:**

```
header{display:grid;grid-template-columns:var(--brand-col) 1fr auto;align-items:start;padding:24px var(--gutter) 22px;gap:0}
.brand{font-size:var(--text-brand);font-weight:700;color:inherit;text-decoration:none;line-height:44px}
h1{font-size:var(--text-h1);line-height:1.08;font-weight:400;letter-spacing:-.03em;max-width:20em;text-wrap:balance}
header>a:last-child{line-height:44px;color:inherit;text-underline-offset:4px}
```

4.
- **Name:** Examples sheet head
- **Markup:**

```
<colgroup><col class="k"><col class="raw"><col><col></colgroup>
<thead><tr><th scope="col">Kind of data</th><th scope="col" class="rawc">As it arrives, before any work</th>
<th scope="col" class="lab"><h2>Labelling</h2><p>You have data. We mark what is in it.</p><a class="btn" href="#ask" data-offer="Labelling" data-want="A sample">Get a labelled sample</a></th>
<th scope="col" class="syn"><h2>Synthetic data</h2><p>You lack data. We make new examples.</p><a class="btn" href="#ask" data-offer="Synthetic data" data-want="A sample">Get a synthetic sample</a></th></tr></thead>
```
- **Styles:**

```
table{width:100%;border-collapse:collapse;table-layout:fixed}
col.k{width:var(--key-col)}
col.raw{width:25%}
th,td{text-align:left;vertical-align:middle;padding:var(--cell-y) var(--cell-x);border-top:1px solid var(--line);font-weight:400}
tbody th{padding-left:var(--gutter);font-size:var(--text-lead);font-weight:500}
thead th{vertical-align:bottom;padding-top:16px;padding-bottom:16px;border-top:0}
thead th:first-child{padding-left:var(--gutter)}
thead h2{font-size:var(--text-offer);line-height:1.1;letter-spacing:-.02em;font-weight:700}
thead p{margin:5px 0 12px}
```

5.
- **Name:** Row Photos
- **Markup:**

```
<tr><th scope="row">Photos</th>
<td class="rawc"><svg viewBox="0 0 260 78" preserveAspectRatio="xMinYMid meet" role="img" aria-label="Shop shelf with five bottles and a gap"><path fill="#e4e9e7" d="M0 0h260v78H0z"/><path fill="#7b6a58" d="M0 66h260v8H0z"/><g color="#1f6d52"><use href="#bot" x="16" y="16" width="20" height="50"/><use href="#bot" x="50" y="16" width="20" height="50"/><use href="#bot" x="84" y="16" width="20" height="50"/></g><g color="#b8472a"><use href="#bot" x="188" y="16" width="20" height="50"/><use href="#bot" x="222" y="16" width="20" height="50"/></g></svg></td>
<td class="lab"><svg viewBox="0 0 260 78" preserveAspectRatio="xMinYMid meet" role="img" aria-label="The same shelf with bottles and the empty space marked"><path fill="#f4f6f5" d="M0 0h260v78H0z"/><path fill="#7b6a58" d="M0 66h260v8H0z"/><g color="#1f6d52"><use href="#bot" x="16" y="16" width="20" height="50"/><use href="#bot" x="50" y="16" width="20" height="50"/><use href="#bot" x="84" y="16" width="20" height="50"/></g><g color="#b8472a"><use href="#bot" x="188" y="16" width="20" height="50"/><use href="#bot" x="222" y="16" width="20" height="50"/></g><g fill="none" stroke="#17211f" stroke-width="2"><path d="M12 13h28v54H12zM46 13h28v54H46zM80 13h28v54H80zM184 13h28v54h-28zM218 13h28v54h-28z"/></g><path d="M114 13h64v54h-64z" fill="#fff" stroke="#9b310d" stroke-width="3"/><text x="124" y="45" fill="#9b310d">empty</text></svg></td>
<td class="syn"><svg viewBox="0 0 260 78" preserveAspectRatio="xMinYMid meet" role="img" aria-label="A generated dim shelf with one fallen bottle, already labelled"><path fill="#24383a" d="M0 0h260v78H0z"/><path fill="#8d7a66" d="M0 66h260v8H0z"/><g color="#e1a23a"><use href="#bot" x="18" y="16" width="20" height="50"/><use href="#bot" x="206" y="16" width="20" height="50"/></g><g color="#66b89c" transform="rotate(90 105 56)"><use href="#bot" x="95" y="31" width="20" height="50"/></g><path d="M74 42h62v26H74z" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="5 3"/><text x="74" y="34" fill="#fff">fallen, dim light</text></svg></td></tr>
```
- **Styles:**

```
td svg{display:block;width:100%;max-width:310px;height:var(--example-h)}
td svg text{font:600 var(--text-tag) var(--sans)}
```

6.
- **Name:** Row Text
- **Markup:**

```
<tr><th scope="row">Text</th><td class="rawc data">Parcel 4471 came open. I want my money back.</td>
<td class="lab data">Parcel <mark>4471</mark> <mark>came open</mark>. I want my money back.<br><span class="tag">wants: refund</span></td>
<td class="syn data">box was ripped when it got here, can u refund me??<br><span class="tag">wants: refund</span></td></tr>
```
- **Styles:**

```
mark{background:var(--paper);color:inherit;border-bottom:3px solid var(--mark-line);padding:1px 2px}
.tag{display:inline-block;background:var(--lab-tag);color:var(--paper);font:600 var(--text-tag)/1.3 var(--sans);padding:3px 6px;margin-top:4px}
.syn .tag{background:var(--syn-tag)}
```

7.
- **Name:** Row Audio
- **Markup:**

```
<tr><th scope="row">Audio</th>
<td class="rawc"><svg viewBox="0 0 260 60" preserveAspectRatio="xMinYMid meet" role="img" aria-label="Plain sound wave"><path stroke="#17211f" stroke-width="4" d="M6 24v12M16 14v32M26 8v44M36 20v20M46 12v36M56 22v16M66 10v40M76 24v12M96 26v8M106 16v28M116 10v40M126 20v20M136 14v32M146 6v48M156 22v16M176 18v24M186 20v20M196 17v26M206 20v20M216 18v24M226 21v18M236 18v24M246 20v20"/></svg></td>
<td class="lab"><svg viewBox="0 0 260 78" preserveAspectRatio="xMinYMid meet" role="img" aria-label="Sound wave split into voice 1, voice 2 and traffic"><g stroke-width="4"><path stroke="#9b310d" d="M6 24v12M16 14v32M26 8v44M36 20v20M46 12v36M56 22v16M66 10v40M76 24v12"/><path stroke="#0a4a9e" d="M96 26v8M106 16v28M116 10v40M126 20v20M136 14v32M146 6v48M156 22v16"/><path stroke="#4c5753" d="M176 18v24M186 20v20M196 17v26M206 20v20M216 18v24M226 21v18M236 18v24M246 20v20"/></g><text x="4" y="74" fill="#8a2a0a">voice 1</text><text x="94" y="74" fill="#0a4a9e">voice 2</text><text x="174" y="74" fill="#3b4642">traffic</text></svg></td>
<td class="syn"><svg viewBox="0 0 260 78" preserveAspectRatio="xMinYMid meet" role="img" aria-label="Generated sound wave of a whisper over a running tap"><g stroke="#0c574a" stroke-width="4"><path d="M6 26v8M16 22v16M26 24v12M36 18v24M46 23v14M56 25v10M66 20v20M76 26v8M86 22v16M96 24v12M106 26v8"/><path stroke-dasharray="4 3" d="M126 8v44M136 12v36M146 7v46M156 11v38M166 8v44M176 12v36M186 7v46M196 10v40M206 8v44M216 12v36M226 7v46M236 11v38M246 8v44"/></g><g fill="#0c4d42"><text x="4" y="74">whisper</text><text x="124" y="74">running tap</text></g></svg></td></tr>
```
- **Styles:**

```
/* None of its own: uses the svg rules from Row Photos. */
```

8.
- **Name:** Row Tables
- **Markup:**

```
<tr><th scope="row">Tables</th><td class="rawc data"><div class="mini"><span>09:14</span><span>shop</span><span>12.40</span><span>03:12</span><span>online</span><span>880.00</span></div></td>
<td class="lab data"><div class="mini"><span>09:14</span><span>12.40</span><b>normal</b><span>03:12</span><span>880.00</span><b><mark>check</mark></b></div></td>
<td class="syn data"><div class="mini"><span>02:47</span><span>615.00</span><b>check</b><span>11:30</span><span>8.95</span><b>normal</b><span>04:05</span><span>702.50</span><b>check</b></div></td></tr>
```
- **Styles:**

```
.mini{display:grid;grid-template-columns:auto auto auto;justify-content:start;gap:2px 20px}
```

9.
- **Name:** Row Sensor logs
- **Markup:**

```
<tr><th scope="row">Sensor logs</th>
<td class="rawc"><svg viewBox="0 0 260 60" preserveAspectRatio="xMinYMid meet" role="img" aria-label="Plain vibration trace"><path fill="none" stroke="#17211f" stroke-width="2" d="m0 30 10-5 10 9 10-8 10 7 10-6 10 5 10-6 10 8 10-7 10 6 10-5 10 5 10-22 8 42 8-46 8 48 8-40 8 26 10-9 10 6 10-7 10 6 10-5 10 5 10-5 10 4"/></svg></td>
<td class="lab"><svg viewBox="0 0 260 78" preserveAspectRatio="xMinYMid meet" role="img" aria-label="Vibration trace with the worn bearing section marked"><path fill="#fff" stroke="#9b310d" stroke-width="2" d="M118 2h62v56h-62z"/><path fill="none" stroke="#17211f" stroke-width="2" d="m0 30 10-5 10 9 10-8 10 7 10-6 10 5 10-6 10 8 10-7 10 6 10-5 10 5 10-22 8 42 8-46 8 48 8-40 8 26 10-9 10 6 10-7 10 6 10-5 10 5 10-5 10 4"/><text x="118" y="74" fill="#8a2a0a">worn bearing</text></svg></td>
<td class="syn"><svg viewBox="0 0 260 78" preserveAspectRatio="xMinYMid meet" role="img" aria-label="Generated trace of a slowly growing fault"><path fill="none" stroke="#0c574a" stroke-width="2.5" d="m0 30 12-3 12 6 12-7 12 9 12-11 12 13 12-15 12 17 12-19 12 21 12-23 12 26 12-29 12 31 12-34 12 37 12-40 12 43 12-45 12 46 8-24"/><text x="0" y="74" fill="#0c4d42">slowly growing fault</text></svg></td></tr>
```
- **Styles:**

```
/* None of its own: uses the svg rules from Row Photos. */
```

10.
- **Name:** Guide
- **Markup:**

```
<section class="pick"><div><h2>Which one do you need?</h2>
<div class="rule"><span>You have files, but nothing says what is in them.</span><span class="lab">Labelling</span></div>
<div class="rule"><span>The case you care about hardly ever gets recorded.</span><span class="syn">Synthetic data</span></div>
<div class="rule"><span>Your real records are too private to pass around.</span><span class="syn">Synthetic data</span></div>
<div class="rule"><span>You have some of it, with gaps.</span><span class="both">Labelling, then synthetic</span></div></div></section>
```
- **Styles:**

```
.pick{display:grid;grid-template-columns:var(--key-col) 1fr;padding:var(--guide-y) var(--gutter) var(--guide-y) 0}
.pick h2{font-size:var(--text-h2);line-height:1.08;font-weight:400;letter-spacing:-.03em;margin-bottom:22px}
.pick>div{grid-column:2;padding-left:var(--cell-x)}
.rule{display:grid;grid-template-columns:1.4fr 1fr;gap:24px;align-items:center;font-size:var(--text-rule);padding:18px 0;border-bottom:1px solid var(--line);max-width:1050px}
.rule span:last-child{padding:8px 14px;font-weight:600}
.both{background:linear-gradient(90deg,var(--lab) 50%,var(--syn) 50%)}
```

11.
- **Name:** Request form
- **Markup:**

```
<section class="ask" id="ask"><div><h2>Ask for a sample or a quote</h2><p>Start with a sample if you want to judge the work first. Ask for a quote if you already know what you need.</p><p>Your kind of data is not in the sheet? Describe it anyway and we will tell you if we can do it.</p></div>
<div><form action="mailto:hehehaha@example.com" method="post" enctype="text/plain">
<fieldset><legend>What do you need?</legend><label class="lab"><input type="radio" name="offer" value="Labelling" checked>Labelling</label><label class="syn"><input type="radio" name="offer" value="Synthetic data">Synthetic data</label></fieldset>
<label class="field">Send me<select name="want"><option>A sample</option><option>A quote</option></select></label>
<label class="field">Describe the data<textarea name="data" placeholder="Shelf photos from our shops. We want every empty space marked."></textarea></label>
<label class="field">Your email<input type="email" name="email" autocomplete="email" required></label>
<button class="btn">Send request</button></form><p id="request-status" role="status"></p></div></section>
```
- **Styles:**

```
.ask{background:var(--ask-bg);padding:var(--ask-y) var(--gutter) var(--ask-y) var(--text-start);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:var(--ask-gap)}
.ask h2{font-size:var(--text-h2);line-height:1.08;font-weight:400;letter-spacing:-.03em}
.ask p{margin-top:16px;font-size:var(--text-lead);max-width:26em}
.ask p:empty{margin:0}
form{display:grid;gap:var(--form-gap);max-width:620px}
fieldset{border:0;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr}
legend{font-weight:600;padding:0;margin-bottom:8px}
fieldset label{padding:16px;display:flex;gap:10px;align-items:center;cursor:pointer;font-size:var(--text-option);border:2px solid transparent}
fieldset label:has(:checked){border-color:var(--ink);font-weight:600}
input[type=radio]{accent-color:var(--ink);width:18px;height:18px;flex:none;margin:0}
.field{display:grid;gap:7px;font-weight:600}
.field input,.field textarea,.field select{font:inherit;font-weight:400;border:1px solid var(--field-line);background:var(--paper);color:inherit;padding:12px;width:100%;border-radius:0}
textarea{min-height:100px;resize:vertical}
form .btn{justify-self:start;padding:15px 22px}
```

12.
- **Name:** Footer
- **Markup:**

```
<footer><b>Goldset</b><a href="mailto:hehehaha@example.com">hehehaha@example.com</a><span>Examples are illustrations, not customer data.</span></footer>
```
- **Styles:**

```
footer{padding:26px var(--gutter) 30px var(--text-start);display:flex;flex-wrap:wrap;gap:8px 36px}
footer a{color:inherit}
```

13.
- **Name:** Responsive rules
- **Markup:**

```
<!-- None: these are only the rules for narrower screens. -->
```
- **Styles:**

```
@media(max-width:1000px){
:root{--text-h1:32px;--brand-col:110px;--key-col:110px}
header{grid-template-columns:var(--brand-col) 1fr}
header>a:last-child{display:none}
tbody th,thead th:first-child{padding-left:16px}
th,td{padding-left:12px;padding-right:12px}
.ask,footer{padding-left:var(--gutter)}
.ask{grid-template-columns:minmax(0,1fr)}
.pick{display:block;padding-left:12px}
}
@media(max-width:700px){
:root{--text-h1:27px;--text-h2:32px;--text-offer:22px;--text-rule:18px;--text-option:15px;--text-data:13px;--example-h:62px}
header{display:block;padding:10px 14px 14px}
.brand{line-height:30px}
table,thead,tbody{display:block}
colgroup{display:none}
tr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.rawc,thead th:first-child{display:none}
tbody th{grid-column:1/-1;padding:7px 14px;font-size:var(--text-base);font-weight:600;border:0}
th,td{padding:12px 10px 12px 14px;border:0;min-width:0}
thead th{padding:14px 10px 14px 14px;display:flex;flex-direction:column;align-items:flex-start}
thead p{font-size:15px;line-height:1.3;flex:1}
.btn{font-size:15px;padding:12px 11px}
.mini{gap:2px 10px}
td{overflow-wrap:anywhere}
.pick{padding:56px 14px}
.pick>div{padding:0}
.rule{grid-template-columns:1fr;gap:8px}
.ask{padding:52px 14px;gap:30px}
fieldset label{padding:14px 9px}
footer{padding:24px 14px}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
```

## Values

1.
- **Name:** --ink
- **Value:** #17211f (text, buttons, selected choice)

2.
- **Name:** --paper
- **Value:** #fff (page, fields, marked words)

3.
- **Name:** --lab
- **Value:** #ffef9f (everything about Labelling)

4.
- **Name:** --syn
- **Value:** #bfe9df (everything about Synthetic data)

5.
- **Name:** --line
- **Value:** #aebbb7 (row lines)

6.
- **Name:** --ask-bg
- **Value:** #e7eeec (request area)

7.
- **Name:** --btn-hover
- **Value:** #38504a

8.
- **Name:** --focus
- **Value:** #0a58ca

9.
- **Name:** --mark-line
- **Value:** #b23a12

10.
- **Name:** --lab-tag
- **Value:** #9b310d

11.
- **Name:** --syn-tag
- **Value:** #0c574a

12.
- **Name:** --field-line
- **Value:** #5d6d68

13.
- **Name:** --sans
- **Value:** "Helvetica Neue",Helvetica,Arial,sans-serif

14.
- **Name:** --mono
- **Value:** ui-monospace,Menlo,Consolas,monospace

15.
- **Name:** --text-h1
- **Value:** 42px; 32px up to 1000 px; 27px up to 700 px

16.
- **Name:** --text-h2
- **Value:** 42px; 32px up to 700 px

17.
- **Name:** --text-offer
- **Value:** 27px; 22px up to 700 px

18.
- **Name:** --text-rule
- **Value:** 21px; 18px up to 700 px

19.
- **Name:** --text-brand
- **Value:** 20px

20.
- **Name:** --text-lead
- **Value:** 18px

21.
- **Name:** --text-option
- **Value:** 17px; 15px up to 700 px

22.
- **Name:** --text-base
- **Value:** 16px

23.
- **Name:** --text-data
- **Value:** 14px; 13px up to 700 px

24.
- **Name:** --text-tag
- **Value:** 13px

25.
- **Name:** --gutter
- **Value:** 32px

26.
- **Name:** --brand-col
- **Value:** 150px; 110px up to 1000 px

27.
- **Name:** --key-col
- **Value:** 182px; 110px up to 1000 px

28.
- **Name:** --text-start
- **Value:** 202px

29.
- **Name:** --cell-x
- **Value:** 20px

30.
- **Name:** --cell-y
- **Value:** 11px

31.
- **Name:** --guide-y
- **Value:** 88px

32.
- **Name:** --ask-y
- **Value:** 72px

33.
- **Name:** --ask-gap
- **Value:** 64px

34.
- **Name:** --form-gap
- **Value:** 22px

35.
- **Name:** --example-h
- **Value:** 78px; 62px up to 700 px

## States

- **Normal:** Labelling and A sample are selected, the selected choice has a 2 px ink border and bold text, and the message line is empty and takes no space.
- **Hover:** Buttons change from #17211f to #38504a. Links and choices keep their look; choices show a pointer cursor.
- **Focus:** Every focused link, button and field shows a 3 px #0a58ca outline with a 3 px offset when the browser applies :focus-visible.
- **Disabled:** Cannot occur: no control is ever disabled. The visitor can always submit again, because the page cannot know if the email was sent.
- **Loading:** Cannot occur: the page fetches no data, and submit hands over to the email app at once. After submit the message line shows its text below the form.
- **Empty:** The description shows its example as placeholder and may stay empty. The email field is blank. The examples are fixed content, so the sheet can never be empty.
- **Error:** Empty or malformed email: the browser blocks the submit, focuses the field and shows its own message in the visitor's language. No email app: the message line gives the address to write to.

## Texts

- Page title: Goldset: labelled or synthetic data
- Goldset
- Get your data labelled, or get new data made. Find your kind of data below.
- Ask for a quote
- Kind of data
- As it arrives, before any work
- Labelling
- You have data. We mark what is in it.
- Get a labelled sample
- Synthetic data
- You lack data. We make new examples.
- Get a synthetic sample
- Photos
- empty
- fallen, dim light
- Text
- Parcel 4471 came open. I want my money back.
- wants: refund
- box was ripped when it got here, can u refund me??
- Audio
- voice 1
- voice 2
- traffic
- whisper
- running tap
- Tables
- Raw table: 09:14 shop 12.40 / 03:12 online 880.00
- Labelled table: 09:14 12.40 normal / 03:12 880.00 check
- Synthetic table: 02:47 615.00 check / 11:30 8.95 normal / 04:05 702.50 check
- Sensor logs
- worn bearing
- slowly growing fault
- Which one do you need?
- You have files, but nothing says what is in them.
- The case you care about hardly ever gets recorded.
- Your real records are too private to pass around.
- You have some of it, with gaps.
- Labelling, then synthetic
- Ask for a sample or a quote
- Start with a sample if you want to judge the work first. Ask for a quote if you already know what you need.
- Your kind of data is not in the sheet? Describe it anyway and we will tell you if we can do it.
- What do you need?
- Send me
- A sample
- A quote
- Describe the data
- Placeholder: Shelf photos from our shops. We want every empty space marked.
- Your email
- Send request
- After submit only: Your email app should open with your request in it. Press send there to finish. If nothing opened, write to hehehaha@example.com.
- hehehaha@example.com
- Examples are illustrations, not customer data.

## Accessibility

- Focus order: Goldset, Ask for a quote (only above 1000 px), Get a labelled sample, Get a synthetic sample, the offer choice (one stop, arrow keys change it), Send me, Describe the data, Your email, Send request, hehehaha@example.com.
- One h1. Labelling, Synthetic data, Which one do you need? and Ask for a sample or a quote are h2.
- Every field has a visible label around it, and the two offers are grouped by the legend What do you need?
- Every drawing has role img and an aria-label. The labelled audio drawing's aria-label says voice 1 and voice 2, matching its visible text; the design page said Ana and Ben there.
- The table uses scope col and scope row. Offers are named in text as well as by colour.
- The message line has role status, so screen readers announce it when it fills.
- Contrast of ink text: about 16.5:1 on white, 14.2:1 on yellow, 12.5:1 on mint, 14.0:1 on the request area.
- Contrast of white text: about 8.7:1 on the hovered button, 7.4:1 on the labelling tag, 8.5:1 on the synthetic tag.
- Contrast of coloured drawing labels on their backgrounds: at least 7:1.
- Contrast of the focus outline: at least 4.8:1 on every page background. Field borders: about 4.6:1 on the request area.
- Smooth scrolling is off for visitors who ask for reduced motion.
