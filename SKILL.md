---
name: readme-authoring
description: Reconstruct dual-audience READMEs that sell; brevity budgets enforced.
version: 1.2.0
author: quartztester, Hermes Agent
license: AGPL-3.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [readme, docs, writing, github, project-page]
    related_skills: [humanizer]
---

# README authoring

Reconstructed from the evidence, not from README folklore. Evidence base: **all 102 curated awesome-readme examples** (first screens of all 102 read directly; nine dissected line-by-line in `references/anatomy.md`; section orders mined from all 102 skeletons in `references/formats.md`), 21 heavily-starred apps (Godot, Invidious, Vaultwarden, Monkeytype… 172→118k stars), 9 architecture docs, 7 canonical essays (Preston-Werner, thoughtbot, yegor256, matklad, TOAST UI's measured case study…), the standard-readme spec. Full stats: `references/awesome-readme.md`; per-archetype playbooks: `references/archetypes.md`.

Use for: writing a new README, de-verbosing a bloated or AI-generated one, reviewing one. Rewriting a README you don't own (demo, showcase, PR draft): `references/demo-rewrite.md`. Not for: docs sites, API references, CONTRIBUTING.md, SECURITY.md, profile READMEs.

## The model

A landing page with exactly two readers. **Visitor**: "what is this, what does it look like, can I use it?" — reads the first screen, then bails or installs. **Evaluator**: "does CI pass, how do I run it, what's the license?" — jumps between badges, install, links. Inline only what one of them needs right there; everything else is a link. (A third reader is arriving: AI agents — served by one collapsed `<details>` naming MCP/llms.txt endpoints, but only when those endpoints exist.)

Two measured facts kill most conventional wisdom: star count changes nothing about good format (>1k-star and sub-1k curated examples are statistically identical on length, TOC, badges — quality is a writing choice), and there is **no dominant template** (19/102 curated files have no clean heading flow; no 6-section signature repeats more than twice). What separates good from bad is five laws:

### Law 1 — claim → evidence, same breath

The corpus's only reliable quality signal: disclosed truth beats polish.

- Numbers link their measurement; benchmarks carry conditions — hardware, OS, date, raw-data link, ideally a "measure your machine" recipe (areg-sdk). Undated chart PNGs rot silently.
- User logos link receipts: size-limit's "reduced 25%" links the exact commit. Gallery images link the notebook that produced them (notecharts).
- Every command shows its expected output — pasted stdout, `// => …`, "Running it should output X" — so the reader can tell success from failure (edlib, choo, size-limit).
- Honesty artifacts, pick those that fit: Limitations section; **"not for you if…"** disqualifier (slate); maturity badges over hype (`Status-Working Prototype`, Bridge); unchecked roadmap boxes; comparison tables containing rows you lose — the honest ❌ sells every ✅ beside it; support boundaries stated bluntly (PostHog self-host: "we do not provide customer support"); machinery you can't vouch for gets disclosed (ogma's machine-translation note).
- No "Coming soon" install paths; omit until shipped. Quantify or delete: every unquantified superlative in the corpus co-occurs with typos.

### Law 2 — the first screen is the contract

Curator notes across the 102 rank exactly what earns inclusion: pitch (70 mentions), demo visual (69), logo (66), badges (60). 91% lead with an image. The contract, in order: **logo/banner → one-sentence pitch → ≤6 true badges → one proof visual → quick links**. Proof ranks: live demo link > GIF of the thing working > screenshot > none; none gets a TODO marker in the draft, never an invented path, never shipped. One exception overrides the contract: a state-changing warning (deprecation, version wall) legitimately outranks the pitch (dbt, tui.editor).

### Law 3 — genre chooses the shape

