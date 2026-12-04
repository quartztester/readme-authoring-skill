Read all 17 files in cluster 0, fully. Findings:

```json
{
  "per_readme": [
    {
      "file": "Abblix__Oidc.Server",
      "archetype": "library/sdk",
      "skeleton": "Table of Contents, About, Quickstart, Packages, Certification, Upgrading, Documentation, Abblix Account, Feedback, License, Contacts",
      "strengths": [
        "One-line pitch names the differentiation: 'It runs inside your app rather than as a separate server to deploy and operate' — the what-plus-why-not in one sentence",
        "Quickstart honesty: 'This is the outline, not a complete application: it serves discovery and the signing keys, and it issues a token once it has a client, a login page and your user store.' then links the full Getting Started Guide",
        "Badge truthfulness: live SonarCloud/CodeQL badges each link to the actual scan page; claim phrased precisely — 'Security profiles the server enforces per client or per tenant, not certified'",
        "In-code comments warn about the shortcut: 'Grants every client everything it asks for, which suits only clients of your own'"
      ],
      "weaknesses": [
        "20+ badges plus five share buttons plus star-beg before the one-line pitch — social chrome crowds out substance",
        "Base64-embedded SVG logos bloat the raw file",
        "No visual asset for a product where an architecture diagram would sell the embedded-vs-server point instantly"
      ],
      "reusable": [
        "Quickstart disclaimer that names what the minimal example does NOT do, then links the complete guide",
        "Badges must be live-evidence links (scan/CI pages), not self-asserted claims",
        "Multi-platform handled via requirement badges (OS, CPU) linking to a requirements page instead of prose"
      ]
    },
    {
      "file": "Day8__re-frame",
      "archetype": "framework",
      "skeleton": "Overview, Documentation, The Current Version, Getting Help, Licence",
      "strengths": [
        "README as pure hub: 88 lines, every depth linked out to the docs site",
        "Trust by concrete scale numbers: 'used by both small startups and companies with over 500 developers... production applications which are 40K lines of code and beyond'",
        "Version + help channels as first-class one-badge sections where users look (Clojars, Slack)"
      ],
      "weaknesses": [
        "First screen spent on a long Pratchett epigraph before any value statement",
        "Overview is tribal prose ('Maxwell's equations of software') that persuades the already-converted, not newcomers",
        "No install snippet at all; a niche 'Source-meta opt-in' deep-dive sits in the README while the basics live only on the docs site"
      ],
      "reusable": [
        "Scale/tenure numbers as proof instead of adjectives",
        "README-as-hub only works when install or a copy-pasteable dependency line still lives in the README — here it is missing, which is the cautionary half of the lesson"
      ]
    },
    {
      "file": "Hexworks__zircon",
      "archetype": "library/sdk",
      "skeleton": "Table of Contents, What's new in 2.0, Getting Started, Features at a Glance, Modules and targets, Building and running the examples, Road Map, License, Credits, Thanks",
      "strengths": [
        "Breaking-change-first framing on a major release: '2.0 is a clean break from the 2021 line' as the second section, before Getting Started",
        "'What to expect' bullet list for the terminal renderer enumerates degraded behavior precisely (legacy keys, tmux truecolor overrides, 'Colors are downsampled') — platform-limitation truthfulness",
        "Module × target support matrix as a table ('zircon.compose | jvm, wasmJs | The Compose Multiplatform renderer...') — the multiplatform answer is a grid, not prose",
        "Getting Started gives three runnable paths (desktop window, embed in Compose, terminal) with a full compilable snippet each, plus the second 'same code, terser DSL' variant"
      ],
      "weaknesses": [
        "Zero screenshots/GIFs for a visual tile engine — first screen has no proof of what you get",
        "Nested two-level TOC adds length without much navigation gain"
      ],
      "reusable": [
        "Capability × platform matrix table for multiplatform/multi-backend libs",
        "Explicit 'What to expect' degraded-mode list per platform",
        "Golden-test disclosure ('verified by golden-image tests... run with UPDATE_GOLDENS=1') as maintainer-trust signal"
      ]
    },
    {
      "file": "Martinsos__edlib",
      "archetype": "library/sdk",
      "skeleton": "Features, Contents, Using Edlib in your project, Building, Usage and examples, API documentation, Alignment methods, Aligner, Running tests, Time and space complexity, Test data, Development and contributing",
      "strengths": [
        "'Calculating edit distance of two strings is as simple as:' followed by a one-line API call in the first screen — minimal-API proof before any install talk",
        "Four numbered integration approaches (copy sources / static lib / make install / CMake+vcpkg) each with exact compile command — vendor-first C/C++ reality handled head-on",
        "Worked numeric examples for abstract modes: 'if we had AACT and AACTGGC, edit distance would be 0, because removing GGC... is \"free\"' plus italic when-to-use guidance per mode",
        "Complexity stated plainly: 'Time complexity: O(T * Q). Space complexity: O(T + Q).' with the honest caveat 'works best for large, similar sequences'"
      ],
      "weaknesses": [
        "'Super fast' claim with no benchmark number or link in the README itself (paper exists, but README doesn't quantify)",
        "FAQ orphaned at the very bottom after Acknowledgements; 'Using' before 'Building' forces a forward-reference dance"
      ],
      "reusable": [
        "One-line invocation snippet directly under the pitch for API libraries",
        "Worked example with concrete strings/numbers for any abstract concept",
        "Explicit complexity + suitability-window section for algorithmic libs"
      ]
    },
    {
      "file": "Redocly__redoc",
      "archetype": "web-app-service",
      "skeleton": "About Redoc, Live demo, Redoc features, Usage, Redoc vs. hosted Redoc, Showcase, Configuration, Examples, Releases, Telemetry, Development",
      "strengths": [
        "Live demo that ingests the visitor's own artifact: 'enter the URL for your definition and select TRY IT' — try-with-your-data beats screenshots",
        "GIF of the rendered three-panel layout immediately after the layout's bullet description",
        "Open-core honesty: 'Redoc vs. hosted Redoc' section lists exactly what the paid product adds",
        "Version README pointers: 'The README for the 1.x version is on the v1.x branch' — no stale-main confusion",
        "Telemetry disclosure with opt-out in the README: 'It never sends your API definition content... Opt out with disable-telemetry=\"true\"'"
      ],
      "weaknesses": [
        "14-item x-* spec-extension bullet dump belongs in docs; the Configuration section says 'see docs' yet still ships the whole list",
        "'## Development' = one lowercase 'see CONTRIBUTING.md' line — uneven effort"
      ],
      "reusable": [
        "Interactive try-with-your-input demo near top when the tool renders something",
        "Free-vs-paid comparison list inside the OSS README",
        "Per-major-version README branch pointers on long-lived projects"
      ]
    },
    {
      "file": "alichtman__stronghold",
      "archetype": "cli-tool",
      "skeleton": "Usage, Installation Options, Configuration Options, How to Contribute, Acknowledgements, Donations",
      "strengths": [
        "GIF demo within the first three lines under a plain superlative pitch: 'the easiest way to securely configure your Mac'",
        "Every feature toggle carries its security rationale as a sub-bullet — README doubles as mini security guide ('Captive Portal Assistant could be triggered and direct you to a malicious site WITHOUT any user interaction')",
        "Staleness disclosed in prose, not hidden: '*Not yet tested on macOS Mojave, but I'm working on updating it!*'"
      ],
      "weaknesses": [
        "Broken contribution command: '$ git checkout https://github.com/... -b name_for_new_branch' is not a valid git invocation",
        "40+ configuration sub-bullets inlined with no <details> collapse — wall of text mid-page"
      ],
      "reusable": [
        "One-line rationale under each option/toggle so the README teaches the domain",
        "Explicit 'not yet tested on X' freshness note instead of silent drift"
      ]
    },
    {
      "file": "brenocq__implot3d",
      "archetype": "library/sdk",
      "skeleton": "Features, Feature Roadmap, Usage, Demos, Integration, Extremely Important Note, FAQ, Contributing, License",
      "strengths": [
        "First screen is a 2×3 gallery of rendered 3D plots — visual proof of a rendering lib before a word is read",
        "Genuinely novel: 'Feature Roadmap' cards auto-generated from labeled GitHub issues on a generated-svgs branch, each card links to the issue; 'Your reactions guide development! Add a ❤️ to your favorite features'",
        "Browser-runnable demo (WASM port) so users evaluate with zero install",
        "FAQ answers scope with plain 'no': export 'Not currently'; 'ImPlot is far better suited' for 2D — anti-overclaim as positioning",
        "Footgun elevated to its own ⚠️ section with two numbered fixes (16-bit indices)"
      ],
      "weaknesses": [
        "Roadmap block is ~30 near-identical <div><a><img></div> lines — noisy source, high maintenance surface",
        "Feature list is plot-type enumeration (implementation) rather than outcome phrasing"
      ],
      "reusable": [
        "Auto-generated issue-label roadmap badges as living roadmap in README",
        "Online/WASM demo link for instant evaluation of compiled tools",
        "FAQ answers that name what the project is NOT good for"
      ]
    },
    {
      "file": "dmunish__reach",
      "archetype": "web-app-service",
      "skeleton": "The Problem, The Solution, Tech Stack, Visuals, Roadmap, Acknowledgements",
      "strengths": [
        "Problem-first narrative structure: three-column table of pain points (Fragmentation / Latency & Jargon / Zero Targeting) before any solution claim",
        "Pipeline steps carry concrete operating numbers: 'Scrapers check bulletins... every 10 minutes', 'AI processes fetched documents in under 30 seconds'",
        "Honest maturity badge: 'Status-In Development' rather than implying a shipped product; roadmap checkboxes distinguish done vs pending"
      ],
      "weaknesses": [
        "No live URL, no install, no run instructions — README pitches the app but gives no way to use it",
        "Windows backslash asset paths (Assets\\telescope-green.svg) and inline HTML style attributes — fragile, non-portable markup",
        "Tech-stack table is icon-decoration; a hackathon-README trope rather than reader-serving info"
      ],
      "reusable": [
        "Problem→solution framing with quantified pipeline steps for mission/portfolio projects",
        "Checkbox roadmap as an auditable progress ledger"
      ]
    },
    {
      "file": "emalderson__ThePhish",
      "archetype": "web-app-service",
      "skeleton": "Table of contents, Overview, ThePhish example usage, Implementation, Installation, Configure the analyzers, Enable the Mailer responder, Use the whitelist, Contribution to TheHive4py, Contribution to Cortex-Analyzers, License, Academic publications",
      "strengths": [
        "Screenshot walkthrough of one complete real workflow — 20+ numbered captures follow a single phishing email from forward to verdict, doubling as tutorial and demo",
        "Overview is diagram + 7 numbered steps before any install content — mental model first",
        "Upstream-PR disclosure sections ('Contribution to TheHive4py', fix PRs to Cortex-Analyzers) as earned-credibility engineering",
        "Tested-support list with a formatting legend: italic = level-remapped, bold = special-cased in code — coverage stated with semantics"
      ],
      "weaknesses": [
        "Self-asserted badges 'Maintained-yes' and 'Documentation-complete' — claims badges should never make about yourself",
        "README carries the full ops manual (config JSONs, whitelist schema, Firefox workaround) — 500 lines that want a docs tree",
        "Install step 4 monkey-patches site-packages via heredoc, python3.8-hardcoded — documented fragility",
        "First paragraph is one ~150-word sentence-chain; the pitch should be two sentences plus links"
      ],
      "reusable": [
        "One-workflow numbered screenshot narrative for GUI/web tools",
        "Legend-keyed tested-support list instead of an unqualified 'works with X'",
        "'Upstream contributions' section listing fixes sent to dependencies"
      ]
    },
    {
      "file": "gowebly__gowebly",
      "archetype": "cli-tool",
      "skeleton": "Features, Quick start, Complete user guide, Motivation to create, A win-win cooperation, License",
      "strengths": [
        "Zero-install quickstart as the hero command: 'go run github.com/gowebly/gowebly/v3@latest create' — run before you own",
        "Three install paths at equal depth (go run / Homebrew / release packages per distro), each copy-pasteable in seconds",
        "Multilingual docs links on the first screen (English · Русский · 简体中文 · Español) — audience handling before content",
        "Numbered learning path (install → create → run) as explicit progression instead of an undifferentiated doc link"
      ],
      "weaknesses": [
        "Hyperbole saturation: 'amazing', 'wonderful web application has been created. 🔥', 'I am here to save you from this routine pain! ✨' — enthusiasm substituting for evidence",
        "Engagement-bait scaffolding: share-button row, star/watch GIF explainer, Boosty donate block, stargazers chart, per-section right-aligned 'Back to top' repeated 8 times",
        "Odd bolding ('allows **successful running** on') signals non-native copy left unedited"
      ],
      "reusable": [
        "run-without-install command as the quickstart for package-ecosystem CLIs",
        "Language-switcher link row when translated docs actually exist"
      ]
    },
    {
      "file": "hywax__mafl",
      "archetype": "web-app-service",
      "skeleton": "Features, Getting started, Services, Themes, Icons, Multi-language, Credits, License",
      "strengths": [
        "Collapsible <details> TOC under the hero — navigation without vertical cost",
        "Install split by deploy persona: Docker (compose YAML), Node (build-from-source), Proxmox (one-line LXC script) — self-host audience mapped, not guessed",
        "Feature bullets as emoji + bold keyword + one benefit sentence: '🔐 **Privacy**. All requests to third-party services occur in backend.' — implementation phrased as user outcome",
        "Hero nav includes a user-showcase page — social proof plus inspiration as a first-screen link"
      ],
      "weaknesses": [
        "Vacuous bullets smuggled in: '🚀 **Fast**. Everything is fast and free of hang-ups.'",
        "Locale sloppiness: Hindi flagged 🇨🇮 (Côte d'Ivoire), Chinese flagged 🇨🇳 for 'Chinese', 'France' as the label for French — details that undercut polish"
      ],
      "reusable": [
        "Persona-keyed install sub-headings for self-hosted apps (Docker / bare Node / hypervisor script)",
        "Collapse TOC and auxiliary blocks with <details> when hero is image-heavy"
      ]
    },
    {
      "file": "lobehub__sd-webui-lobe-theme",
      "archetype": "plugin-extension",
      "skeleton": "Getting Started & Join Our Community, Extension Installation, Feature Overview, Environment Support, Ecosystem, Local Development, Contributing, Sponsor, Links",
      "strengths": [
        "Compatibility wall handled before anything else: '> [!WARNING] Lobe Theme v3 is compatible with SD WebUI v1.6 and is not backwards compatible. Versions below < 1.6 should be moved to the branch legacy-sd-webui-1.5'",
        "One annotated screenshot per numbered feature, each with a [!TIP] callout carrying the exact toggle path — feature tour as visual list",
        "Environment-support table ('last 2 versions' per browser) plus '[!CAUTION] known compatibility issue with styles on Firefox' — support matrix with named gaps",
        "Dark/light theme-aware images via <picture><source media=\"(prefers-color-scheme: dark)\">"
      ],
      "weaknesses": [
        "First content section is 'Star Us' engagement bait with star-history chart",
        "Feature prose is filler-heavy ('A brand-new image sharing feature has been launched.') and the project is called both LobeTheme and LobeChat",
        "Sponsor section's purple prose ('You're a shooting star...') adds zero information"
      ],
      "reusable": [
        "Above-the-fold [!WARNING] version-compatibility callout with the migration branch named",
        "Browser/env support table with explicit known-issue caution",
        "<picture> dark-mode-aware screenshots"
      ]
    },
    {
      "file": "owloops__updo",
      "archetype": "cli-tool",
      "skeleton": "Features, Table of Contents, Installation, Usage, Configuration File, Multi-Region Monitoring, Webhook Notifications, Prometheus & Grafana Integration, Structured Logging, Keyboard Shortcuts, Exit Codes, Community",
      "strengths": [
        "Multi-platform install as one commented block — every command carries a comment naming its context: '# macOS and Linux, Homebrew', '# Nix, run without installing', '# Docker, build the image and run it in one line', then a platform→package-file table with the install command inline",
        "Exit-codes section with rationale: 'Runs stopped with Ctrl+C or q exit with 0, since the run did not finish on its own.' — scripting contract most CLIs never document",
        "Secrets redacted in examples: '«redacted-secret»', 'Authorization: Bearer ***' — models hygiene in copy-pasteable config",
        "<kbd> keyboard-shortcut table for the TUI; jq one-liner for the JSON log stream; [!IMPORTANT] callout on the body_size_limit assertion pitfall"
      ],
      "weaknesses": [
        "Decorative SVG section dividers after every H2 — noise and maintenance cost",
        "Feature cards as HTML <table> with iconify hotlinked SVGs — degrades outside GitHub rendering"
      ],
      "reusable": [
        "Comment-labeled multi-platform install block + platform/package table as the CLI install pattern",
        "Exit-codes-as-contract section for scriptable CLIs",
        "Redaction glyphs in every example that would otherwise show a token"
      ]
    },
    {
      "file": "ryanoasis__nerd-fonts",
      "archetype": "other",
      "skeleton": "Important Notices, Table of Contents, TL;DR, Features, Glyph Sets, Patched Fonts, Font Installation, font-patcher, Gotta Patch 'em All Font Patcher!, Contributing, Common Problems, Unstable File Paths",
      "strengths": [
        "Nine install options routed by reader goal: 'If you... want to **automate** installing or use in **scripts** see the Install Script', and each option section opens with a blockquote 'Best option if you want an **archive** or complete **font family**'",
        "Anti-pattern taught with rendered evidence: 'Unstable File Paths' shows ✅ release-tagged and ❌ ~~master~~ URLs side by side",
        "Sankey diagram of glyph-set provenance as the concept visual — shows what the project IS in one image",
        "Early 'Important Notices' block warns of the two biggest user mistakes (master paths unstable, don't clone) before the TOC even"
      ],
      "weaknesses": [
        "875 lines: 70-row font table and the full ~85-line --help dump belong on the wiki; the README is a maintenance monster",
        "TOC anchors broken — three entries all point to #font-patcher; stray malformed code fence in the install-script examples",
        "Wiki is load-bearing (Project Purpose, FAQ, options all 'see wiki') — README not self-contained where it counts"
      ],
      "reusable": [
        "'If you want X, see option N' decision menu when many install paths exist",
        "✅/❌ paired examples for fragile-reference rules",
        "Up-front 'Important Notices' block for the two ways users most often misuse the project"
      ]
    },
    {
      "file": "sidneycadot__oeis",
      "archetype": "data-science-ml",
      "skeleton": "Overview, Dependencies, Description of files, How it all fits together",
      "strengths": [
        "File inventory pattern: filename|description tables split by kind (non-Python / scripts / modules) — the right README shape for a scripts repo",
        "Dependency precision: numpy and matplotlib deps mapped to the specific scripts that need them, not a blanket requirements list",
        "Closes with a data-flow diagram ('How it all fits together') explaining remote→sqlite→pickle pipeline"
      ],
      "weaknesses": [
        "Zero usage/run instructions — after reading all 74 lines you cannot do anything; no license, no contact",
        "Tables written as bare ASCII columns without pipe syntax — collapse into paragraph mush when rendered; typo 'the OEIS database a a local pickle'"
      ],
      "reusable": [
        "File-by-file inventory table for script collections",
        "Per-script dependency mapping instead of global requirements"
      ]
    },
    {
      "file": "sulu__sulu",
      "archetype": "framework",
      "skeleton": "Installation and Documentation, Community and Contributions, Have a question? Want to chat? Ran into a problem?, Found a bug? Missing a specific feature?, Requirements, License",
      "strengths": [
        "Repo-boundary paragraph routes the wrong visitor immediately: 'This repository contains the core framework... If you want to start a new Sulu project, you might be interested in the sulu/skeleton template repository'",
        "Section headers written as the user's own questions ('Have a question? Want to chat? Ran into a problem?') — intent-matched navigation",
        "Requirements defers to the manifest as canonical: 'Have a look at the require section in composer.json to find an up-to-date list' instead of a stale duplicate",
        "Six trust badges that all measure externally-verified things (CI status, commit activity, contributors, downloads)"
      ],
      "weaknesses": [
        "Zero code anywhere; pitch adjectives ('highly extensible', 'intuitive') are the CMS cliché set — differentiation only survives via bolded capability nouns",
        "Everything operational is one link deep; nothing here helps a developer evaluate the code"
      ],
      "reusable": [
        "'This repo is X; to start, use Y' routing paragraph for core/split repos",
        "Requirements pointer to the lockfile/manifest instead of duplicated version lists",
        "Question-phrased community section headers"
      ]
    },
    {
      "file": "vhesener__Closures",
      "archetype": "library/sdk",
      "skeleton": "Usage Overview, Dive Deeper, Installation, Background, Want more?, License",
      "strengths": [
        "Every snippet preceded by a one-sentence scenario: 'Some days, you just feel like dealing with UIControl's target-action using a closure instead.' — motivation before code, repeatedly",
        "Before/after equivalence pair: two UIImagePickerController snippets declared 'equivalent' — one comparison proves the whole value proposition",
        "Non-prescriptive positioning builds trust: 'the authors make no claim regarding which is a *better* way'",
        "Background section states design constraints as bullets and the project's own death wish: 'goal to become irrelevant via sherlocked'"
      ],
      "weaknesses": [
        "All three badges have empty hrefs () — dead links",
        "Full MIT license text inlined (~20 lines) where a link suffices; typo 'UIPanGesutreRecognizer' survives in a code comment",
        "No TL;DR install line above the usage tour — installers must scroll to section 3"
      ],
      "reusable": [
        "One-sentence relatable scenario above each example",
        "Equivalent-old-vs-new code pair to prove API value",
        "'Sherlocked' motivation framing for platform-piggyback libs"
      ]
    }
  ],
  "cluster_patterns": [
    "First screen formula (13/17): identity + one-sentence pitch naming differentiation, then a primary motion visual (GIF of the core loop: updo, gowebly, sulu, stronghold, redoc; result gallery: implot3d, mafl, lobe; diagram: ThePhish, nerd-fonts), small externally-verified badge set",
    "Runnable minimal example in the first screen for API/CLI projects: edlib's one-line call, zircon's first window, gowebly's zero-install 'go run ...@latest create', Closures' button.onTap, Abblix's annotated Program.cs — 'as simple as:' framing",
    "Multi-platform install, three convergent styles: (a) one commented code block, each line labeled by platform (updo), (b) goal-routed option menu with 'Best option if...' headers (nerd-fonts), (c) deploy-persona sub-heads Docker/Node/Proxmox (mafl); package-manager-per-manager H3s for SDKs (Closures)",
    "Depth linked out, not inlined: best exemplars keep README ≤200 lines and route docs/FAQ/help to a site or wiki (re-frame, sulu, gowebly, mafl, redoc); the two 450-500 line READMEs that inlined manuals (ThePhish, nerd-fonts) are the corpus's maintenance cautionary tales",
    "GitHub callout blocks (> [!WARNING]/[!NOTE]/[!TIP]/[!IMPORTANT]) as the standard pitfall device: version walls (lobe), assertion-truncation pitfalls (updo), version-branch notes (gowebly) — 5+ files",
    "Truthfulness devices recur and correlate with quality: honest status/limitation disclosure (reach 'In Development', stronghold 'Not yet tested on Mojave', zircon's degraded-terminal list, implot3d 'Not currently', Abblix 'not certified' precision, lobe's Firefox caution, redoc telemetry opt-out)",
    "Version/compatibility routing: old-major README branch pointers (redoc, gowebly), compatibility WARNING + legacy branch (lobe), 'use 2.x on older hosts' (Abblix), stable-tag path warning (nerd-fonts)",
    "Feature bullets standardized to emoji + bold keyword + one benefit sentence (mafl, gowebly, implot3d, sulu, reach); benefit phrasing beats implementation phrasing when the reader isn't the platform author",
    "Tables where cells are enumerable matrices (module×target zircon, platform×package updo, env-support lobe, shortcuts updo, file inventory oeis); bullets for qualitative claims; HTML tables used for visual layouts (reach, updo) at portability cost",
    "Demos deployed per archetype: workflow walkthrough screenshots for multi-step apps (ThePhish), one-GIF-of-core-loop for CLIs (updo, gowebly), per-feature screenshot for GUI/themes (lobe), live playground for generators (redoc), WASM/browser demo for compiled libs (implot3d)",
    "Social proof as concrete nouns not adjectives: named orgs (redoc showcase), scale numbers (re-frame '500 developers, 40K LOC'), press/feature lists (ThePhish, updo, reach), user-showcase link (mafl)",
    "Novel mechanics worth stealing: issue-label-generated roadmap cards (implot3d), exit-codes contract + secret-redaction glyphs (updo), ✅/❌ reference-fragility examples (nerd-fonts), Sankey provenance diagram (nerd-fonts), before/after equivalence pairs (Closures), upstream-PR credibility sections (ThePhish)"
  ],
  "anti_patterns": [
    "Self-asserted badges: 'Documentation-complete', 'Maintained-yes' (ThePhish) — badges should link to external measurement, not repeat marketing claims",
    "Badge/social wall before content: 20+ shields incl. share buttons and star-beg (Abblix); share row + donate + starchart + 8 repeated Back-to-top blocks (gowebly); 'Star Us' as first section (lobe)",
    "Engagement-bait and purple prose displacing information: 'I am here to save you from this routine pain! ✨' (gowebly), sponsor 'shooting star' poem (lobe)",
    "Full manual inlined in README: config JSON dumps, whitelist schemas, complete --help, 70-row product table (ThePhish, nerd-fonts) — robs the overview of navigability and goes stale",
    "Missing operational contract: no runnable install for a usable app (reach — no live URL either; oeis — no run instructions at all), broken git command in Contributing (stronghold), empty badge hrefs (Closures)",
    "Documented fragility shipped as instruction: heredoc patch into site-packages with hardcoded python3.8 (ThePhish)",
    "First screen consumed by epigraphy or chrome: 12-line Pratchett quote before the pitch (re-frame), decorative SVG dividers and hotlinked iconify SVGs (updo, reach)",
    "Locale/typo sloppiness in trust-critical spots: wrong country flags for languages (mafl), 'UIPanGesutreRecognizer' in example code (Closures), 'a a local' in overview (oeis)",
    "Broken intra-doc navigation: three TOC entries pointing to the same anchor (nerd-fonts); FAQ orphaned after Acknowledgements (edlib)",
    "Superlatives without numbers: 'super fast' unquantified (edlib), 'amazing/wonderful' saturation (gowebly), 'Everything is fast and free of hang-ups' (mafl) — every such claim has a cheap numeric substitute"
  ]
}
```

Summary: 17/17 READMEs fully read; per-readme skeletons, strengths, weaknesses, reusable techniques extracted; 12 cluster patterns (all grounded in 3+ files), 10 anti-patterns. Not covered: rendered appearance of images/GIFs (structure judged from source only); nerd-fonts/ThePhish linked-out wikis unverified.