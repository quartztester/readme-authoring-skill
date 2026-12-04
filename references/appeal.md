# Appeal — what makes READMEs pop (mined, not vibes)

Method: 12 binary pop-factors computed over all 102 awesome-readme bodies,
cross-tabbed two ways (curator-praise words; ≥5k-star vs <500-star), then all
96 extractable pitch paragraphs read and ranked against each other.

## First: what "pop" is NOT

Measured lifts that died:
- **GIF/video hero**: 1.24 vs praise, 24% hi-star vs 36% lo-star — high-star
  files carry FEWER videos. Visuals don't sell; they prove (Law 4 job).
- **Try-CTA / deploy button**: 0.98 lift — presence-flat everywhere.
- **Comparison tables, disqualifiers**: flat or inverse vs stars — those are
  trust artifacts (Law 1), they close, they don't hook.
- **Emoji, badge walls, ASCII art**: novelty of the weakest third.

## What correlates (≥5k stars vs <500)

| rhetoric factor | hi-star | lo-star |
|---|---|---|
| second-person pitch voice | 100% | 89% |
| emotional lexicon (easy/simple/fast/fun/beautiful) | 71% | 58% |
| incumbent positioning (vs/unlike/better than) | 38% | 28% |
| problem-first opener | 14% | 9% |
| social proof (used by/who uses) | 29% | 9% |

But the binary factors are shadows; reading all 96 pitches isolated the
mechanism. Pop lives in **sentence engineering**, seven moves:

## The seven moves

1. **Open on the villain, not the category.** Nobody wants "a platform for
   X"; everybody recognizes a pain. QuickSwitch: *"Imagine you want to
   open/save a file. A dialog box will appear and you will need to manually
   search…"* radioactive-state: *"…it is still **a pain to update a complex
   state**."* areg-sdk: *"The hard part of a C++ system is rarely the
   algorithm. It is the **threads**, the **IPC** and the **integration
   code**."* The product then arrives as the rescue, not as a definition.
2. **Experience-check opener** for tools whose audience already suffers:
   *"If you've done data visualization in Python before, you've likely
   encountered these standard tools…"* (notecharts). Complicity before claims.
3. **A visceral number or metaphor, front-loaded.** "…generates 100
   screenshots from 10 different websites in just over a minute" (pageres).
   "A `.gitignore` magician in your command line" (joe). The test: could a
   reader repeat it at dinner?
4. **Verb-movie, not adjective-inventory.** size-limit: *"It checks every
   commit on CI, calculates the real cost of your JS for end-users and throws
   an error if the cost exceeds the limit."* Three strong verbs playing the
   product's daily life. Flat files say "is a comprehensive tool for…".
5. **You-empowerment close.** *"Focus on writing your code and thinking of
   the business-logic! The CLI will take care of the rest."* (create-go-app);
   *"Areg takes that work off your hands."* The reader buys a future, not a
   feature list.
6. **Rhythm: fragments and aftertaste.** *"Cross-platform. Intuitive.
   Reliable."* (sniffnet). *"just run the script, relax and take a cup of
   ☕ before your next release!"* (github-changelog-generator). Vary sentence
   length; let one beat land alone. doomemacs flatters an identity instead:
   *"tailored for Emacs bankruptcy veterans who want less framework in their
   frameworks."*
7. **Borrow status or name receipts.** *"used by FileShot.io"* (FileShotZKE,
   7 words and a client). *"built from the best parts of other fine watch
   libs"* (gaze — humility doubles as positioning). *"one of the most
   feature-rich unofficial GitHub clients"* (gitPoint — superlative inside a
   factual frame). lobe-chat: *"Add super-agents to the chats your team
   already uses"* — the word "already" quietly kills the migration objection.

## The flat-file signature (what "no pop" looks like in data)

*"X is a Y for Z. It supports A, B, and C."* Noun-definition + inventory:
re-frame, redoc, updo, ThePhish, kotlin-faker, dutrevis-plugin — plus every
file whose first paragraph wasn't a pitch at all (code fences or install
text where the hook should be: slide-webui-theme aside, that's ~15/96 files).
This is what an LLM writes by default and what v1.0's Laws 1-5 do not
prohibit: the laws make a README correct; correctness without a sell reads
as technically confident and commercially inert.

## Pop is not enough: page texture (layer 2)

Fixing only the pitch produces a sharp opener over a beige page. Two more
measurements over the corpus:

- **Media density**: only 12/102 files carry >2 media blocks — per-feature
  GIFs are NOT corpus-common — but the files that read as *alive*
  (QuickSwitch 6, radioactive-state 4, revup 4, supabase-plus 4) cluster at
  the top of that ranking. Motion sells proportionally to how much of the
  product is motion.
- **Voiced headings are a myth**: 0/102 markdown files use "The Problem /
  The Solution" H2s (Bridge's problem/solution lives in a table and prose,
  not headings); 3/102 have any voice-y heading. The corpus's pop pages get
  their texture from **block-type alternation**, not title cleverness:
  Bridge = praise-the-competitor table → numbered mechanism story → diagram
  → when/what's-reachable guarantees table → failure-mode prose warning →
  checked/unchecked roadmap. No two adjacent blocks are the same shape.
  A wall of six identical bullets after one static screenshot = beige, no
  matter how good the pitch paragraph is.

Texture moves for an asset-poor repo (the honest ceiling, all evidence-free
legally): numbered **mechanism story** ("how the thing actually works",
Bridge/PostHog), **sourced alternatives table** (every external number
linked + check-dated; give rivals their ✅ — Anthias being free-self-host
too is a feature of your honesty, not your weakness), one **guarantees/
failure-mode** block. And ship the asset gap as a capture recipe: a maintainer
TODO comment specifying exactly the one GIF that would carry the page
(2-pane: click dashboard → kiosk window flips same instant) rather than
shipping no media silently or inventing paths. Never fabricate the receipt
to get the hook — including the media.

## Brevity is the delivery mechanism (the budget law)

Measured pitch lengths across the 96 extractable first paragraphs: **median
24 words**, p25 15, p75 45, p90 66. The loud files sit at the SHORT end, not
the long one: "Client-side, open-source zero-knowledge encryption used by
FileShot.io." (7 words); "Application to comfortably monitor your network
traffic. Cross-platform. Intuitive. Reliable." (10); "`stronghold` is the
easiest way to securely configure your Mac." (10); "Generic CLI tool to
automate versioning…" (11). Only >90-word files: Bridge (155 — earns it by
making the whole page the story) and two bottom-quartile files. The seven
moves are a menu, not a script: **pick two, ship, get out**. Stacking all
seven into one paragraph produces a 130-word pitch — a real regression this
skill shipped in its own demo before the corpus numbers caught it. Word
budgets: pitch ≤35 words (aim ~24 + optional rhythm fragment on its own
line); feature bullets ≤12 words benefit-only (implementations belong in the
mechanism section, not the menu); subtitle ≤14 words; every table cell ≤4
words where possible; no two adjacent blocks same shape (texture) AND page
short (brevity) — texture justifies itself by replacing prose, never by
adding sections.

## Pop stays honest

Every move above is bound by Law 1: numbers must be measured, villains must
be real, receipts must link. "Imagine a 10x faster workflow" is slop with
teeth; "100 screenshots in just over a minute" is pop with a test suite.
If the project has no demo, no numbers, no users yet — the honest pop is the
mechanism story ("You publish to GitHub Pages, Cloudflare Pages, …") and the
villain paragraph; never fake the receipt to get the hook.
