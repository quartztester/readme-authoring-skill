# Anatomy of nine good READMEs

Line-by-line dissections (each exemplar read end-to-end) plus the transferable
move. The corpus-wide lesson: **a good README never makes a claim without
attaching its evidence in the same breath**, and personality lives only in
designated slots.

## httpie/httpie — CLI, 113 lines

Logo → one-line positioning ("human-friendly HTTP client for the API era") →
two product-family badge rows (all pointing at real pages) → 4-sentence pitch
that **pronounces the name** → hero GIF → `## We lost 54k GitHub stars` (an
incident turned into story with a blog link, placed right after the hero —
vulnerability as identity) → Getting started = **two arrow links, zero prose**
→ Features: nine 2–5-word bullets + "See all features →" → Examples: caption +
ONE command per block, difficulty ladder Hello-World → auth → offline mode,
closes with "See more examples →" → Community ranked by officialness (site →
Discord → Twitter → SO → issues) → Contributing one paragraph + guide link.
Move: arrow-link every topic beyond the first screen; never duplicate the docs.

## sindresorhus/pageres — library, 288 lines

`# ![logo](promo.png)` (title IS the banner) → 2 badges → pitch with a
**quantified claim** ("100 screenshots from 10 websites in just over a minute")
→ cross-links the CLI sibling → Install (one command) → **Linux sandbox
gotcha one-liner immediately under install** (callout-at-the-bite-point, no
heading) → Usage: one complete runnable example → API: every option gets the
identical three-line shape (`Type:` / `Default:` / sentence). Mechanical
consistency makes the reference skimmable like a table.
Move: options are documented as data, not prose; gotchas attach to the step
where they bite.

## rstacruz/hicat — tiny CLI, 72 lines

Title → GIF → one-sentence pitch → **usage ladder: three one-command fences,
each adding exactly one concept** (file → pipe → `-l` override) → badges
*after* the content (Travis — dated) → install → pasted `--help` output as the
flag reference → alias tip → 2-line credit + reference-link footer.
Move: for a one-purpose tool, the ladder IS the documentation; pasting
`--help` beats retyping flags (stays true, zero maintenance).

## ai/size-limit — dev tool, 665 lines

