---
name: readme-authoring
description: Write dual-audience READMEs for apps, libraries and CLIs.
version: 0.5.0
author: quartztester, Hermes Agent
license: AGPL-3.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [readme, docs, writing, github, project-page]
    related_skills: [humanizer]
---

# README authoring

Write or de-verbose a project README so non-technical and technical readers both get what they need without wading through detail. The pattern is distilled from two independent corpora — 21 heavily-starred repos (Godot, Invidious, Vaultwarden, Docusaurus, czkawka, FileConverter, Monkeytype, organicmaps, QGIS; 172 to 118k stars) and **all 102 curated examples of awesome-readme** (first screens of all 102 read directly; nine exemplars dissected line-by-line in `references/anatomy.md`) — plus 9 architecture docs, 7 canonical essays (Preston-Werner, thoughtbot, yegor256, matklad, changelog, TOAST UI's measured case study, READMINE), and the standard-readme spec. Full evidence: `references/awesome-readme.md`; data-mined section orders and genre skeletons: `references/formats.md`; per-archetype playbooks: `references/archetypes.md`.

## What the sample proved

- Two species: starred apps median 126 lines/~7 KB; the awesome-readme corpus median 232 lines/10.3 KB. Stars reward brevity, curation rewards craft; the genre decides which you serve.
- Star count changes nothing: >1k-star and sub-1k examples are indistinguishable on length, TOC, badges. Quality is a writing choice, not a popularity tax.
- First screen of the best examples, every time: logo → one-line pitch → small truthful badge row → one visual proof → quick links. Curator notes across 102 repos rank exactly that: pitch 70, demo visual 69, logo 66, badges 60, install 46.
- 91% lead with an image; 33% carry a TOC — and only above ~300 lines (median 305 with TOC vs 198 without; 3/102 under 150).
- Depth lives behind links: install sections hold ~20 words of copy-paste plus pointers; `<details>` carries the middle (~40% of the curated corpus).
- The strongest signal in the whole corpus: **disclosed truth beats polish.** Limitations sections, honest losing cells in comparison tables, "not for you if" disqualifiers, verify-after-install, benchmark conditions footnoted — these recur in the best files and vanish in the worst.

## When to use

- Writing a README for a new app, tool, library, or self-hosted service
- Rewriting an AI-generated or bloated README
- Rewriting a README you don't own (demo, showcase, PR draft): follow `references/demo-rewrite.md`
- Reviewing a README against the checklist

Don't use for: documentation sites, API references, CONTRIBUTING.md, SECURITY.md, profile READMEs.

## The two readers

1. **Non-technical visitor**: "What is this? What does it look like? Can I use it?" Reads top down, stops at the install section.
2. **Technical evaluator**: "Does CI pass? How do I run it? What's the license?" Skims badges, jumps to install, follows links for depth.

The first screen belongs to reader 1. Everything after serves reader 2 and links out for depth. (A third audience is emerging — AI agents; PostHog and slate serve them with one collapsed `<details>` block carrying the MCP/llms.txt pointer. Add it only when those endpoints exist.)

## First: pick the genre, then the archetype

- **App / self-hosted service**: a landing page. ~126-line median, install + screenshots, depth behind links.
- **Library / CLI / UI component**: usage documentation. The code example is the product demo: pitch, one-line invocation within the first screen, install with a declared default, usage ladder, options table, FAQ. 250-line medians and 4-8 code blocks are normal here; lint snippets like code — a stale example is a bug.
- Neither genre inlines architecture prose: link `ARCHITECTURE.md` (esbuild/Tauri/Redis/matklad pattern: principles, codemap answering "where's the thing that does X?", invariants; never synced to code, revisited twice a year).

Then open `references/archetypes.md` and take the moves for the matching archetype (library, CLI, desktop, mobile, web service, framework, hardware, data science, plugin, personal/showcase, catalog). Mixed products split like pageres ↔ pageres-cli: name both parts up top, cross-link, never duplicate.

## Structure, in order

Start from `templates/README-template.md` and delete what doesn't apply:

1. Centered logo or banner (width 160-400), linked to the website if there is one
2. `# Project name` plus a one-sentence pitch as subtitle
3. Badge row, 6 max, all true, all linking to their measurement
4. One line of quick links (Website, Docs, Chat, Donate — only links that exist); past ~150 lines an anchor-pill row (`[Get started](#get-started) | [Usage](#usage)`) comes before any full TOC; TOC earns its place only past ~300 lines, collapsed in `<details>` past ~400
5. Hero screenshot or short GIF of the product doing its main job, one-line caption; a live demo or deploy button beats both when one exists
6. `## Features`: 5-10 one-line bullets, benefit first
7. `## Quick start`, split by audience: "Using it" (download, public instance, stores) and "Running it yourself" (Docker, package manager, CLI); ends with a verify command or the expected success output; link to full docs
8. `## Documentation`: one line plus link (omit when the README is the docs)
9. `## Community`: chat, forum, issue tracker
10. `## Contributing` and `## License`: one line each
11. Star History chart as the footer, or nothing — never a stargazer chart as a content section

A gotcha every user hits (system dependency, unstable paths, unsigned binary) gets a `> [!WARNING]`/`[!NOTE]` callout at the step where it bites (GitHub alert syntax is house style now, replacing bold-text notices), expanded in a `<details>` block lower down. Libraries: usage snippet slots between Features and Quick start.

## The depth rule

The README is a landing page; depth lives behind links. When rewriting, nothing factual is deleted: it either stays or gets a linked home (`docs/`, wiki, website, upstream README anchor).

- Sections up to ~300 words stay inline without question; 300-500 words tighten first; past ~500 words or a config table past ~15 rows, content moves out. Prefer an existing home over creating `docs/`; create `docs/` only when several sections genuinely overflow.
- When there is nothing to link and the content is secondary (FAQ, alternative install methods, long tables, background prose), a `<details>` block keeps it quiet: write the summary informative while collapsed; never collapse install or usage; never hide H2s inside.
- The linking device that all the best exemplars use: each topic ≤1 paragraph, then "→ See [docs] for more details" (release-it repeats it ten times; HTTPie arrow-links it: "[Installation instructions →]").
- Never inline: architecture deep-dives, API references beyond a small lib's surface, changelogs, full CLI flag lists, dependency catalogs, dev-environment setup (one-line link under Contributing), long credits. QuickSwitch's 562-line inlined manual is the cautionary classic.
- Test for every line: does it help a first-time visitor decide "should I install this?" or "how do I run it?" If not, cut or collapse it.

## Honesty sells

The corpus's clearest quality signal. Pick the ones that fit the project:

- A Limitations section, or a **"Not for you if…"** paragraph naming who should leave (slate). Organic Maps' "Why" is the exception-that-brands; a plain disqualifier works for everyone else.
- Comparison tables that include rows you lose — the honest ❌ sells every ✅ next to it (Clean-Coder-AI "Terminal only"; areg-sdk's "choose something else when"). Self-graded strawman tables are the anti-pattern.
- Status/maturity badges over hype: `Status-Working Prototype` (Bridge); no "Coming soon" install paths — omit until shipping (supabase-plus got caught).
- Benchmarks carry conditions: hardware, OS, message size, date, raw-data link — and ideally a runnable "measure your machine" recipe (areg-sdk). Undated chart PNGs rot silently.
- Quantify or delete: "10-50x faster", "4kb", "100 screenshots in just over a minute". Every unquantified superlative in the corpus co-occurs with typos; every quantified one reads as trustworthy.
- Disclose what external machinery can't guarantee (NASA ogma: the LLM-translation flag ships with a `[!NOTE]` refusing to vouch for its output), and state support boundaries bluntly (PostHog: "We do not provide customer support" for self-host).

## Writing rules

- Pitch model (FileConverter): "**File Converter** is a very simple tool which allows you to convert and compress one or several file(s) using the context menu of Windows Explorer." What it does and how you use it, one sentence. Trigger-moment openers (QuickSwitch, Sameko) are the upgrade when the pain is concrete.
- Position against named incumbents in generous-then-gap form: "matplotlib: excellent for publication-quality statics, but…" then the gap (notecharts); or the gap-framed one-liner (refine: "the sweet spot between low/no code and starting from scratch").
- The pitch is one plain paragraph: no bullets, no hard wraps inside (yegor256); bullets belong to Features. ai/size-limit is the model — paragraph, then benefit bullets with **bold** on the payload word.
- Name easy to mispronounce? Say so (HTTPie: "pronounced _aitch-tee-tee-pie_").
- Features are benefits, not implementations: "Finds duplicate files even when they're renamed" beats "Uses xxHash with caching". The house shape: verb + **bold object** (sniffnet), or **Bold name** - benefit clause (Terminal.Gui); link each bullet to its docs section when a docs site exists (fiber).
- Tables where axes exist (options/defaults, platforms, you-want→you-get, requirement→install command); bullets for single-axis capabilities. Never swap.
- Examples: caption + ONE command per block (httpie); expected output after every command — `// => …` comment, pasted real stdout, or "Running it should output X" (choo, size-limit, edlib); ladder: simplest runnable case first, one new concept per step (hicat); heading = the user's scenario, body = the command (joe, shallow-backup's Recipes); config edits as ```diff fences with +/- lines (size-limit); dual ESM+CommonJS / ObjC+Swift variants where ecosystems fork; options/flags documented in one mechanical shape (Type/Default/one sentence, pageres) and closed with "appropriate when…" decision hints (edlib)
- Claim → evidence, same breath: numbers link their measurement, user logos link receipts (size-limit's percentages link the exact commits), gallery images link the notebook/code that produced them (notecharts)
- Sentence-case headings; no emoji in headings (anchors break, raw files age badly; the corpus's 24% emoji-in-heading rate is concentrated in the weakest third); no bolded-label bullets
- Banned: "This repository contains", "Welcome to", "Whether you're a beginner or an expert", "In today's fast-paced world", "Let's dive in", "blazing-fast", "seamless", "powerful", "comprehensive", "robust", "delve", "showcase", "testament"
- Say "is", not "serves as" or "stands as"
- No rhetorical questions answered in the next sentence; no rule-of-three padding
- GIFs augment written steps, never replace them (readmine): skimmers read faster than they watch, and embeds get blocked.

## Badges

6 max, every one true and externally falsifiable, each linking to its measurement — coverage badge to the coverage report (create-go-app's 88%-badge-linked-to-repo is the documented fraud), never to the badge image itself (JurisMercatus hrefs all badges to img.shields.io). No self-asserted badges ("Maintained-yes", "Documentation-complete", hardcoded coverage numbers): if nothing external computes it, no badge. CI badges embed the real workflow filename: read `.github/workflows/` first. Badge-rot audit before shipping: Travis, AppVeyor, Coveralls, gitter, LGTM, freenode are dead infrastructure — a lit dead badge is a maintenance lie. Zero badges is fine (size-limit, joe, hicat). Row discipline (yegor256): ≤5 per line, uniform height per line, grouped by meaning (health row vs meta row). Common snippets, replacing OWNER/REPO:

| Badge | Snippet |
|---|---|
| CI | `[![CI](https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/ci.yml)` |
| License | `[![License](https://img.shields.io/github/license/OWNER/REPO)](LICENSE)` |
| Release | `[![Release](https://img.shields.io/github/v/release/OWNER/REPO)](https://github.com/OWNER/REPO/releases/latest)` |
| Downloads | `[![Downloads](https://img.shields.io/github/downloads/OWNER/REPO/total)](https://github.com/OWNER/REPO/releases)` |
| npm | `[![npm](https://img.shields.io/npm/v/PACKAGE)](https://www.npmjs.com/package/PACKAGE)` |
| PyPI | `[![PyPI](https://img.shields.io/pypi/v/PACKAGE)](https://pypi.org/project/PACKAGE)` |
| Docker | `[![Docker Pulls](https://img.shields.io/docker/pulls/IMAGE)](https://hub.docker.com/r/IMAGE)` |
| Discord | `[![Discord](https://img.shields.io/discord/SERVERID)](https://discord.gg/INVITE)` |
| Matrix | `[![Matrix](https://img.shields.io/matrix/ROOM:server.svg)](https://matrix.to/#/#ROOM:server)` |

## Install mechanics

- Branch by intent, never one generic paragraph: end-user download vs dev build; local vs global (with a why sentence, htmlhint); deploy persona (Docker compose / bare Node / hypervisor script — mafl). Trivial OS differences go in one commented block (`# macOS and Linux, Homebrew`, `# OR for Windows users` — updo, GTruf, ft_transcendence); real prerequisite differences get separate collapsed blocks (Sameko).
- Declare the default: "### Swift Package Manager (Recommended)" (SDVersion); prefer a zero-install first path (`npx`, `go run ...@latest`, one-click deploy, Colab badge) when the ecosystem has one.
- Every path ends in the same verify command (`ogma --help`) or verbatim expected success output (voltagent's banner); GUI install ends with a visible proof step.
- Download tables link `/releases/latest/download/FILE`, never a versioned release (sniffnet); state "only download from these places" for binaries; pre-empt OS friction (SmartScreen click path + VirusTotal link) under the buttons.
- Requirements table maps each dependency to its install command; state minimum versions with the reason (revup: "git 2.45+... flags only present in newer versions"); bold the disqualifiers ("**Windows isn't supported**").

## Screenshots and assets

- The hero shot shows the app doing its main job; a 5-second GIF beats a paragraph. For CLIs script it with `vhs` so it regenerates when the tool changes.
- Pair media with its reproducible step: claim → command → GIF (revup's tutorial cadence). Gallery images should link the code/notebook that produced them (notecharts).
- Ship dark-mode logos: `<picture>` with a `prefers-color-scheme: dark` source (PostHog) or `#gh-dark-mode-only` fragments (amplication).
- One diagram that shows what-goes-in-what-comes-out beats a feature essay (nerd-fonts' Sankey; Mermaid renders natively on GitHub).
- Up to 6 screenshots; a 3-column markdown table keeps them tidy (Invidious); order them as the task flow, not an arbitrary gallery (iharsh234's Landing→Form→Charts).
- Alt text on every image, matching content (a mismatched alt exposes copy-paste); one-line caption under the hero.
- Reference only images that exist; verify with `search_files` or the contents API. No good image yet? `<!-- TODO: add a screenshot at docs/screenshot-main.png -->` in the draft, never an invented path — and never ship the TODO.
- Assets live in-repo or in the sibling `ORG.github.io` repo (hotlink from `raw.githubusercontent.com` after verifying 200). Never imgur/Dropbox/Google Drive — all observed rot vectors. No tracking pixels. No spaces in filenames. No base64-embedded SVGs.
- Sanitize screenshots: no emails, usernames, real personal domains, tokens, or keys visible.

## Social proof

Include only what's true, ranked by corpus frequency:

- Website link: first quick link when a site exists
- Chat channel (Matrix, Discord, IRC): under Community
- Forum or GitHub Discussions
- Contributing guide: one line plus a link to CONTRIBUTING.md
- Sponsors and donations: established projects only, placed below all content, asked once — the corpus's community tail is its uniformly weakest zone (repeated star-begging, blank sponsor slots, author-economy blocks). Never above the fold, never before Features.
- Live demo link or public instance: first-class proof, badge it if you have it
- Translation switcher row when real translations exist; wrong locale flags are worse than none
- Acknowledgements: one line crediting what inspired the project; "Prior art" naming inspirations + numbered differences when relevant (spark-plugin)
- Contributors: a link to /graphs/contributors or a contrib.rocks row; avatar walls only at project scale (choo's 120-line OpenCollective wall is pad)
- Skip stars, forks, issues, share-intent badges: the GitHub UI shows them, new repos read as needy. "How to cite"/DOI blocks are for academic tools only.

## Star History footer

`[![Star History Chart](https://api.star-history.com/svg?repos=OWNER/REPO&type=Date)](https://star-history.com/#OWNER/REPO&Date)`

House style (only 3% of exemplars run it): footer only, never a "Stargazers" content section, deferred for zero-star repos.

## Procedure

1. Gather facts: what the app does, archetype/genre, target platforms, install methods, license, chat and forum links, docs URL, CI workflow filename. `read_file`, `search_files`, `terminal`, or the GitHub API.
2. Inventory assets: logo, screenshots, GIFs. Verify every path you plan to reference.
3. Draft from `templates/README-template.md`; pull the archetype's moves from `references/archetypes.md`; delete what doesn't apply.
4. De-verbose pass: apply the depth rule, then the writing rules. Every cut fact keeps a home, inline or linked.
5. Honesty pass: limitations, comparison honesty, verify-after-install, quantified claims — pick from Honesty sells.
6. Verify against the checklist. Confirm every image path exists, then link-check with `scripts/link_check.sh`. Every URL must resolve. Interpret before editing: 404 = dead, relink or drop — for a moved GitHub repo `gh api repos/OWNER/NAME` follows the rename redirect and returns the live `full_name`; 403 on bot-blocking hosts (ko-fi, reddit) = confirm the target via search before dropping; never construct a URL from a plain-text mention — keep it plain text unless verified.

## Pitfalls

- Invented image paths and badge URLs (badges embed owner, repo, workflow names; read the real ones)
- Badge rot: keeping Travis/Coveralls/gitter lit after the infra died
- Profile-README toys in a project README: typing SVGs, stats cards, star/follow/share badges
- Hotlinking community badges unversioned: pin via jsdelivr commit SHA (`cdn.jsdelivr.net/gh/OWNER/REPO@<sha>/...`)
- Badge walls: Monkeytype runs 21, Vaultwarden 17; established projects get away with it, new ones read as insecure
- Heading-hierarchy abuse: one H1 max, real sections at H2 (all-H1 and decorated-H3-everything both empty GitHub's outline); fix anchors after renaming anything in a TOC
- Keeping a TOC in a sub-150-line README, or shipping an empty section when its content moved out
- Cutting detail without leaving the link
- "Features" that are implementation details, or screenshots with no text (invisible to search and screen readers)
- Advertising unshipped capability: "Coming soon" install paths, features on a roadmap listed among shipped ones
- Snippets that don't run: verify commands and copy-paste blocks compile before shipping (a stale example is a bug)
- Monetization above content; repeated star-asks; blank sponsor placeholder images
- Whole-README raw HTML or base64 decoration: unmaintainable raw files, broken outlines

## Verification checklist

- [ ] Logo or banner visible without scrolling (or TODO marker if none exists — never shipped)
- [ ] Pitch is one sentence, jargon-free, quantified where a number exists
- [ ] 6 or fewer badges, all externally falsifiable, each linking its measurement; CI workflow filename verified against `.github/workflows/`; no dead-infrastructure badges (Travis/Coveralls/gitter/LGTM)
- [ ] Hero screenshot or GIF shows real usage and maps to a real step (or TODO marker; live demo link if one exists)
- [ ] Library/CLI: copy-paste usage snippet within the first screen; dual-module variants where relevant
- [ ] 5-10 feature bullets, one line each, benefit-phrased (or omitted for tiny tools)
- [ ] Install is copy-paste, branched by intent, default marked, ends in a verify command or shown success output; downloads use `/releases/latest/download/…`
- [ ] Every teaching command shows its expected output (stdout paste, `// =>`, or "should output X")
- [ ] Total under 200 lines for apps (hard cap 250); libraries longer only while every section passes the depth rule
- [ ] One honesty artifact present (Limitations / "not for you if" / status badge / benchmark conditions)
- [ ] Every image path exists in the repo; `scripts/link_check.sh` reports every URL resolving; no imgur/Dropbox hosts, no tracking pixels
- [ ] Every cut fact has a linked home; no empty sections; every TOC anchor resolves
- [ ] No docs/ folder created to park a single slightly-over section (a `<details>` block is the other escape hatch)
- [ ] Social proof all true, monetization below all content and asked once
- [ ] Star History chart at the bottom (or deferred for zero-star repos)
- [ ] No personal data or plaintext personal emails in screenshots or text