- **App / service**: a landing page — curated median 126 lines. Install + proof, depth behind links. **Library / CLI / component**: usage documentation — medians ~250 lines, 4-8 code blocks; the usage snippet IS the product demo. Serve one genre; a file serving both serves neither.
- The first real section is a genre decision, not a template slot: install (23/102 — library default), why/motivation (19 — when the category needs justifying), features (16 — app default), usage (9 — snippet-as-pitch).
- Obey the mined partial orders (counts 20:0 to 27:6): install before usage; usage before contributing; **contributing before license — never violated**; when a Why exists it leads; license closes the file (31/83).
- Depth is progressive: 10-word pitch → 4-word bullets → one-command example → `<details>` → external docs via arrow links ("→ See [docs] for more details" — release-it repeats it ten times).
- Never inline: architecture prose (link `ARCHITECTURE.md` — esbuild/Tauri/Redis/matklad pattern), API reference beyond a small lib's surface, changelogs, full flag lists, dev setup, long credits. QuickSwitch's 562-line inlined manual is the cautionary classic.
- Then take the archetype's moves from `references/archetypes.md` (library, CLI, desktop, mobile, service, framework, hardware, data science, plugin, personal, catalog, agent-facing). Mixed products split like pageres ↔ pageres-cli: name both parts, cross-link, never duplicate.

### Law 4 — snippets are code

A stale example is a bug; docs get code discipline:

