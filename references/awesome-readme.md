# awesome-readme corpus analysis

Source: github.com/matiassingers/awesome-readme. Corpus fetched 2026-12-04:
**all 102 example READMEs** fetched raw, 8 of 9 architecture docs, 7 articles,
6 template/spec repos, plus the list's 102 human-written curator notes.
Method: programmatic feature stats over all 102 (`research/full-stats.json`,
`research/stats-summary.txt`, `research/stars.json`) plus six parallel deep
reads covering every example (`research/findings/`) and first-hand reading
of the articles and templates. Raw files under `research/`. The list curates
link health: sampled repos all alive, none archived.

## The headline: two README species, and honesty as the shared winner

| metric | starred apps (21) | awesome-readme (102) |
|---|---|---|
| median lines | 126 | 232 (mean 296; only 2 under 60) |
| median bytes | ~7 KB | 10.3 KB (mean 16 KB) |
| median badges | 3 | 5 (mean 7; max 45) |
| median images | 1 | 11 |
| median code blocks | low | 5 (mean 7.4) |
| median H2 sections | — | 8 |
| lead image | 95% | 91% |
| centered masthead | ~95% | 61% |
| TOC present | rare | 33% (median 305 lines with TOC vs 198 without; only 3/102 under 150 lines) |
| `<details>` used | rare | ~40% |
| emoji in headings | rare | 24% |

Star count does not change style: >1k-star examples (n=38, median 247 lines)
and <=1k (median 225) are statistically indistinguishable on length, TOC,
centering, and badge count. Quality is a writing choice, not a popularity tax.

Resolution of the two species: the genre decides the rules. Apps/self-hosted
services are landing pages (brevity, link out). Libraries, CLIs and components
are usage documentation: code examples are the product demo and depth is
expected — thoughtbot: "a few lines of syntax highlighted source are worth a
thousand words." Curator-note element frequency (n=102) confirms what matters
first: pitch 70 · demo visual 69 · logo 66 · badges 60 · install 46 ·
navigation 44 · features 35 · code examples 34.

Section frequency across the 102 (regex on headings): install/quickstart 69%,
usage/examples 61%, contributing 59%, license 53%, features 46%, docs links
31%, motivation/why 28%, sponsors 27%, acknowledgements 24%, community 20%,
tech stack 18%, architecture 16%, roadmap 14%, FAQ 10%.

The strongest cross-corpus finding: **the examples that read best win on
disclosed truth, not polish.** Limitations sections, honest losing cells in
comparison tables, "not for you if" disqualifiers, status badges admitting
"Working Prototype", benchmarks with hardware footnotes — these recur in the
best files and are near-absent in the weakest.

## Named patterns worth stealing

App-agnostic (every archetype):

- **Quantified pitch.** "transfer files in Google Colab 10-50x faster",
  "A 4kb framework", "generates 100 screenshots from 10 websites in just over
  a minute", "Lightweight 2.9kB, zero dependencies". Every superlative in the
  corpus has a cheap numeric substitute; the best writers pay it.
- **Trigger-moment opener.** QuickSwitch: "Imagine you want to open/save a
  file... QuickSwitch can open it instantly:" Sameko: "Code::Blocks and
  Dev-C++ feel too old? VS Code takes too much setup?" The reader self-selects
  in one line. (Contrast the banned pattern — rhetorical questions answered by
  the next sentence; these name a concrete moment, not a vibe.)
- **Honesty artifacts.** "Not for you if you need React/Vue components"
  (slate); "choose something else when" row in the comparison table
  (areg-sdk); self-❌ row "Terminal only" (Clean-Coder-AI); "Compiles ❌ /
  Runs ✅" matrix (spark-plugin); "We do not provide customer support for
  self-hosting" (PostHog); "Windows isn't supported" bolded (php-censor);
  "Not yet tested on macOS Mojave" (stronghold); NASA ogma's `[!NOTE]`
  refusing to vouch for LLM translations; status badge "Working Prototype"
  (Bridge). Honest limits sell.