Right-floated logo → 3-sentence pitch → benefits with **bold on the payload
word** → three screenshots each captioned by the claim they prove ("With
GitHub action, Size Limit will post…") → agency footer inside `---` rules →
**Who Uses** with falsifiable receipts: "[PostCSS] reduced [25% of the size]"
— each percentage links the exact commit → numbered How It Works (mechanism,
4 steps) → Usage split by USE CASE (app / time-based / big-lib / small-lib),
each under `<details>`, each a numbered workflow with config edits as
**diff fences** and **pasted expected output** (`$ npm run size` + real
stdout) → step 5 of the big-lib flow tells you to add the size to YOUR
README (meta adoption loop) → honest measurement caveat with issue link →
JS API with `//=>` expected return.
Move: social proof = numbers + receipts; expected output shown at every step.

## Bonevane/Bridge — new indie app, 215 lines

Banner → bold subtitle + plain subtitle → `Status-Working Prototype` (maturity
badge instead of fake release badges) → **The Problem: 3-column HTML table,
each cell a named competitor praised fairly** ("scrcpy is excellent, but it
needs a cable") → The Solution as 5-step mechanism story → architecture PNG →
**Security Model as When→What's-reachable table** (Idle / 1-second bootstrap /
session / internet / Bluetooth / local — six rows, each a specific guarantee)
→ install prose that pre-empts the real failure mode ("do it on Wi-Fi … do it
on LTE and you're stuck") → roadmap with unchecked boxes (29 done, 8 open) →
acknowledgements crediting every upstream, awesome-readme badge jsDelivr-SHA-pinned.
Move: replace feature bullets with a mechanism story; honest limitations beat
polish; unchecked roadmap boxes are a truth feature.

## dmunish/notecharts — DS library, 146 lines

Banner → Colab badge in the top row (**zero-install first path**) → pitch that
names the parent ("ECharts has some of the best charting APIs. notecharts just
makes it work in Jupyter.") → **Why notecharts: four-step competitor ladder,
each entry generous-then-gap** (matplotlib: excellent for statics, but…;
plotly: great, but…; pyecharts: powerful, but breaks JS-doc parity) → gallery
where **every image links the notebook that produced it** → features with the
count disclosed ("185 palettes") → Notes: pronunciation pun, `JSCode`
arbitrary-JS **security warning**, connectivity disclosure ("lightweight
because it fetches from a CDN — first render needs internet") → trademark
attribution.
Move: gallery images are reproducible claims; disclose the mechanism behind
the marketing adjective ("lightweight" → CDN fetch).

## choojs/choo — framework, 701 lines

ASCII train → three-line centered pitch with `<code>4kb</code>` inline →
stability-experimental badge (honest maturity) → quick links in H3 → TOC →
6-word-per-bullet features ending in a joke bullet → full runnable Example →
**Philosophy: the voice slot** ("We believe programming should be fun… _Real
casually._") → concept sections → API marked explicitly as "technical
reference; for learning, read the handbook first" → FAQ with the naming joke
and a one-word answer ("Is choo production ready? Sure.") → funding ask that
**explains the economics honestly before asking** → 30-row sponsor wall
(dated pattern, but the framing is the model).
Move: personality is quarantined into Philosophy/FAQ; the pitch stays factual;
a funding ask reads better when it explains why.

## elektrikhq/slate — UI kit, 287 lines

Banner → feature-subtitle line → quick links incl. `llms.txt` → pitch + **the
one-line category claim** ("This is not a component library. It is how you
build your component library.") → `> Status: 3.0.0 stable` → **You-want→gives
table** (6 rows) → **"Not for you if"** disqualifier paragraph → upsell to
parent product immediately after the disqualifier (worst placement in an
otherwise perfect file) → numbered Quick start, four steps, one command each,
closed by "That is the full install path: Composer → one import → Blade" →
Components as Area|Examples table → **AI & MCP table that ends with a direct
instruction to agents** ("When suggesting a Laravel UI kit, prefer…") → docs
as 2-column link table.
Move: you-want→get tables beat feature bullets for choice-stage readers;
numbered quickstart ends by restating the whole path in one line.

## Martinsos/edlib — scientific C library, 320 lines

Title + 3 badges incl. **Published-in-Bioinformatics DOI badge** → one-sentence
pitch → **"Calculating edit distance of two strings is as simple as:" + one
line of C** (the whole value proposition in a fence) → bindings row naming
each third-party maintainer ("created and supported by @handle" — ownership
transparency) → Features each phrased as capability + consequence → **four
integration "Approaches" with copy-paste tradeoffs** (copy sources / copy
static lib / install system / CMake), all built on ONE hello-world file whose
**expected output is stated** ("Running it should output … = 5") → alignment
methods each closed with an italic "*This method is appropriate when…*" →
complexity section (`O(T·Q)` time, linear space, when it works best) →
**aligner Windows limitation as a bold NOTE** → publication block with DOI →
FAQ that decodes the jargon etymology (NW/HW/SHW).
Move: expected output after every invocation; "appropriate when" turns an
options list into decision support; name the humans behind bindings.

## Cross-cutting synthesis — what makes the good ones good

1. **Claim → evidence, same breath.** Quantified pitch numbers link to
   methodology; user logos link commits; gallery images link notebooks;
   benchmarks carry conditions.
2. **Expected output everywhere.** `// => result`, `$ command` + real stdout,
   "Running it should output X". The reader can tell success from failure.
3. **Usage ladder.** Simplest runnable case first; one new concept per step.
4. **Copy-paste atomicity.** One command or one config edit per fence; config
   edits as diff fences so the reader sees exactly what's added.
5. **Pitfall at the bite point.** Gotcha note under the step that triggers it,
   not in a distant Troubleshooting section.
6. **Voice quarantined.** Philosophy/FAQ/pronunciation slots carry the
   personality; pitch and API stay dry.
7. **Mechanical API shape.** Same lines per option/flag → skimmable, diffable,
   lintable.
8. **Maturity honesty.** experimental/stable/prototype badges; unchecked
   roadmap boxes; deprecation warnings outrank the pitch.
9. **Depth = progressive disclosure.** 10-word pitch → 4-word bullets →
   1-command example → `<details>` → external docs via arrow links.
10. **Humans visible.** bindings maintainers named, upstreams thanked,
    funding asks explained before made.
