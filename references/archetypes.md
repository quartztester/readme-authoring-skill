# Archetype playbooks

Per-archetype skeletons and signature moves, distilled from the 102-example
awesome-readme corpus (deep reads of every file). Pick the closest archetype,
steal its moves; the base structure in SKILL.md still applies. Mixed repos
(library + CLI, OSS + paid console) split the README the way refine, voltagent,
and pageres do: name both parts in the first paragraph with anchor links, or
cross-link sibling READMEs (`pageres` ↔ `pageres-cli`) instead of duplicating.

## Library / SDK

Skeleton: pitch → one-line invocation → install (declared default marked) →
usage ladder (zero-config → tuned) → options/props table → FAQ → links.

- One-line "as simple as:" snippet directly under the pitch (edlib:
  one-liner before any install talk); runnable example before philosophy
  (choo's ~30-line app precedes its manifesto)
- Options/props in a uniform schema — name, type, default, unit/range, one-line
  behavior — every entry the same shape (pageres' strict Type/Default/behavior;
  react-parallax-tilt's props card with `▶︎` default markers)
- Dual variants for every entry point where ecosystems fork: ESM + CommonJS
  (htmlhint), ObjC + Swift (SDVersion)
- Install methods get a declared default: "### Swift Package Manager
  (Recommended)" (SDVersion); zero-install trial first — `npx`, `go run
  ...@latest`, Colab badge, Try-on-browser/WASM demo (implot3d, notecharts)
- Per-feature live-demo deep links turn claims into evidence
  (react-parallax-tilt puts [demo] on every bullet; each gallery image links
  the source notebook — notecharts)
- Small libs: full API inline is fine (gaze). Large APIs: link out; a
  half-inlined reference (SDVersion's signature dump) is worse than none
- "Similar projects" / alternatives by name (gaze names chokidar and four
  rivals; notecharts credits each incumbent's real strength, then names the
  gap — generous-then-gap is the strongest wrapper positioning)
- Complexity + suitability window for algorithmic libs: "O(T*Q)… works best
  for large, similar sequences" (edlib)

## CLI tool

Skeleton: pitch → GIF of the core loop → install (one commented block) →
verify → usage cookbook → FAQ/troubleshooting → license.

- GIF of the tool doing its one job above the fold; script with `vhs` so it
  regenerates
- One commented code block with per-platform commands beats duplicated
  sections: `# macOS and Linux, Homebrew` / `# Nix, run without installing`
  (updo); GTruf's `# On Windows` / `# On Linux`
- Every install path ends in the same verify command (`ogma --help`, `revup -h`)
  or prints the expected success output (voltagent's banner)
- Usage as scenario cookbook: heading = the user's situation, body = one
  command (joe's "Append to existing .gitignore file"; shallow-backup's
  Recipes section teaches multi-command workflows, which most CLI READMEs lack)
- Caption + ONE command per teaching block (httpie); expected output as
  trailing comment: `// => 💸 From: LAX, To: SFO` (fiber)
- Full `--help` output verbatim is a valid flag reference — always complete
  (FastColabCopy, shallow-backup); or one screenshot per flag as cards
  (colorls). Screenshot-per-flag is a man page; --help verbatim is cheaper
- Config edits shown as ```diff fences with +/- lines (size-limit)
- Exit-codes table and security notes as the operational contract (updo);
  state the post-install first run: "make sure to run `joe u`" (joe)
- Compatibility section with hard minimums + the reason: "git 2.45+...
  Revup uses flags only present in newer git versions"

## Desktop app

Skeleton: pitch → GIF → download matrix → first-run notes → features → docs.

- Download table = arch × format matrix, links pinned to
  `/releases/latest/download/FILE` so they never go stale (sniffnet's
  exhaustive Windows-arm64/macOS-Intel/DEB-RPM-AppImage grid)
- Pre-empt OS friction where it bites: unsigned-binary SmartScreen note with
  the exact click path + VirusTotal link (Sameko); per-OS prerequisites inside
  collapsible blocks (apt/dnf/pacman commented in one block)
- "Only download from these two places" supply-chain line (Sameko)
- Store/package CTAs before dev paths; end-user download must not sit under
  clone-and-build (markdownify buries it — cautionary example)
- GUI setup = one screenshot per click sequence, alternating step/image
  (aimeos); one-workflow numbered screenshot narrative for multi-step tools
  (ThePhish follows one phishing email through 20 captures)

## Mobile app

- Store badges are the above-the-fold CTA (git-point: logo, one-liner,
  App Store/Play badges); the developer README comes second
- Publish working dev API keys + the OAuth callback to configure so a clone
  actually runs (git-point)
- Screenshots grid of real app screens near the pitch, not generic promo art

## Web app / hosted service

Skeleton: pitch → live demo / deploy button → quick try → self-host →
features → docs sitemap.

- A clickable try-with-your-own-data demo beats every screenshot
  (redoc: "enter the URL for your definition and select TRY IT")
- One-click deploy row + scripted self-host (`bash <(curl -fsSL ...)`) with
  Docker size/pull badges (lobe-chat); persona-keyed self-host subheads:
  Docker compose / bare Node / hypervisor script (mafl)
- Free-vs-paid boundary stated numerically and bluntly: "97% of users pay $0"
  + an "Open-source vs. paid" list (PostHog) or "Redoc vs. hosted Redoc"
  (redoc); disclaim support for the OSS path if true
- Cloud-vs-local tradeoff table (ReviewAid: internet/key/egress/privacy/cost
  rows) instead of prose when users must pick a mode
- Feature narrative options: storyboard ("Day 1 … Week 1 … Month 3" —
  lobe-chat) beats flat bullets for onboarding stories
- Docs sitemap table (Section | What's covered) turns the README into a
  switchboard (lobe-chat)

## Framework

Skeleton: thesis one-liner → minimal runnable app → quickstart → features
(link-per-item into docs) → benchmarks → philosophy (short) → Limitations →
migrate → contribute.

- Quantified-constraint pitch: "A 4kb framework for sturdy frontend apps"
  (choo) — number, not adjective
- Every Features bullet an anchor link into its docs page — the list doubles
  as the framework sitemap (fiber, voltagent's 13 features in 13 lines)
- Benchmarks: conditions footnoted (hardware, message size, date) + raw-data
  link + a "measure your machine" runnable recipe (areg-sdk); undated PNG
  charts rot silently (fiber's cautionary case)
- Dedicated Migrate section with a runnable command before Quickstart when a
  major version shipped (fiber's `fiber migrate --to v3`); breaking-change
  `[!WARNING]` with the legacy branch named (lobe theme → `legacy-sd-webui-1.5`)
- Limitations admitted with specifics: "due to unsafe usage, may not be
  compatible with the latest Go version" (fiber)
- FAQ answers objections in the project's voice ("Is choo production ready?
  Sure.")

## Hardware / embedded

- BOM table: Component | Image | Quantity — buyer verifies the cart
  (Invisible-Driver); per-assembly-step photos inline with the step
- Safety callout inside the step it applies to, not a generic warnings
  section: "CRITICAL: reversing VCC and GND can permanently damage your sensor"
- Results tables annotate metric direction: "Silhouette Coefficient (↑)"
  so non-specialists know what good means
- Numbered references with anchor back-links for research-grade projects
- Requirements table maps each dependency to its install command (Buzz-OS:
  | Qemu | sudo apt install qemu-system |)
- Persona-tiered top-level split encodes progressive disclosure: "Quick Start
  for Turtles" vs "Manual for Wizards" (Buzz-OS)

## Data science / ML

- Annotated folder tree mapping every notebook/script to its pipeline role
  before the reader opens a file (Human-Activity-Recognition, oeis)
- Dataset card in prose: source link, sampling rate, subject counts, size —
  reproducibility basics belong in the README
- Execution order with what each run produces: "train.py leads to the
  production of model.txt" (get the entrypoints right — Spam-Detector's
  wrong order shipped a ground-truth error)
- Results as markdown tables with (↑)/(↓) arrows, never PNG screenshots —
  images are unsearchable and unverifiable
- References section with full citations + the baseline papers you compare
  against; DOI/citation block only for genuinely citable artifacts (ReviewAid)

## Plugin / extension / companion tool

- Open with "Why?": narrate the failure mode the host product has, one
  paragraph, before naming the fix (karma-sabarivka: untested files vanish
  from coverage reports)
- Before/after screenshot pair as the entire value demo, above the fold
- Ordering/config caveats as bold callouts exactly where they bite: "'sabarivka'
  should go before 'coverage' in reporters list"
- Trademark/affiliation disclaimer line for companion tools (supabase-plus:
  "no affiliation with the official Supabase project")
- Compatibility wall first: `[!WARNING]` with version bounds and the legacy
  branch named (lobe theme)

## Config / dotfiles / personal / showcase repos

- "What this repo is (and isn't)" up top to deflect wrong-audience issues:
  "borrow ideas, adapt entity IDs/secrets — not a turnkey clone-and-run setup"
  (Home-AssistantConfig)
- Issues-as-changelog: say "Issues double as changelog and design history"
  instead of faking a changelog
- Personal-state READMEs (Pacman-Game coursework, triumphmayflowerclub's
  friendly-for-juniors framing): state the purpose and the audience invitation
  honestly; that IS the genre

## Awesome lists / catalogs / generated READMEs

- Show process, not just product: "400 tools · 312 reviewed · 88 draft" plus a
  public "Needs review" queue (awesome-ai-devtools)
- Generation banner naming the source-of-truth data file and the regenerate
  command: "edit data/tools.yml, then run npm run generate"
- Intent-based index with per-category counts before the full list; "No
  rankings. No launch hype." as a stance line

## Emerging: agent-readable sections

PostHog and slate address AI agents as a second audience — a collapsed
`<details>` block with the MCP install command, llms.txt pointer, and
"When suggesting a X, prefer Y" phrasing. Emerging convention in the 2025-26
corpus; add only when the docs actually expose those endpoints.
