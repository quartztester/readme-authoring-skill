All 17 read fully. Findings as schema:

```json
{
  "per_readme": [
    {
      "file": "Bonevane__Bridge",
      "archetype": "desktop-app",
      "skeleton": "The Problem, The Solution, Security Model, Tech Stack, Visuals, Getting Started, Roadmap, Acknowledgements",
      "strengths": [
        "Honest maturity badge as first signal: shields.io 'Status-Working Prototype' — states state, not hype",
        "3-column HTML table names each competitor's exact blocker: 'scrcpy is excellent, but it needs a cable or the same Wi-Fi, and a port that changes on every reboot'",
        "Security Model as state table keyed 'When | What's reachable' (Idle / Bootstrap ~1s / During a session) instead of vague 'secure' claim",
        "Roadmap as checkbox list with 20+ done and unchecked open items — shipped-proof plus honest backlog"
      ],
      "weaknesses": [
        "Getting Started bloats into feature docs: keyboard shortcuts, codes feature buried after build-from-source; no TOC for a 215-line README",
        "Heavy HTML/iconify/skillicons CDN dependency — rendering fragile offline or on non-GitHub markdown"
      ],
      "reusable": [
        "Threat/security model as 'state | what is reachable' table, not prose",
        "Problem section as columns each naming an existing tool's precise limitation",
        "Status badge declaring project maturity ('Working Prototype') alongside stack/platform badges"
      ]
    },
    {
      "file": "GTruf__Driver-Drowsiness-Detector",
      "archetype": "data-science-ml",
      "skeleton": "Table of contents, Overview, Features, Dependencies, Try it out, Build, Limitations, Project screenshots and video snippets",
      "strengths": [
        "'Try it out' (prebuilt releases) ordered before 'Build' (source) — run-before-you-compile path",
        "Single shell block with '# On Windows' / '# On Linux' annotated command variants instead of duplicated sections",
        "Demo gallery: one H3 + one hosted video per feature (fist gesture, multi-camera), each with one-line what-to-watch caption",
        "Explicit Limitations section (camera API/MJPEG combos, Git LFS gotcha) with fallback route"
      ],
      "weaknesses": [
        "Personal Telegram/Instagram badges in header of a thesis project — audience mismatch",
        "Cross-platform 'demo' is one static screenshot; 'you can personally launch the app' filler line between sections"
      ],
      "reusable": [
        "Release-download section placed before build-from-source section",
        "Per-OS command variants as comments inside one fenced block",
        "Collapsible <details open> TOC for READMEs over ~150 lines"
      ]
    },
    {
      "file": "JoyHak__QuickSwitch",
      "archetype": "desktop-app",
      "skeleton": "Installation, Appearance, Settings, Limitations, Compiling, Credits",
      "strengths": [
        "Trigger-moment opener + instant GIF: 'Imagine you want to open/save a file. A dialog box will appear... QuickSwitch can open it instantly:' — no heading before demo",
        "<details><summary> where summary states behavior, not topic: '<summary>Pinned paths (that are always visible)</summary>'",
        "ASCII box diagrams for abstract concepts (Z-order stack, menu stack) that screenshots cannot show",
        "Install steps end with immediate verification: '6. Press Ctrl+Q and look at the paths in the Menu'"
      ],
      "weaknesses": [
        "562-line full feature manual inlined in README instead of linked docs — README is the whole help system",
        "Large commented-out HTML blocks (winget/choco/scoop install) shipped in source, plus 'UNDER VERIFICATION' placeholder",
        "Credits section is a 15-line multi-person version-history narrative better suited to CONTRIBUTING/releases"
      ],
      "reusable": [
        "<details> summary line embeds the one-sentence answer, so collapsed state is still informative",
        "ASCII diagrams reserved for ordering/stacking semantics screenshots can't convey",
        "Last install step = a command whose visible output proves the install worked"
      ]
    },
    {
      "file": "PlexRipper__PlexRipper",
      "archetype": "web-app-service",
      "skeleton": "",
      "strengths": [
        "Single-source-of-truth discipline: all substance lives on dedicated docs site; README is a signpost with screenshot link",
        "Docker pull-count/stars badges as adoption proof with working links"
      ],
      "weaknesses": [
        "Zero description of what the project does — first screen is logo + 'Visit www.reaparr.rocks' + star-plea 'it motivates us a lot and helps to pay the rent!'; fails the one-line-pitch gate entirely",
        "Entire README is marketing CTAs (star, DockerHub star, Discord) with no install, no overview, no license line"
      ],
      "reusable": [
        "Redirect-stub only defensible when a full docs site exists — and even then keep a one-line pitch + install command"
      ]
    },
    {
      "file": "ai__size-limit",
      "archetype": "cli-tool",
      "skeleton": "Who Uses Size Limit, How It Works, Usage, Reports, Config, Analyze with --why, JS API",
      "strengths": [
        "Usage branches by audience with a numeric decision rule as heading: 'Big Libraries — JS libraries > 10 kB in size' / 'Small Libraries — JS libraries < 10 kB', each whole walkthrough in <details>",
        "Config edits shown as ```diff fences with +/- markers — reader sees exactly what changes in their package.json",
        "Adoption proof cites measurable outcomes with links to the actual commits: 'PostCSS reduced [25% of the size]', 'Logux reduced [90% of the size]'",
        "Concrete heuristic in steps: 'Add 25% to the current total size and use that as the limit'"
      ],
      "weaknesses": [
        "Full plugin/preset enumeration inlined in Config — reference material that could link out",
        "CI example pins 'actions/checkout@v1' — stale snippet in otherwise current README"
      ],
      "reusable": [
        "Audience-split setup sections gated by a stated threshold, each collapsed",
        "diff-fence blocks for 'what to add to your config' steps",
        "Social-proof list where each entry names a verified outcome + link to the diff/PR"
      ]
    },
    {
      "file": "aregtech__areg-sdk",
      "archetype": "framework",
      "skeleton": "Quick start, Table of Contents, Use cases, Why Areg, How it works, Performance, Agentic coding, Embedded ready, Areg vs. alternatives, Getting started, Tools, Project status and roadmap",
      "strengths": [
        "Metrics strip with conditions footnoted inline: '~9.9 µs one-way latency, P50' + '<sub>...laptop Core i7, Linux; 204-byte messages...</sub>' and published raw CSV",
        "Anti-marketing scope lines: 'For C++ on devices... Not for web services or public internet endpoints' and a 'Choose something else when' paragraph in the comparison table",
        "Security honesty in status table: 'mtrouter connections are plain TCP, with no encryption or authentication today: run Areg in trusted networks'",
        "'Measure your machine' section gives exact benchmark commands so reader reproduces claims locally, and solicits their numbers"
      ],
      "weaknesses": [
        "First screen over-stuffed: metrics strip + diagram + 3-card 'three things to try' table + prose pitch compete before Quick start",
        "gRPC comparison mixes own fresh measurements with third-party 2021 numbers on different hardware (caveated, still apples-to-oranges)"
      ],
      "reusable": [
        "Comparison table that ends with explicit 'choose something else when' guidance",
        "Every benchmark number carries hardware/OS/message-size footnote plus raw-data link",
        "Reader-runnable benchmark recipe ('measure your machine') turning claims into verifiable demos"
      ]
    },
    {
      "file": "create-go-app__cli",
      "archetype": "cli-tool",
      "skeleton": "⚡️ Quick start, 📖 Project Wiki, ⚙️ Commands & Options, 📝 Production-ready project templates, 🚚 Pre-configured Ansible roles, ⭐️ Project assistance, ❗️ Support the author, 🏆 A win-win cooperation, 🔥 Other projects from the author, ⚠️ License",
      "strengths": [
        "Quick start is a 3-command create→configure→deploy arc closed by 'That's all you need to know to start! 🎉'",
        "Per-command option tables with Option/Description/Type/Default/Required? columns",
        "Deep docs, FAQ, demo videos all linked out to wiki — README stays command-surface only; reference-style links keep body clean"
      ],
      "weaknesses": [
        "Badged truthfulness failure: 'code_coverage-88%' badge links to repo URL, not a coverage report",
        "Two author-monetization sections ('Support the author' Boosty, 'Other projects' banner) plus star-begging pad the tail",
        "Template catalog (9-row frontend table + Ansible roles list) is website material inlined"
      ],
      "reusable": [
        "Close quick start with an explicit 'that's all you need to know' boundary line",
        "Option tables always include Default and Required columns"
      ]
    },
    {
      "file": "dsplce-co__supabase-plus",
      "archetype": "cli-tool",
      "skeleton": "🖤 Features, Table of Contents, 📦 Installation, 🧪 Usage, 🛠️ Requirements, 📁 Repo & Contributions, 📄 License",
      "strengths": [
        "Features phrased as second-person pain moments, not verbs: 'sbp create bucket — Had buckets locally once, never found them in prod at the end? Here's the command you \"forgot\" to run'",
        "In-section objection handling: '\"But doesn't supabase status already do this?\" — sort of, as long as you're standing in exactly the right folder' then explains the gap",
        "Every usage subsection: trigger story → command → bullet list of what the command does → GIF",
        "Trademark disclaimer line '_this project has no affiliation with the official Supabase project_' for a companion tool"
      ],
      "weaknesses": [
        "'apt / Coming soon' and 'AUR / Coming soon' install stubs advertise nonexistent paths",
        "Rambling joke-voice ('Change my mind...', 'C'mon, I'm lazy') dilutes scanability; example SQL function body is empty — pasted broken snippet"
      ],
      "reusable": [
        "Feature bullets written as the user's bad day + the command that fixes it",
        "Anticipate the 'doesn't X already do this?' objection and answer it where the feature is introduced",
        "Never list install methods as 'Coming soon' — omit until shipping"
      ]
    },
    {
      "file": "github-changelog-generator__github-changelog-generator",
      "archetype": "cli-tool",
      "skeleton": "Installation, Usage, Output example, Migrating from a manual changelog, Features and advantages of this project, Practical Use Cases, Am I missing some essential feature?, FAQ, Contributing, Contact us, License",
      "strengths": [
        "Output-example section shows real generated changelog verbatim in blockquote — reader sees artifact before running anything",
        "Explains constraint with the exact number: 'GitHub only allows 50 unauthenticated requests per hour' then token remedy, plus how to recognize the failure message",
        "FAQ carries real ugly workarounds: Windows /tmp bug → 'Workaround: Create a C:\\tmp'",
        "Migration section addresses incumbents ('--base <your-manual-changelog.md>') instead of pretending greenfield"
      ],
      "weaknesses": [
        "Heading hierarchy broken: pitch sits in H3s above Installation; doctoc TOC advertises structure README doesn't match",
        "Emoji-studded feature bullets (~20 lines) restate what Usage already showed; gitter badge/link points to a dead service",
        "Indented-code-block install lines instead of fenced blocks — no syntax context"
      ],
      "reusable": [
        "Show real tool output verbatim as its own section",
        "Quota/rate constraints stated as exact numbers with recognition cue for the error message",
        "Dedicated 'migrating from the manual way' section for tools replacing existing practice"
      ]
    },
    {
      "file": "hmpl-language__hmpl",
      "archetype": "framework",
      "skeleton": "Introduction, Example, Basic usage, Usage with DOM, Why HMPL?, Features, Installation, Official Tools, Community support, Contribution, Star History, Roadmap",
      "strengths": [
        "Collapsible annotated walkthrough of the first snippet: <summary>Explain this!</summary> repeats the code line-by-line commented — quickstart stays 5 lines, depth one click away",
        "Example-before-install order: template snippet, then basic usage, then installation",
        "Evidence image instead of adjective claim for 'small': links out to a byte-level app-size comparison repo behind the chart",
        "Pill link row under badges: '🌐 Website • 📄 Docs • 🖥️ Demo Sandbox • ⚙️ Examples'"
      ],
      "weaknesses": [
        "Features section restates Why HMPL? almost verbatim — two redundant sell blocks",
        "Six badges incl. stars/downloads vanity + ProductHunt badge + Star History chart: self-congratulation stack"
      ],
      "reusable": [
        "'Explain this!' <details> with the quickstart code re-printed with per-line comments",
        "Quantitative claim links to the reproducible comparison, chart is summary only"
      ]
    },
    {
      "file": "karan__joe",
      "archetype": "cli-tool",
      "skeleton": "Features, Installation, Usage, Contributing",
      "strengths": [
        "One-line pitch with metaphor + GIF demo above fold: 'A .gitignore magician in your command line.'",
        "Usage cookbook: heading = scenario ('Append to existing .gitignore file'), body = one copy-paste command with trailing comment",
        "Post-install action stated before options: 'After install, make sure to run `joe u`'",
        "Bonus section widens the tool without bloat: ' joe g java > .hgignore' for other SCMs"
      ],
      "weaknesses": [
        "Self-rated feature bullets ('Stupidly easy to use') and unresolved platform claim 'Works on Mac, Linux and (maybe) Windows'",
        "Full supported-names list dumped as one giant comma paragraph — should be collapsible or generated",
        "Assets on i.imgur.com hotlinks — rot-prone image hosting"
      ],
      "reusable": [
        "Scenario-per-heading command cookbook for CLI usage sections",
        "Explicit first-run/post-install command right under install"
      ]
    },
    {
      "file": "ma-shamshiri__Spam-Detector",
      "archetype": "data-science-ml",
      "skeleton": "Project Files Description, Naive Bayes, Execution Instruction, References, Credits",
      "strengths": [
        "File manifest grouping every artifact by role (Executable / Output / Source directories) — right IA for a coursework/demo repo where files are the interface",
        "Explicit execution order with what each run produces: train.py 'leads to the production of the model.txt file'",
        "Academic-style References list with URLs — assignment norms respected"
      ],
      "weaknesses": [
        "Ground-truth error: Execution Instruction says run spam_detector.py first, but it is the imported module, not an entrypoint",
        "Alt-text mismatch: spam detector GIF labeled 'Animated gif pacman game'; formulas are PNG images not math markup",
        "Whole README in raw HTML tags with decorative rainbow-separator images instead of markdown"
      ],
      "reusable": [
        "For demo/coursework repos: manifest table of every file labeled code/input/output/entrypoint"
      ]
    },
    {
      "file": "refinedev__refine",
      "archetype": "framework",
      "skeleton": "What is Refine CORE?, ⚡ Try Refine CORE, Quick Start, Use cases, Key Features, Learning Refine CORE, Contribution, Contributors ♥️ Thanks, License",
      "strengths": [
        "Triple zero-friction path side by side: one npm create command, 'try it in your browser' button, AI-agent button — no-install options at first CTA",
        "Code→result→live-preview chain: quickstart TSX, then screenshot of the rendered app, then clickable preview link on the image",
        "Use cases as concrete shippable artifacts list ('Win95 Style Admin panel', 'PDF Invoice Generator') each linking a working template",
        "Positioning one-liner states the gap it fills: 'The sweet spot between the low/no code and \"starting from scratch\" for CRUD-heavy applications'"
      ],
      "weaknesses": [
        "Quickstart snippet is ~90 lines of full MUI data-grid app — too heavy to read as a first touch",
        "Commercial funnel density: Home Page/Discord/Blog/AI-agent/ProductHunt/awesome badge compete for the header"
      ],
      "reusable": [
        "Every quickstart code block paired with a screenshot of its output and a live-preview link",
        "Positioning sentence framed as the gap between two existing options, not superlatives"
      ]
    },
    {
      "file": "shama__gaze",
      "archetype": "library/sdk",
      "skeleton": "Usage, Documentation, Similar Projects, Contributing, Release History, License",
      "strengths": [
        "README as complete API reference: options, events, methods documented inline with types — no docs-site hop for a small lib",
        "'Similar Projects' lists five better-known competitors by name (chokidar, sane...) — confident, useful honesty",
        "Classic first-screen: one-line pitch + 'built from the best parts of other fine watch libs' + platform/Node support line + illustration"
      ],
      "weaknesses": [
        "Travis + AppVeyor badges long after abandonment — badge truthfulness decay",
        "Full 30-release changelog inlined in README instead of CHANGELOG.md link",
        "Second example has an out-of-scope `watcher` variable — copy-paste-broken snippet"
      ],
      "reusable": [
        "'Similar projects' section for small libs choosing against reinventing the reader",
        "Anti-lesson mirrored: changelog belongs outside README past ~5 entries"
      ]
    },
    {
      "file": "sr6033__lterm",
      "archetype": "web-app-service",
      "skeleton": "List of commands available presently, List of commands that can be added, Contributing",
      "strengths": [
        "Live demo link as literally the first line after logo: 'Check out the site live at: [live badge]'",
        "Feature surface as compact two-column table 'Command | Does...' — scannable capability proof",
        "Contributor guide names exact edit site and its traps: edit main.js, 'increase the size of arr', 'do not alter the positions of commands in arr2', with worked echo example"
      ],
      "weaknesses": [
        "Contribution depends on brittle internals (two parallel global arrays) — README documents the fragility instead of the code being fixed",
        "Typos in headings/labels ('webiste', 'Delets'); tab-indented ASCII art misrenders outside the author's editor"
      ],
      "reusable": [
        "For hosted toys/demos: live-instance link above everything else",
        "Contributor section gives exact file, exact lines, and known landmines"
      ]
    },
    {
      "file": "thelounge__thelounge",
      "archetype": "web-app-service",
      "skeleton": "Overview, Installation and usage, Development setup",
      "strengths": [
        "95-line README: every deep topic delegated ('refer to the install and upgrade documentation on our website') while contributor-critical commands stay inline",
        "Benefit bullets with bolded short name + payoff sentence: '**Always connected.** Remains connected to IRC servers while you are offline.'",
        "Hazard warning on dev-build path: '⚠️ While it is the most recent codebase, this is not production-ready! Run at your own risk.'",
        "Development setup is a contributor checklist: test/format/build/hot-reload commands + pre-commit hook install"
      ],
      "weaknesses": [
        "Stable install not runnable from README at all — one hop cost on the single most common task"
      ],
      "reusable": [
        "Bold-name + sentence benefit bullet pattern, 4-5 max",
        "Link out for user docs, keep contributor build/test commands inline — the asymmetry is deliberate"
      ]
    },
    {
      "file": "yeaight7__awesome-ai-devtools",
      "archetype": "awesome-list",
      "skeleton": "Why this exists, Start here, Explore by intent, Comparison Matrix, Browse The Shelves, New Arrivals, Needs review, Submit a tool, Roadmap",
      "strengths": [
        "Process transparency as header stats: '400 tools · 312 reviewed · 88 draft · 19 active reviewed shelves' plus stance line 'No rankings. No launch hype.'",
        "Public 'Needs review' queue exposing draft entries and why each is unpromoted ('Draft: source_model=not specified')",
        "Two-level navigation: 'Explore by intent' counts-links (Build with agents / Extend / Operate / Run locally) before any shelf content",
        "Generated-file banner declares edit path and regen command: 'edit data/tools.yml... then run npm run generate'; submission workflow = 3 npm commands + 'leave uncertain metadata as not specified instead of guessing'"
      ],
      "weaknesses": [
        "145 KB / 742 lines — README doubles as full catalog; shelves duplicate across categories, huge scan cost",
        "Single-shelf shelves (AI devtools security: 1 entry) render as empty-table noise"
      ],
      "reusable": [
        "Directory-style READMEs show reviewed-vs-draft counts and an inspection queue — trust through visible process",
        "Intent-based index with per-category counts before the full list",
        "Generation banner naming source-of-truth data file and regenerate command"
      ]
    }
  ],
  "cluster_patterns": [
    "First screen formula (13+/17): centered logo → one-line value sentence → small badge row (status/CI/license, not 10 vanity) → one demo visual (GIF/screenshot/diagram). Text-first pitch, visual as proof.",
    "Depth linked out, happy path inlined (Bridge, create-go-app, thelounge, refine, supabase-plus, hmpl, areg, size-limit): README carries the 2-minute start and contributor commands; everything else is one explicit link. Failure case is the opposite pole — QuickSwitch/awesome-ai-devtools inline entire manuals.",
    "<details> as the depth primitive (size-limit, QuickSwitch, hmpl, GTruf): collapsed blocks carry per-audience walkthroughs, annotated code explanations, and long feature subsections; summary line written to be informative while collapsed.",
    "Code sample paired with outcome artifact (refine, supabase-plus, joe, QuickSwitch, gaze, size-limit): snippet → screenshot/GIF of what it produces, sometimes with live-preview link.",
    "Multi-platform install strategies, three variants all accepted: (a) annotated single block '# On Windows' / '# On Linux' (GTruf), (b) per-OS/per-manager H3s (supabase-plus, Bridge), (c) binary-vs-source option split with 'easiest way' recommendation (joe, create-go-app).",
    "Features as bolded-name + benefit sentence, 4-8 bullets (thelounge, Bridge, size-limit, refine, hmpl); best instances quantify or name the mechanism instead of adjective ('**Always connected.** Remains connected... while you are offline').",
    "Honesty artifacts recur in the strongest entries: maturity status badge (Bridge), Limitations section (GTruf, QuickSwitch), 'not for X' scope sentence + 'choose something else when' (areg), Similar/Alternatives lists (gaze, changelog-generator), Coming-soon and draft-count disclosure (supabase-plus, awesome-list).",
    "Objection/competitor handling inline (supabase-plus, areg, gaze, changelog-generator, size-limit 'Who Uses'): state the rival, state the exact gap, cite proof.",
    "Tables where columns add information (options/defaults, threat states, benchmarks, command capability), bullets where order/narrative matters; the swap never happens in good files.",
    "Contributor section with executable specifics: exact commands (thelounge yarn test, awesome-list npm run generate), exact file/lines and landmines (lterm), migration path (changelog-generator --base)."
  ],
  "anti_patterns": [
    "Badged untruth: coverage badge linking to repo instead of coverage report (create-go-app); dead Travis/AppVeyor/gitter badges kept live (gaze, changelog-generator); commented-out winget badges shipped in source (QuickSwitch).",
    "First screen with no substance: PlexRipper — logo, star-plea ('helps to pay the rent!'), links; zero what/why/install.",
    "Manual/catalog dumped into README instead of linking or generating: QuickSwitch 562-line feature manual, gaze 30-release changelog, awesome-ai-devtools 145KB catalog.",
    "Advertising unreleased capability: 'apt / Coming soon' install methods (supabase-plus), 'UNDER VERIFICATION' package-manager blocks (QuickSwitch).",
    "Snippets that don't run or don't match: empty SQL function body (supabase-plus), out-of-scope `watcher` variable (gaze), instruction ordering that mislabels module as entrypoint (Spam-Detector).",
    "Wrong alt-text/labels exposing reuse: spam GIF alt='Animated gif pacman game' (Spam-Detector).",
    "Author-economy padding: monetization + self-promo sections, personal social badges, ProductHunt/Star-History stacks (create-go-app, Driver-Drowsiness-Detector, hmpl).",
    "Heading hierarchy inversion: pitch as H3s above the real structure, stale doctoc TOC misdescribing sections (changelog-generator).",
    "Rot-prone assets: imgur hotlinks, recordit.co videos (joe, create-go-app) — demos outlive their hosts.",
    "Contributing docs that encode fragile internals (edit global parallel arrays in main.js) instead of the code being made contribution-safe (lterm)."
  ]
}
```

17/17 files read in full (yeaight7 paginated 2 reads). No files created. Caveat: per-readme skeletons list H2s only, capped at 12 — areg-sdk had 13 H2s, dropped "License and community" from listing.