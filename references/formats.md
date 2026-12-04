# Common README formats — mined from the 102-example corpus

Every claim here is computed from the actual H2 skeletons of all 102 curated
READMEs (`research/example-skeletons.json`, sequences in `research/seqs.json`,
first-screen digests in `research/digest-firstscreen-*.md`), not from opinion.

## There is no single template

19/102 have no clean markdown H2 flow at all (HTML tables-as-nav, flat H1
walls, or badge-only skeletons). No 6-section signature appears more than
twice. What good READMEs share is a small set of **partial orders**, not a
form to fill.

## Opening section (first H2, TOC excluded)

| first section | n | reading |
|---|---|---|
| install / getting started | 23 | library & CLI default — pitch, badges, GIF, then straight to install |
| why / motivation | 19 | problem-driven products; why comes first when the category needs justifying |
| features | 16 | app default; pitch then features before anything else |
| usage | 9 | snippet-as-demo tools (hicat, size-limit pattern): usage IS the pitch |
| docs / demo / contributing | ≤3 each | rare, usually catalog or infra repos |

Median positions (present files only): why 0, features 1, install 1, usage 2,
docs 2, architecture 3, contributing 3, community 4, acknowledgements 4,
license 5. License is the last section in 31 of the 83 orderable files.

## Hard ordering invariants (observed counts, A-before-B : B-before-A)

- contributing → license: **20:0** — contributing never after license
- usage → contributing: **20:3**
- install → usage: **27:6** (exceptions: usage-as-pitch libraries)
- features → usage: **19:4**
- why → install: **11:5** — when a Why section exists, it leads
- why → features: 7:4 — weak preference, not a rule
- sponsors never lands after license (0:2; it either precedes license or is absent)

## Four recurring genre skeletons (as actually observed)

1. **App/desktop**: hero image → pitch → badges → Features → Install/Download
   (store buttons + package managers) → config/GIF gallery → Community →
   Contributing → License → (footer: Star History or sponsor ask)
2. **Library** (sindresorhus/edlib house): logo+badges → pitch with ONE usage
   line ("as simple as:") → Install → Usage ladder → API reference with
   per-option `Type:`/`Default:` lines → Related/Built-with → License.
   Options documented mechanically identically — the API block reads like a table.
3. **Framework/large** (choo/slate house): hero → quick links → TOC → Features
   → full runnable Example → Philosophy (voice slot) → concept sections →
   API → FAQ → Support → License. 300+ lines with TOC is native here.
4. **Scientific/ds** (edlib/notecharts house): DOI/paper badge → pitch →
   one-line invocation → Features with *why-this-is-appropriate* italic notes
   → integration approaches with tradeoffs → complexity section (O(T·Q)) →
   publication block → FAQ on jargon etymology.

## First-screen composition (read directly, all 102)

Winning pattern: ≤3 visual lines (logo/banner) → bolded one-sentence subtitle
→ short pitch paragraph BEFORE or immediately after ≤6 badges → proof visual
→ quick-links row. Deviations found by direct read:

- **Star-ask above the fold** (PlexRipper, CCOSTAN, aimeos, node-chat,
  Clean-Coder-AI): "⭐ Star us — it helps pay the rent!" as first prose.
  Never in the top examples; always in the bottom third.
- **Leaked machinery** (dowjones, zenml): raw reference-style link
  definitions before the pitch; doctoc TOC as line 1 (github-changelog-generator).
- **ASCII art wall** (lterm): 7 lines of figlet before any content.
- **Course-assignment template** (ma-shamshiri ×3): identical `<ol><li>` HTML
  TOC, "COMP 6721 Project Assignment" — the awesome-readme bottom quartile is
  overwhelmingly this template family.
- **Quick-links-first** (refine, dvc, slate, httpie): links row precedes even
  the title — works because the pitch is line 4, not because links belong first.
- **Callout-first** (dbt: version-wall `[!WARNING]`, tui.editor: deprecation
  notice, doomemacs: squatting-domain warning): state-changing warnings
  legitimately outrank the pitch.

## Craft moves only visible in full reads (9 exemplars dissected)

See `references/anatomy.md` — full dissections of httpie, pageres, hicat,
size-limit, Bridge, notecharts, choo, slate, edlib.