- One command or one config edit per fence; config edits as ```diff fences with +/- lines; caption each fence, heading = the user's scenario.
- Ladder: simplest runnable case first, one new concept per step (hicat's three fences are the whole model).
- Options in one mechanical shape — `Type:` / `Default:` / one sentence (pageres) — so the API reads like a table; close each with "appropriate when…" decision hints (edlib).
- CLIs may paste `--help` output as the flag reference: stays true, zero drift. Dual ESM+CommonJS (or ObjC+Swift) variants where ecosystems fork.
- Before referencing anything real: execute every command, read `.github/workflows/` for the actual CI filename, use `/releases/latest/download/…` URLs, verify every image path exists.

### Law 5 — voice is quarantined

Personality is a feature with a zip code: Philosophy, FAQ, naming jokes, pronunciation notes ("pronounced _aitch-tee-tee-pie_") carry the voice; the pitch and the API stay dry. The pitch itself: what it does and how you use it, one plain paragraph — FileConverter's model sentence; trigger-moment openers (QuickSwitch) when the pain is concrete; generous-then-gap positioning against named incumbents when rivals exist ("matplotlib: excellent for publication-quality statics, but…").

Banned everywhere: "This repository contains", "Welcome to", "Whether you're a beginner or an expert", "In today's fast-paced world", "Let's dive in", "blazing-fast", "seamless", "powerful", "comprehensive", "robust", "delve", "showcase", "testament". Say "is", not "serves as". No rhetorical-question openers, no rule-of-three padding, no emoji in headings (concentrated in the corpus's weakest third; anchors break), sentence-case headings, tables only where axes exist, GIFs augment steps never replace them.

### Law 6 — sell the change, not the category

Laws 1-5 make a README correct; correct without a sell is inert. Across the corpus, pop is not GIFs or badges (GIF presence is actually *inverse* to stars) — it is sentence engineering in the pitch, seven moves with named exemplars in `references/appeal.md`: open on the villain, not the category ("The hard part of a C++ system is rarely the algorithm. It is the **threads**, the **IPC**… Areg takes that work off your hands"); experience-check for suffering audiences ("If you've done data visualization in Python before…"); one visceral number or metaphor the reader can repeat at dinner ("100 screenshots from 10 websites in just over a minute"; "A `.gitignore` magician in your command line"); verb-movie instead of adjective-inventory ("checks every commit, calculates the real cost, throws an error"); you-empowerment close ("Focus on writing your code. The CLI will take care of the rest."); rhythm — one three-word fragment landing alone ("Cross-platform. Intuitive. Reliable."); receipts that borrow status ("used by FileShot.io", "built from the best parts of other fine watch libs"). The flat signature to edit out: *"X is a Y for Z. It supports A, B, and C."* — noun-definition plus inventory is the LLM default and dies on sight. Pop stays under Law 1: every hook must have a receipt; no demo and no numbers yet, sell the mechanism and the villain honestly.

A good pitch over a uniform page is still beige — **texture is layer 2**: pop pages alternate block types (mechanism story, guarantees table, sourced alternatives table, prose warning, diagram, media) so no two adjacent blocks share a shape; the alive files cluster at the top of the media-density ranking (12/102 carry >2 media blocks — QuickSwitch 6, revup 4). Asset-poor repos: write the mechanism story and the check-dated alternatives table, and ship the media gap as a maintainer capture-recipe TODO comment, never invented paths or fabricated receipts.

Both layers obey the **budget law** — brevity is how pop lands: corpus pitch median is 24 words (p90 66) and the loudest files are ≤12 ("…zero-knowledge encryption used by FileShot.io.", "Cross-platform. Intuitive. Reliable."). The seven moves are a menu, not a script: pick two. Hard caps: pitch ≤35 words, feature bullets ≤12 words benefit-only (implementations live in the mechanism story), subtitle ≤14, table cells ≤4. Texture replaces prose, never adds sections.

## Assembly

`templates/README-template.md` is a parts bin, not a form. Include per trigger, order per Law 3:

| part | include when | shape |
|---|---|---|
| pitch | always | Law 6's seven moves; opens on the villain or the experience-check, ends on the reader's future — never "X is a Y for Z. It supports A, B, C." |
| Why / positioning | category needs justifying | generous-then-gap vs named incumbents; a disqualifier paragraph works better than a brag |
| proof visual | near-always | hero shows the product doing its main job; one-line caption; order galleries by task flow, ≤6 shots, 3-column table keeps them tidy |
| badges | all three rules hold | true, links its measurement, infra alive — see Badges |
| quick links | links exist | one line, Website first; anchor-pill row past ~150 lines; TOC only past ~300, `<details>` past ~400 |
| Features | apps yes, libraries skip | 5-10 one-liners, benefit-phrased (never implementations), **bold payload word**; "you-want→you-get" tables beat bullets for choice-stage products |
| install | always | see Install mechanics |
| usage ladder | library/CLI | Law 4 |
| comparison | real rivals | rows you lose included; self-graded strawmen are worse than none |
| limitations | ≥1 honesty artifact | Law 1 menu |
| FAQ | recurring real questions | `<details>`; jargon etymology welcome (edlib decodes HW/SW) |
| community / contributing | always | one line + link each; contributing NEVER after license |
| acknowledgements | always | upstreams, inspirations, the humans behind borrowed parts ("created and supported by @handle") |
| sponsors / monetization | established only | below all content, economics explained before the ask, asked once |
| agent block | MCP/llms.txt exist | one collapsed `<details>` naming them |
| Star History | non-zero stars | footer snippet, never a content section: `[![Star History Chart](https://api.star-history.com/svg?repos=OWNER/REPO&type=Date)](https://star-history.com/#OWNER/REPO&Date)` |

**Depth gate, every section**: ≤300 words inline; 300-500 tighten first; >500 words or a >15-row table moves to an existing docs home — else a `<details>` block (informative summary while collapsed, no H2s inside, never around install/usage). Nothing factual gets deleted: every cut fact keeps a home. Don't create `docs/` to park one section. Hard caps: app ~200 lines (250 max); libraries longer only while every section passes the gate.

## Install mechanics

- Branch by intent: end-user download vs dev build; local vs global (with a why sentence); deploy persona (Docker compose / bare Node / hypervisor script). Trivial OS differences go in ONE commented block (`# macOS and Linux, Homebrew` / `# OR for Windows`); real prerequisite differences get separate collapsed blocks.
- Declare the default ("### Swift Package Manager (Recommended)"); put a zero-install path first when the ecosystem has one (`npx`, `go run …@latest`, one-click deploy, Colab).
- Every path ends in the same verify command or verbatim success output; GUI installs end with a visible proof step.
- Downloads: `/releases/latest/download/FILE`; "only download from these places" for binaries; pre-empt OS friction under the buttons (SmartScreen click path + VirusTotal link).
- Requirements table maps each dependency to its install command; state minimum versions with the reason; bold the disqualifiers ("**Windows isn't supported**").
- Gotcha callouts (`> [!WARNING]` / `[!NOTE]`) at the step where they bite, expanded in `<details>` below — not in a distant Troubleshooting section.

## Badges

≤6, each true, externally falsifiable, linking its measurement — coverage badge to the coverage report (create-go-app's badge-to-repo is the documented fraud), never to the badge image itself. No self-asserted badges ("Maintained-yes", hardcoded percentages): if nothing external computes it, no badge. Dead-infra audit before shipping: Travis, AppVeyor, Coveralls, gitter, LGTM, freenode — a lit dead badge is a maintenance lie. Zero badges is fine (size-limit, joe, hicat). Row discipline (yegor256): ≤5 per line, uniform height, grouped by meaning. Replace OWNER/REPO/PACKAGE:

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

## Assets

Hero = the product doing its main job; script CLI GIFs with `vhs` so they regenerate. Pair media with its reproducible step: claim → command → GIF. Dark-mode logos (`#gh-dark-mode-only` or `<picture>`). One inputs→outputs diagram beats a feature essay (nerd-fonts' Sankey; Mermaid renders natively). Alt text matches content; captions one line. Assets in-repo or sibling `ORG.github.io`; never imgur/Dropbox/Drive (observed rot vectors); pin community badges by jsDelivr commit SHA. Sanitize screenshots: no emails, usernames, real personal domains, tokens. No tracking pixels, spaces in filenames, or base64-embedded SVGs; no whole-README raw HTML (unmaintainable raw files, broken outlines); heading hierarchy: one H1 max, real sections at H2.

## Anti-pattern registry (all observed, all named)

**Trust**: badge hrefing the badge image (JurisMercatus); self-asserted badges; hardcoded coverage fraud (create-go-app 88%); lit dead infra; roadmap features listed as shipped (supabase-plus); star-asks above the fold (PlexRipper, node-chat — always bottom-quartile files); repeated star-begging and blank sponsor slots (the corpus's community tail is its uniformly weakest zone); avatar/sponsor walls at small scale; typing/stats cards in a project README; unexplained monetization.
**Attention**: raw link-definition tables leaking before the pitch (dowjones, zenml); doctoc TOC as line 1 (github-changelog-generator); figlet ASCII walls (lterm); course-assignment boilerplate — one template family dominates the bottom quartile (ma-shamshiri ×3); TOC in a sub-150-line README; empty section left after its content moved out; screenshots with no text (invisible to search and screen readers); 562-line inlined manuals (QuickSwitch).
**Structure**: all-H1 files and decorated-heading walls (both empty GitHub's outline); template sections kept after the genre says drop them; versioned download URLs that rot on release.
**Runnable**: multi-command fences; GIF-only instructions; snippets that don't run.

## Procedure

1. **Facts**: purpose, genre/archetype, platforms, install paths, license, chat/docs links, CI workflow filenames, release asset names. `read_file`/`search_files`/`terminal`/GitHub API — never invent any of it.
2. **Assets**: inventory logos/screenshots/GIFs; verify every path you will reference; badge-infra death check; screenshot privacy scan.
3. **Assemble**: Law-2 first screen, then the parts table in Law-3 order, depth gate per section, archetype playbook open.
4. **Passes, in order**: evidence (every claim carries its receipt) → disclosure (depth gate) → runnable (execute every fence) → voice (Law 5) → honesty (pick the artifact that fits).
5. **Verify**: checklist, then `scripts/link_check.sh` — every URL resolves. Interpret before editing: 404 = dead, relink or drop (`gh api repos/OWNER/NAME` follows rename redirects); 403 on bot-blockers (ko-fi, reddit) ≠ dead, confirm via search; never construct a URL from a plain-text mention.

## Checklist (mirrors the laws)

- [ ] **L1** ≥1 honesty artifact; every number sourceable; benchmarks carry conditions; every teaching command shows expected output; no unquantified superlative; no unshipped capability advertised
- [ ] **L2** logo → pitch → ≤6 true badges → proof visual → quick links above the fold (TODO markers only in drafts)
- [ ] **L3** genre picked and served consistently; first section matches the genre; contributing before license; license last; nothing inlined that Law 3 says to link; app ≤250 lines; every cut fact has a home; TOC anchors resolve
- [ ] **L4** every fence atomic and actually executed; diff fences for config edits; CI workflow filename verified; `/releases/latest/download/…` links; gotcha callouts at bite points
- [ ] **L5** slop list clean; voice only in Philosophy/FAQ/pronunciation slots; sentence-case headings, no emoji in headings, one H1
- [ ] **L6** pitch ≤35 words opening on villain or experience-check; feature bullets ≤12 words, benefit-only; no two adjacent blocks share a shape; every hook carries a Law-1 receipt; texture replaced prose rather than adding sections
- [ ] **House** every image path exists; `scripts/link_check.sh` green; no imgur/Drive hosts or tracking pixels; no personal data or plaintext personal emails; monetization below all content, asked once; badge row ≤6 and uniform