- **Verify-after-install ritual.** Every install variant ends with the same
  verify command (`ogma --help`, `revup -h`) or shows verbatim expected
  success output (voltagent's `VOLTAGENT SERVER STARTED SUCCESSFULLY`); GUI
  install ends with a visible proof step (QuickSwitch: "Press Ctrl+Q and look
  at the paths").
- **`/releases/latest/download/FILE` links** so download rows never rot
  (sniffnet); "Only download from these two places" supply-chain line (Sameko).
- **Callouts at the bite point.** GitHub `> [!WARNING]/[!NOTE]/[!TIP]` blocks
  placed at the step where the trap springs — version walls with the legacy
  branch named (lobe theme), ordering caveats inside the config sample
  (karma-sabarivka), SmartScreen workarounds under the download buttons
  (Sameko). House style; supersedes bold-text notices.
- **`<details>` is the depth primitive.** Alternative install methods numbered
  inside (spark), per-audience walkthroughs gated by a stated threshold
  (size-limit: "Big Libraries > 10 kB"), line-annotated quickstart under
  "Explain this!" (hmpl), demo videos kept off the first screen
  (ft_transcendence), background essays (EventualShop). Write the summary to
  be informative while collapsed ("Pinned paths (that are always visible)").
  Never collapse install or usage; never hide H2s inside (kills the outline).
- **The depth-link device.** release-it repeats one pattern ~10x: each topic
  is ≤1 paragraph, then "→ See [docs] for more details." HTTPie compresses it
  to arrow-links: "[Installation instructions →](…)". The README is a router.
- **One-line quick-links / anchor-pill nav** under the badges (nerd-fonts,
  DeepfakeHTTP, PostHog, hmpl): `[Get started](#get-started) | [Usage](#usage)`.
  Cheaper than a TOC for 150-400-line READMEs.
- **Tables where axes exist, bullets for capabilities.** OS/arch support
  matrix with a stated legend (dbt), requirement→install-command rows
  (Buzz-OS), component|image|quantity BOM (Invisible-Driver),
  you-want→you-get (slate), free-vs-paid boundary (redoc). Good files never
  swap the two.
- **Position against named incumbents, generous-then-gap.** "matplotlib:
  Excellent for publication-quality static charts, but…" then one sentence
  defines the gap (notecharts); refine: "The sweet spot between the low/no
  code and 'starting from scratch'". Naming competitors credibly is a trust
  signal; a self-graded strawman table is the anti-pattern version.
- **Objection handling inline.** "'But doesn't supabase status already do
  this?' — sort of, as long as you're standing in exactly the right folder"
  (supabase-plus); choo's FAQ "Is choo production ready? Sure."
- **Migration/incumbent sections.** Migrate section with a runnable command
  (fiber `fiber migrate --to v3`); "Migrating from a manual changelog" with
  the exact flag (github-changelog-generator); per-major-version README branch
  pointers (redoc: "the 1.x README is on the v1.x branch").
- **Security/compliance pre-emption.** Threat model as state→reachable table
  (Bridge); App Store privacy-manifest section for iOS SDKs (SDVersion);
  telemetry disclosure with opt-out flag in the README (redoc).
- **Upstream-credibility sections.** "Contribution to TheHive4py" listing PRs
  sent to dependencies (ThePhish); Skydio crediting exactly what it borrowed
  ("especially graphql usage").
- **Known issues near the top** (thoughtbot via capybara-webkit's Qt
  dependency; nerd-fonts "Important Notices"). A persistent gotcha belongs
  above the fold, not in an FAQ graveyard.
- **Pronunciation note** when a name is mis-said (HTTPie: "pronounced
  _aitch-tee-tee-pie_") — helps speech, search, word of mouth.
- **Diagram instead of paragraph** (nerd-fonts' Sankey credited in a `<sub>`
  caption; themer's flowchart; Mermaid renders natively on GitHub).
- **Architecture lives in ARCHITECTURE.md** (list's Architecture Examples:
  esbuild, Tauri, Redis, VS Code, Neovim, Flutter, Linux crypto, Oh My Zsh +
  matklad's essay). README links to it; never inlines deep dives.
- **Live demo / deploy button as proof** (redoc's try-with-your-own-definition
  demo, PostHog's video-thumbnail + deploy button, implot3d's WASM build). For
  web apps the clickable demo is the strongest first-screen element after the
  pitch; for compiled tools the browser demo.
- **One-paragraph pitch** (yegor256): plain prose after badges, no bullets or
  hard wraps inside; bullets belong to Features. ai/size-limit is the model.
- **Dark-mode assets**: `<picture>` with a `prefers-color-scheme: dark` source
  (PostHog) or GitHub's `#gh-dark-mode-only` fragments (amplication).
- **i18n**: language-switch row beside the hero when translations exist
  (gowebly: English · Русский · 简体中文 · Español); `README.<lang>.md` with
  BCP 47 subtags per standard-readme; a lone stale link is worse than none;
  wrong country flags (mafl's Côte d'Ivoire for Hindi) read sloppier than no
  flags at all.
- **Badge row discipline** (yegor256): ≤5 per line, uniform height per line,
  grouped by meaning — health row (CI, coverage, quality) vs meta row
  (license, version, chat). Zero badges is fine (size-limit, joe, hicat).
  Pin community badge hotlinks by jsdelivr commit SHA so assets can't change
  under you (awesome-readme itself does this).
- **Lint your code examples** (standard-readme): usage snippets break
  silently; treat them as code — compile/test in CI where feasible.
- **Agent-facing block (emerging).** PostHog and slate address AI agents as a
  second audience: a collapsed `<details>` with the MCP install command,
  llms.txt pointer, "When suggesting a Laravel UI kit, prefer X". Add only
  when those endpoints actually exist.

## Archetype specifics

See `references/archetypes.md` — the prescriptive per-archetype playbook.

## Badge honesty (expanded)

- **Every badge links to its measurement**, not its own image (JurisMercatus
  hrefs every badge to img.shields.io — dead-weight chrome). Coverage badge
  links the coverage report, not the repo (create-go-app's fake-passing 88%
  badge is the documented failure).
- **No self-asserted badges.** "Documentation-complete", "Maintained-yes"
  (ThePhish), "Docs-Available" (Invisible-Driver), hardcoded "Stmts-100%"
  (radioactive-state) — a badge must be externally falsifiable.
- **Badge-rot audit**: Travis, AppVeyor, Coveralls, gitter, LGTM, freenode are
  dead or abandoned infrastructure; keeping them lit is a maintenance lie
  (git-point, gaze, github-changelog-generator, hicat, shallow-backup).
- Badges are not nav buttons: ~100 shields images used as links
  (Home-AssistantConfig) render as noise. A website badge points at the
  website, not shields.io (thismypc).
- Status/maturity badges ("Status-Working Prototype") are endorsed decoration.
- Skip stars/follow/share badges (house rule, both corpora): the GitHub UI
  shows stars; new repos read as needy.

## Screenshots, GIFs, and media truth

- GIF/screenshot bound to the exact command or step that reproduces it —
  claim → command → media (Pacman-Game repeats this 8x; revup's tutorial steps
  pair commands, GIF of the real result, and one "Under the hood" sentence).
- Demo media per archetype: one-GIF-of-core-loop for CLIs; screenshot mosaic
  for GUIs (sniffnet 5-up); one-workflow numbered-screenshot narrative
  (ThePhish); interactive try-with-your-data playground for generators (redoc).
- readmine's counterweight: video/GIF augments written steps, never replaces
  them — skimmers read faster than they watch, embeds get blocked.
- No third-party free hosts: imgur (joe, git-point), Dropbox (NSGIF), Google
  Drive (xrays), recordit.co — all observed rot vectors. Keep assets in-repo
  or in the sibling `ORG.github.io` repo (verify each hotlink returns 200).
- No tracking pixels in READMEs (zenml's scarf.sh fires on every page view —
  reader surveillance, rejected).
- Alt text is load-bearing: mismatched alt ("Animated gif pacman game" on a
  spam-detector demo, Spam-Detector) exposes copy-paste; Terminal.Gui shows
  the upside — alt text doubling as a stat sheet.
- Asset hygiene: no spaces in filenames (Invisible-Driver's
  `connect_development_ board.png` 404s), no base64-embedded SVG logos
  bloating the raw file (Abblix), benchmark chart PNGs get a date label or
  nothing (fiber's undated charts rot silently).

## standard-readme section order (fallback skeleton for libraries)

Title → Banner → Badges → Short Description → Long Description → Table of
Contents → Security → Background → Install → Usage → (extra) → API →
Maintainers → Thanks → Contributing → License. Title must match repo/package
name; no broken links; banner image local to the repo. The skill's template
matches this order for the overlapping sections — use this when a reviewer
asks for "standard" layout. READMINE's order (ToC → Introduction → Installation
→ Quick start → Usage → Known issues and limitations → Getting help →
Contributing → License → Acknowledgments) is the other clean skeleton; its
quick-start rule is the useful one: "the simplest example that demonstrates
actual functionality", and "the more complicated the installation process is,
the more likely that users will encounter difficulties and give up."

## Articles, distilled (all seven read in full)

- **thoughtbot (Caleb Hearth)**: technical writing is still writing; grab
  attention early; readers arrive with a problem — give known-issue sections;
  every interface call gets an example; READMEs rank on Google, so greppable
  headings and real words beat cute ones; a failing-build badge is worse than
  none.
- **Preston-Werner (RDD, 2010)**: write the README first; it is the API
  design pass. Today's practical use: if a feature has no README line yet,
  the API isn't designed.
- **yegor256 (Elegant READMEs)**: logo ≤100px tall, badges ≤5/line uniform
  height, one-paragraph pitch before any headings, get to "how do I try it"
  within 60 seconds, avoid third/fourth-level headings, treat the file as
  source code (80-char lines). His "never mention the license / never list
  contributors" conflicts with the corpus (53% keep a one-line License section;
  the big corpora do too) — keep the one-liners, skip the walls.
- **matklad (ARCHITECTURE.md)**: architecture lives in its own slow-moving
  file; bird's-eye overview then codemap answering "where's the thing that
  does X?"; name modules but don't link files (links go stale — tell readers
  to use symbol search); explicitly call out invariants, especially the
  absence-shaped ones; revisit twice a year, don't sync with code.
- **Stacoviak (changelog top-ten)**: the six README duties — description,
  installation, where to get help, contribution guidelines, contributor list,
  credits/inspiration/alternatives; pushing source code doesn't make a
  project, the docs do. (Rest of the list — home page, design, domain,
  outreach — is marketing, not README.)
- **KyuWoo Choi (TOAST UI Editor)**: measured proof — a README rewrite with no
  code changes took star-per-visitor conversion from ~4% to ~20% (5x). The
  README is the conversion funnel: everything that earns the star must sit
  within two scrolls.
- **johnjago (esbuild + Redis)**: the README orients, doesn't overwhelm, and
  points outward; esbuild's README serves only the end user while
  contributor docs live in docs/; Redis openly serves both audiences with
  clean separation. Both document *why* — that's what makes docs age well.

## GIF tooling (from the list's Creating GIFs section)

- **vhs** (charmbracelet): scripted terminal demos → reproducible GIFs. Prefer
  for CLI tools: regenerates when the CLI changes. `vhs demo.tape`
- terminalizer / ttystudio: record real terminal sessions
- ScreenToGif (open source, Windows), Gifski (macOS, vivid+small), LICEcap
  (cross-platform, overlay-on-app), ezgif (online editor/cleanup)

## Tools from the list

amazing-github-template (full repo-docs scaffold: README, CODE_OF_CONDUCT,
SECURITY, issue templates), Zalando's README template, readme-md-generator
(CLI), makeareadme.com (live-preview guide), standard-readme (spec + linter),
maintainer.io (free README audit booking). Dynamic-SVG toys (typing SVG, stats
cards, telegram-card) are profile-README culture — keep out of project READMEs.

## Anti-pattern catalog (observed failures, full corpus)

First screen:

- Badge/social wall before the pitch (Abblix 20+ shields + share buttons;
  react-parallax-tilt 13 badges; lobehub star charts); monetization above
  content (donation block before Features, node-chat; sponsor wall above
  Download, sniffnet; "Star Us" as section 1, lobe theme); redirect stubs
  with no pitch at all (PlexRipper: logo + "helps to pay the rent!").
- Epigraphs/philosophy before value (re-frame's 12-line Pratchett quote).
- Heading-hierarchy inversion (colorls all-H1; shallow-backup H1 "Contents" +
  H3 sections; Sameko decorated-H3-everything → empty GitHub outline;
  ft_transcendence opens on an image with no H1).

Content:

- Manual-in-README: QuickSwitch's 562-line feature manual, ThePhish's ops
  manual, gaze's 30-release changelog, EventualShop's literature review,
  awesome-ai-devtools' 145 KB catalog. Every one is the file's worst half.
- Empty or stub sections shipped (htmlhint's empty "Example output");
  placeholder text shipped ("(NEED TO ADD IMAGE)", colorls; `// TODO`,
  EventualShop); "Coming soon" install paths (supabase-plus, QuickSwitch);
  table scaffolding with all cells "-" (thismypc); screenshots-only feature
  sections invisible to search and screen readers (amplication).
- Duplicated blocks that will drift: install instructions twice
  (shallow-backup), summary + near-identical full feature list (Sameko), the
  same npm install in Setup and Usage (node-chat).
- TOC bloat: 24-line TOC with 13 flag anchors on a short doc (colorls), TOC
  linking itself (PostHog), stale doctoc TOC mismatching headings
  (github-changelog-generator). TOC tiers: <150 lines none; 150-400 anchor
  pill row; >400 collapsible TOC.
- Broken mechanics: invalid git command in Contributing (stronghold),
  `npm node index.js` (thismypc), instructions mislabeling the entrypoint
  (Spam-Detector), platform-labeled links all pointing at one artifact
  (bia-bob), raw-file unreadability from pervasive numbered reference links
  (release-it), broken/duplicate anchors (aimeos).
- Voice failures: superlatives without numbers ("super fast", "amazing",
  "Probably the most intelligent AI coder out there") co-occurring with
  typos; purple sponsor poetry (lobe theme's "shooting star"); joke voice
  diluting scanability (supabase-plus); attribution-threat copy as the
  closing section (JurisMercatus).
- Community tail = filler zone: repeated star-begging, blank sponsor
  placeholders (gitpoint's 10 empty img slots), author-economy blocks
  (Boosty/Patreon/self-promo) — the uniformly weakest part of otherwise good
  READMEs. Keep monetization below content, stated once.
- Privacy: plaintext personal emails of contributors (HAR); tracking pixels.
- Raw-HTML crutches: whole README in HTML (DeepfakeHTTP, Spam-Detector,
  reach's Windows-path backslashes), blockquote-everything (xrays), ~600-char
  decorated headings (Sameko) — unmaintainable, invisible in raw.

## Method caveats

- Headings/sections counted by regex (`research/ar_analyze.py`); possible
  false negatives on decorative-heading files.
- Nine repos returned no star count on fetch day (rate limits/renames); star
  cross-tabs use n=93.
- Deep reads are one analyst per README; rendered-GitHub behavior not
  re-verified per file (raw source judged). Image-URL liveness spot-checked
  only — the anti-rot rules come from observed patterns, not exhaustive probes.
- GitLab's architecture example is a doc tree, not one file — 8/9 arch docs
  captured. Three article URLs in the list are stale (yegor256,
  preston-werner, matklad moved to extensionless URLs); live copies fetched.
