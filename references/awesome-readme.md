# awesome-readme corpus analysis

Source: github.com/matiassingers/awesome-readme (102 curated examples + 9 architecture
examples + articles + tools list). Full list archived at `research/awesome-readme-list.md`;
30 example READMEs fetched raw into `research/awesome-readmes/`; per-file stats and the
curated-description keyword counts in `research/awesome-analysis.json`. Method: regex
heuristics over fetched files + keyword probes over the 102 human-written curator notes
(the list's contributing rules require human, readme-focused descriptions). Fetched 2026-12-04;
26/26 sampled repos still alive, none archived — the list curates link health.

## The headline: two README species

The starred-app corpus (21 repos, `research/readmes/`) and the curated-beauty corpus
(30 repos, `research/awesome-readmes/`) disagree on purpose and length:

| metric | starred apps | awesome-readme examples |
|---|---|---|
| median lines | 126 | 247 |
| median bytes | ~7 KB | 13.7 KB |
| median badges | 3 | 5 (max 45, lobehub/lobe-chat) |
| median code blocks | low | 4.5 (max 25) |
| `<details>` used | rare | 24/30 |
| package install cmds | some | 16/30 |

Resolution: the genre decides the rules. Apps/self-hosted services are landing pages
(brevity, link out). Libraries, CLIs and UI components are usage documentation: code
examples are the product demo, and depth is expected — 34/102 curator notes praise examples
or code samples, and thoughtbot's essay: "a few lines of syntax highlighted source are
worth a thousand words." Don't apply the app brevity budget to a library README; don't
apply library depth to an app README.

## Curator-note element frequency (n=102)

clear description/pitch 70 · screenshot/GIF demo 69 · logo/banner 66 · badges 60 ·
install/quickstart 46 · TOC/navigation 44 · features list 35 · code examples 34 ·
docs links 21 · test/build info 18 · tables 16 · layout 14 · contributors 12 ·
diagrams 11 · why/philosophy 8 · license 6 · changelog/versioning 6 · community 5 ·
FAQ/support 5

First five dominate — the checklist order (pitch → demo visual → badges → install) is
confirmed by a second, independent corpus.

## Named patterns worth stealing

- **`<details>` disclosure** (24/30). Secondary depth that is too big inline and too small
  to deserve a docs/ page goes into a collapsed block: alternative install options, glyph
  or plugin tables, FAQ, "how it works". JoyHak/QuickSwitch: "Spoilers to reduce visual
  noise." Never collapse install or usage.
- **One-line quick-links nav** under the badges (nerd-fonts, xnbox/DeepfakeHTTP,
  PostHog): `[Get started](#get-started) | [Usage](#usage) | [Examples](#examples)`.
  Cheaper than a TOC block for 150-400-line READMEs; a full TOC earns its place past that.
- **Dark-mode-aware logo** (PostHog): `<picture>` with a `prefers-color-scheme: dark`
  `<source>`; ship both logo variants in `.github/`.
- **Known issues near the top** (thoughtbot essay via capybara-webkit's Qt dependency;
  nerd-fonts "Important Notices": unstable paths, don't clone). A persistent gotcha the
  user will hit belongs above the fold, not in an FAQ graveyard.
- **Pronunciation/naming note** (httpie: "pronounced aitch-tee-tee-pie") when the name is
  ambiguous — helps speech, search and word of mouth.
- **Diagram instead of paragraph** (ryanoasis/nerd-fonts Sankey of glyph sources, credited
  in a `<sub>` caption; themer flowchart; dutrevis interactive Mermaid in the developer
  section). One diagram that shows "what goes in, what comes out" beats a feature essay.
- **Architecture lives in ARCHITECTURE.md** (the list's Architecture Examples: esbuild,
  Tauri `ARCHITECTURE.md`, Redis source map, VS Code wiki, plus matklad's essay
  "ARCHITECTURE.md"). README links to it; never inlines deep dives.
- **Live demo / deploy button as proof** (mkosir "Great live demo", shivrajsinh "Live
  production demo link", PostHog deploy button + video-thumbnail demo). For web apps a
  clickable demo is the strongest first-screen element after the pitch.
- **Badge row discipline** (yegor256): max 5 per line, uniform height within a line
  (odd-height badge gets its own line), grouped by meaning — health row (CI, coverage,
  quality) separate from meta row (license, version, chat). httpie shows tasteful
  brand-colored flat badges for a product family.
- **One-paragraph pitch** (yegor256): plain prose paragraph after badges, no bullets or
  hard line-wrapping inside it; bullets belong to Features. ai/size-limit is the model:
  one paragraph, then benefit bullets with **bold** on the payload word.
- **Zero badges is fine** (ai/size-limit: 0, karan/joe: 0, rstacruz/hicat: 0). The 6-max
  rule's floor is zero; never badge what you don't have.
- **Viral/social badges** (MananTank/radioactive-state: Twitter intent, follow, stars).
  The curated list rewards these; the big-project corpora don't. House rule stays: skip
  stars/follow badges (GitHub UI shows them, new repos read as needy) — but a "PRs
  welcome" badge and a chat badge are accepted by every corpus.
- **i18n naming** (standard-readme): `README.de.md` with BCP 47 subtags, `README.md`
  reserved for English when multiple exist; gofiber/lobe-theme show a language-switch
  link row at top. Only worth it when translations actually exist — a lone "[中文]" link
  to a stale fork is worse than none.
- **Pinned external badges** (awesome-readme itself): hotlink community badges via
  jsdelivr with a commit SHA (`cdn.jsdelivr.net/gh/sindresorhus/awesome@<sha>/media/badge.svg`)
  so the asset can't change under you.
- **Lint your code examples** (standard-readme): usage snippets break silently; treat
  them as code (compile/test them in CI where feasible).

## standard-readme section order (fallback skeleton for libraries)

Title → Banner → Badges → Short Description → Long Description → Table of Contents →
Security → Background → Install → Usage → (extra) → API → Maintainers → Thanks →
Contributing → License. Title must match repo/package name; no broken links; banner image
local to the repo. The skill's own template matches this order for the overlapping
sections, so no conflict — use this when a reviewer asks for "standard" layout.

## README-driven development (Preston-Werner, 2010)

Write the README before the code: what it is, an idealized usage snippet, install.
Practical use today: when a feature has no README line yet, the API isn't designed.

## GIF tooling (from the list's Creating GIFs section)

- **vhs** (charmbracelet): scripted terminal demos → reproducible GIFs. Prefer for CLI
  tools: the demo regenerates when the CLI changes. `vhs demo.tape`
- terminalizer / ttystudio: record real terminal sessions
- ScreenToGif (open source, Windows), Gifski (macOS, vivid+small), LICEcap (cross,
  overlay-on-app), ezgif (online editor/cleanup)

## Tools from the list

amazing-github-template (full repo-docs scaffold: README, CODE_OF_CONDUCT, SECURITY,
issue templates), Zalando's README template, readme-md-generator (CLI), makeareadme.com
(live-preview guide), standard-readme (spec + linter), maintainer.io (free README audit
booking). Dynamic-SVG toys (typing SVG, stats cards, telegram-card) are profile-README
culture — keep out of project READMEs.

## Articles, distilled

- **thoughtbot (Caleb Hearth)**: technical writing is still writing — grab attention
  early; readers visit because they have a problem, so give known-issue sections; every
  setting/interface call gets an example; READMEs rank on Google — greppable headings
  and real words beat cute ones; badges reflect on you (a failing build badge is worse
  than none).
- **yegor256**: logo first (≤100px tall inline), badges ≤5/line uniform height,
  one-paragraph pitch, treat the README as source code: 80-char lines, consistent
  formatting.
- **ARCHITECTURE.md (matklad)**: keep architecture prose in a dedicated, slower-moving
  file; README stays the entry point that links to it.
