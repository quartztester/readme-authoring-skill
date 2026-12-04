All 17 read fully. Findings:

```json
{
  "per_readme": [
    {
      "file": "CCOSTAN__Home-AssistantConfig",
      "skeleton": "(no H2s; H3-as-section) Quick navigation, What this repo is (and isn't), Repo layout and files you won't see, Platform, Featured examples to start with, Docker add-ons & utilities, Gear tied to real automations, Gear and affiliate links",
      "archetype": "config/dotfiles",
      "strengths": [
        "Scope disclaimer in first paragraph, repeated twice: 'This is not a turnkey clone-and-run setup; borrow ideas, adapt entity IDs/secrets' — preempts wrong-audience issues",
        "'What this repo is (and isn't)' section names anti-purpose explicitly: 'A place to reverse-engineer patterns, not a deployment guide'",
        "Every featured example is a triple: source file link + walkthrough video + written guide, so readers pick their media",
        "Truthful badges: HA-version badge links to the actual config/.HA_VERSION file, last-commit/commit-activity badges as maintenance proof"
      ],
      "weaknesses": [
        "~100 inline shields.io badge images used as plain links — first screen is badge noise, render-heavy",
        "Affiliate gear table dominates half the doc; some rows self-label as stale/under-evaluation, honest but bloated",
        "No H2 hierarchy at all (h1/h3/h4 HTML soup); 'Latest video' block is promo, not documentation"
      ],
      "reusable": [
        "For browsing/inspiration repos, state 'what this is (and isn't)' up top to deflect install questions",
        "Point a version/liveness badge at the real in-repo source of truth, not a static number",
        "Treat issues as changelog: say 'Issues double as a changelog and design history' instead of faking one"
      ]
    },
    {
      "file": "Grigorij-Dudnik__Clean-Coder-AI",
      "skeleton": "Relax and watch it code, Demo videos, Why Clean Coder?, Key advantages:, Something got broken?, Say thanks, Hall of Fame",
      "archetype": "web-app-service",
      "strengths": [
        "Competitor comparison table with ✅/🟡/❌ that scores itself honestly: own UI row says '❌ Terminal only' — credibility via self-demotion",
        "Install in 4 copy-paste lines under a playful heading ('Relax and watch it code'), detailed steps linked out to docs",
        "Feature bullets each deep-link to a docs page, so the list doubles as navigation"
      ],
      "weaknesses": [
        "Unsubstantiated superlatives ('Probably the most intelligent AI coder out there') plus typos ('advanced', 'Planer') undercut the pitch",
        "Star-begging twice (top banner + 'Say thanks' section with GIF) reads as engagement-farming",
        "No license, contribution, or config/API section at all"
      ],
      "reusable": [
        "Comparison table against named alternatives must include rows where you lose — the honest ❌ sells the ✅ rows",
        "Give minimal in-README install plus one link to full docs, satisfying both skimmers and doers"
      ]
    },
    {
      "file": "L0garithmic__FastColabCopy",
      "skeleton": "About The Project, Importing, Usage, Examples, Best Practice, Credits, Acknowledgements, Sponsors",
      "archetype": "cli-tool",
      "strengths": [
        "Quantified one-line pitch: 'transfer files in Google Colab 10-50x faster' — number beats adjective",
        "'Best Practice' section gives operational tuning heuristics, not features: 'For large groups of medium/small files, 15-40 threads seems to work best'",
        "Known bug inlined where it bites: 'Currently --sync breaks if rsync is ran after'",
        "Usage block is verbatim --help output — docs and CLI can't drift"
      ],
      "weaknesses": [
        "Broken HTML nesting (h1 wrapping p, unclosed tags); TOC anchors under a centered <p>",
        "Sponsors/Acknowledgements section is boilerplate copy-paste unrelated to the script",
        "Typo in shipped text ('faster then rsync')"
      ],
      "reusable": [
        "Add a 'Best practice / tuning' section for perf tools: concrete parameter ranges from real use",
        "Reproduce CLI --help text verbatim as the Usage section",
        "For notebook/Colab tools, show paste-and-run import (wget raw URL) before pip install"
      ]
    },
    {
      "file": "PostHog__posthog",
      "skeleton": "PostHog is your product's context layer, Table of Contents, Getting started with PostHog, Setting up PostHog, Learning more about PostHog, Contributing, Open-source vs. paid, We're hiring!",
      "archetype": "web-app-service",
      "strengths": [
        "H2 headline is a thesis, not the project name: 'PostHog is your product's context layer' — positioning in the first heading",
        "Genuinely novel: <details> block 'What is this, a readme for agents?' addressing AI agents as a second audience, with MCP install command and llms.txt pointers",
        "Badge-truthfulness in pricing copy: '97% of users pay $0. No card is required' — concrete, checkable",
        "Explicit boundary section 'Open-source vs. paid' with a posthog-foss mirror for purists; disclaims support for self-host ('We _do not_ provide customer support')",
        "SDK matrix as 3-column Frontend/Mobile/Backend table instead of 20-deep bullet list"
      ],
      "weaknesses": [
        "Feature catalog (6 bold categories x ~3 bullets, ~20 links) is closer to a landing page than a README; first scroll never reaches install",
        "Auto TOC links 'Table of Contents' to itself"
      ],
      "reusable": [
        "Collapse an agent/machine-facing section in <details> with its own setup command — README serving two readerships",
        "Disclose the free-tier boundary numerically and the unsupported path bluntly, in the README not only in docs",
        "Reduce one-line install for the advanced path to a single curl|bash with prereqs named in an inline comment"
      ]
    },
    {
      "file": "aimeos__aimeos-typo3",
      "skeleton": "Table Of Contents, Installation, TYPO3 Setup, Site Setup, Page Setup, License, Links",
      "archetype": "plugin-extension",
      "strengths": [
        "Version claim up front, disambiguated: 'This document is for the latest 25.10 release and later' then explicit Stable/LTS pair — no reader guesses doc/target match",
        "Install branches by audience (Composer / DDev / TER legacy install), each self-contained with its own commands",
        "GUI wizard steps get a screenshot per step, one image per click sequence",
        "Failure-path pointers inline: 'If composer complains...add this to composer.json', 'check the Database Setup section'"
      ],
      "weaknesses": [
        "Duplicate TOC anchor ('Go to the Import View' listed twice, case-drifting headings) and anchor mismatch (#database-setup vs 'Database setup' heading)",
        "Heading hierarchy drifts: 'TYPO3 Setup' H2 vs TOC promise; several one-step H3s ('Upload the page tree file')"
      ],
      "reusable": [
        "State which software versions the document targets, plus current stable/LTS list, before any command",
        "For GUI-heavy setup: one screenshot per click sequence, alternating bullet-steps and image"
      ]
    },
    {
      "file": "athityakumar__colorls",
      "skeleton": "Table of contents, Usage, Installation, Recommended configurations, Custom configurations, Updating, Uninstallation, Contributing, License",
      "archetype": "cli-tool",
      "strengths": [
        "Flag reference is a visual card: one screenshot per flag under one-line description — the README doubles as the product's man page",
        "Install handles per-terminal environment notes inline (macOS stock Terminal, iTerm2, HyperJS) plus rbenv-specific patch, plus a fallback video replaying steps 2-6",
        "Rare 'Updating' and 'Uninstallation' sections with the exact gem commands — full lifecycle covered"
      ],
      "weaknesses": [
        "Every section is an H1 — heading hierarchy fully abused; TOC is 24 lines including 13 flag anchors",
        "Placeholder shipped in the doc: 'Sort by modification time... (NEED TO ADD IMAGE)'",
        "forthebadge 'made with ruby'/'built with love' badges are pure decoration; dead link style issues (stray backtick in a cp command)"
      ],
      "reusable": [
        "CLI flag docs as screenshot-per-flag grid instead of prose or --help dump",
        "Cover the full install lifecycle: install, configure, update, uninstall — each one command",
        "Never ship TODO-image placeholders; remove the row or take the screenshot"
      ]
    },
    {
      "file": "dbt-labs__dbt-core",
      "skeleton": "About dbt v2.0, Supported operating systems and architectures, Understanding dbt, Getting started, Join the dbt Community, Reporting bugs and contributing code, Code of Conduct, License",
      "archetype": "framework",
      "strengths": [
        "First element after logo is a > [!WARNING] callout redirecting v1 users to the 1.latest branch during the Rust rewrite — prevents the single most costly misread of the repo",
        "OS/arch support matrix with explicit legend: '🟢 — Supported today / 🟡 — Not yet supported'; admits Windows ARM gap",
        "v1 delta as bolded single-word ledes ('**Faster** —', '**Stricter** —') each followed by one measurable sentence",
        "Everything operational linked out to docs; README stays ~70 lines"
      ],
      "weaknesses": [
        "'Getting started' is three links, zero runnable commands — no command exists in the whole README (defensible for a binary-not-yet-shipped, still a friction gap)"
      ],
      "reusable": [
        "Repo-state warning callout (branch moved / rewrite in progress) as the very first content block",
        "Support-matrix table with a stated legend and honest 🟡 cells instead of vague 'most platforms' prose"
      ]
    },
    {
      "file": "dutrevis__spark-resources-metrics-plugin",
      "skeleton": "Table of Contents, User Guide, Developer Guide, Prior art, Next steps",
      "archetype": "plugin-extension",
      "strengths": [
        "Two-audience spine: 'User Guide' vs 'Developer Guide' at H2, TOC branches accordingly",
        "Every alternative install method numbered inside a collapsed <details> ('1. Adding a new property... (click to expand)') — 6 methods without the wall of text",
        "Precedence note where it matters: cites Spark docs on config precedence (programmatic > CLI > defaults file) right after activation steps",
        "Honest capability matrix: Scala 3 row is 'Compiles ❌ / Runs ✅' with the distinction preserved",
        "'Prior art' names the two inspiring projects and lists 3 numbered differentiators"
      ],
      "weaknesses": [
        "Three metadata badge-tables (version/build/coverage, Maven/Sonatype, releases) before any prose — heavy first screen",
        "Metric enumeration (/proc/meminfo field lore) is implementation detail that could live in code docs"
      ],
      "reusable": [
        "Collapsible numbered alternatives for multi-path install/activation",
        "User-Guide/Developer-Guide split at top level when a doc serves two jobs",
        "Prior art section: name inspirations, then numbered concrete differences"
      ]
    },
    {
      "file": "gitpoint__git-point",
      "skeleton": "Table of Contents, Introduction, Features, Feedback, Contributors, Build Process, Backers, Sponsors, Acknowledgments",
      "archetype": "mobile-app",
      "strengths": [
        "Mobile-correct first screen: logo, one-liner ('GitHub in your pocket'), then App Store/Google Play badges as the primary CTAs — install for end users is one tap, not a command",
        "Features phrased as user verbs, not internals: 'Review and merge pull requests', 'Control your unread and participating notifications'",
        "Developer-keys note removes clone-and-run friction: keys 'are for development purposes... feel free to use them', with the exact OAuth callback URL to set"
      ],
      "weaknesses": [
        "Stale-infrastructure badges: Travis CI and Coveralls links for a repo that moved to GitHub-era tooling",
        "Sponsors section is 10 repeated <img> placeholders (mostly empty gray boxes); screenshots hotlinked from i.imgur.com (fragile)",
        "No user-facing screenshot grid of actual app screens near the pitch; images are generic promo"
      ],
      "reusable": [
        "Mobile README: store-badge CTAs above the fold; dev README comes second",
        "Publish working dev/test API keys plus required callback-URL config so a clone actually runs"
      ]
    },
    {
      "file": "htmlhint__HTMLHint",
      "skeleton": "Table of Contents, Installation and Usage, Example output, Configuration, Docs, License, Contributors, Backers, Sponsors",
      "archetype": "cli-tool",
      "strengths": [
        "Runtime prereq stated before install: 'HTMLHint requires Node.js 22 or later'",
        "Local vs global install split by intent, each with a why sentence: 'In case you want to include HTMLHint as part of your project' vs 'tools that run across all of your projects'",
        "Programmatic API shown twice, ESM and CommonJS variants — no module-system guessing",
        "All four config mechanisms shown as 2-line command pairs (auto-discover, --config, --rules, inline comment)"
      ],
      "weaknesses": [
        "'Example output' H2 ships empty — headline with zero content (broken section, likely image removed)",
        "Redundant 8-line TOC for a ~5-section doc; OpenCollective backer/sponsor filler at bottom"
      ],
      "reusable": [
        "Dual ESM/CommonJS snippet for every JS library's programmatic entry point",
        "Frame multiple install modes by reader intent, one rationale sentence each",
        "Delete a section heading the moment its content is gone — empty headings read as broken product"
      ]
    },
    {
      "file": "kopach__karma-sabarivka-reporter",
      "skeleton": "Table of Contents, Why?, Features, Install, API, Usage, License, Stargazers over time",
      "archetype": "plugin-extension",
      "strengths": [
        "Problem-first 'Why?' section narrates the failure mode before naming the fix: coverage hides untested files, 'this source code file won't be shown in coverage report at all'",
        "Literal before/after screenshot pair as the entire value demo, placed above the fold",
        "Ordering caveat as bold callout exactly where it bites: \"'sabarivka' should go before 'coverage' in reporters list\"",
        "Config snippets carry inline comments separating include-pattern from exclude-pattern intent ('note ! sign on the beginning')"
      ],
      "weaknesses": [
        "Dead badges: LGTM badge service no longer exists; political banner occupies the very first line",
        "Stargazer chart as a content section is vanity decoration"
      ],
      "reusable": [
        "Single-purpose plugin README opens with 'Why?' — the bug/gap it closes in one paragraph — before any feature or install",
        "Before/after image pair beats any feature list for a tool that changes an existing report"
      ]
    },
    {
      "file": "mkosir__react-parallax-tilt",
      "skeleton": "Live Demo, Install, Features, Example, Props, Gyroscope - Device Orientation, Development, Contributing",
      "archetype": "library/sdk",
      "strengths": [
        "Every feature bullet ends with [🔗demo] linking to the exact Storybook story — features are try-it-now links, not claims",
        "Props as a scannable API card: name, type, '▶︎ indicates the default value', unit and range ('Range: 0°-90°'), one-sentence behavior — inline API reference done right",
        "Quantified constraints up top: 'Lightweight 2.9kB, zero dependencies', 'Works with React v15 onwards'",
        "Platform caveat section flags experimental API, links caniuse, then collapses the iOS permission flow in <details>",
        "Badge grid grouped by concern rows (release / CI / deploy) rather than one soup"
      ],
      "weaknesses": [
        "Full 30-prop reference inlined instead of linked out — README length is mostly API dump",
        "13 badges before the tagline"
      ],
      "reusable": [
        "Per-feature live-demo deep link ([🔗demo] per bullet) turns feature claims into verifiable evidence",
        "Props/flags docs pattern: type, default marker, range, one-line effect — same shape every entry",
        "Collapse platform-specific setup gotchas (permission dialogs, OS versions) in <details> below the caveats list"
      ]
    },
    {
      "file": "release-it__release-it",
      "skeleton": "Installation, Usage, Yarn & pnpm, Monorepos, Global Installation, Containerized, Videos, articles & examples, Configuration, Interactive vs. CI mode, Latest version, Git, npmjs.com Releases",
      "archetype": "cli-tool",
      "strengths": [
        "Hub-and-spoke discipline: each topic is one paragraph then '→ See [docs] for more details' — README is a router, depth lives in docs/ (pattern repeated ~10 times, consistently)",
        "One-command bootstrap that writes config for you: 'npm init release-it', minimal manual path shown right after",
        "Interactive UX demoed as a GIF of the actual prompts ('You will be prompted to select the new version') — for a CLI, demoing prompts beats documenting flags",
        "Edge-case recipes as first-class H2s: 'Update or re-run existing releases' with a concrete failure scenario (npm publish succeeded, tag push failed) and the exact recovery flags",
        "Support-matrix table release-it-major → minimum Node version; plugin ecosystem as Plugin|Description table"
      ],
      "weaknesses": [
        "Numbered reference-style links ([26], [85]) throughout — rendered fine, but the raw file (what agents/diff-readers see) is unreadable prose",
        "Sponsor ask duplicated verbatim at top and bottom"
      ],
      "reusable": [
        "'→ See X for more details' as the single mechanism for linking out; keep each topic ≤1 paragraph inline",
        "Document recovery/edge recipes (partial-failure rerun) with the exact flag combination",
        "Major-version-to-runtime support table instead of 'requires recent Node'"
      ]
    },
    {
      "file": "shivrajsinhzala__transit-timetables",
      "skeleton": "Refresh the timetables, Hosting, What Google may index, Brand, Ads, How a timetable is decided, Town-to-town pages, Licences and attribution, Related Projects",
      "archetype": "web-app-service",
      "strengths": [
        "First screen is pure grounded specificity: '123 bus, tram, train and ferry networks... about 8,900 routes and 298,000 stops... about 235,000 pages, rebuilt weekly, served by nginx on one small server... paid for by AdSense' — scale, stack, and business model in one paragraph",
        "Explicit honesty boundary: 'These are scheduled times, not live vehicle positions' — kills the top wrong-expectation",
        "Every mechanism cites the implementing file ('scripts/build-data.mjs', 'data/systems.mjs') — README doubles as code map",
        "Dated incident kept in the doc: 'on 28 Oct 2026 Google dropped nearly every page... The recovery plan is a small site of pages with proven demand' — decisions carry their why",
        "Dead path documented, not hidden: Workers route 'still exists but is no longer used, because every page view counted toward the request limit'"
      ],
      "weaknesses": [
        "Zero end-user artifacts: no screenshot, no feature tour — the doc addresses only the maintainer, no audience split",
        "Title 'Stopwatch' vs repo name transit-timetables vs 'Stopwatch Live' in Related Projects pointing at the same URL — naming confusion"
      ],
      "reusable": [
        "One-paragraph first screen with auditable numbers (routes/pages/server count) instead of adjectives",
        "State the product's honest limit as one early sentence; write dated incident/reason notes where policy looks arbitrary",
        "Cite the file path behind every described mechanism"
      ]
    },
    {
      "file": "stevenfoncken__multitool-for-spotify-php",
      "skeleton": "Why?, Table of Contents, Features, Getting Started, Development, TODOs, Future Features, Changelog, Help & Questions, Contributing, Author, Credits, Support, Disclaimer",
      "archetype": "cli-tool",
      "strengths": [
        "Support tri-fecta as the very first line: pre-filled 'Report a Bug · Request a Feature · Ask a Question' links with template + labels baked into URLs",
        "9-step OAuth setup ends with a shape example: 'It should look like this (but with your own values)' plus fake credentials — closes the 'did I do it right?' gap",
        "CSV input contract as a column/Description/Required table with a downloadable sample file",
        "Trademark disclaimer unusually thorough (also its own joke: 'Before taking legal action, please contact this address')",
        "Collapsible TOC keeps 28-entry nav off the first screen"
      ],
      "weaknesses": [
        "'☑️ TODOs: [ ] Add unit tests' — ships admitting zero tests, and personal-ascription filler elsewhere ('Everything that comes to my mind while I'm showering')",
        "Emoji-heavy headings + ~15 H2 sections for a 4-command tool; Credits duplicates what composer.json holds"
      ],
      "reusable": [
        "Pre-filled issue/feature/question link trio at the top instead of a buried Contributing pointer",
        "After any credential/config step, show a fake-but-shape-correct example of the finished file",
        "Tabular contract (field / description / required) for file-format inputs"
      ]
    },
    {
      "file": "themerdev__themer",
      "skeleton": "Table of contents, Getting started, CLI documentation, API documentation, Themer color sets, Themer templates, Prior art, Contributing",
      "archetype": "framework",
      "strengths": [
        "Multi-surface routing up top: numbered Web UI / CLI / API paths, then a Web-UI-vs-CLI feature comparison table ('Instant preview ✅/❌', 'Seamless dotfiles integration') that tells readers which surface to use — best interface-selection pattern in the cluster",
        "CLI options as a 4-column table: Option / Description / Default / Available options — full flag reference in one grid",
        "Semantics table for opaque keys: color 'accent0 → error, VCS deletion, Red' so custom themes aren't guesswork",
        "Web-only vs CLI capability stated repeatedly and precisely ('Only available on themer.dev', '3D (web-only)')",
        "One-line pro tip cross-sells the easier surface mid-API-docs: use Web UI, click Download for a correct colors.js"
      ],
      "weaknesses": [
        "Color-set + template catalogs (~90 rows of preview images) dominate the doc; belongs behind a link with the table count as teaser",
        "Assets pinned to commit-hash jsDelivr URLs — robust for display but makes diffs noisy"
      ],
      "reusable": [
        "Tools with multiple interfaces open with a numbered surface picker plus a capability-comparison matrix",
        "Options table format flag/description/default/allowed-values",
        "For extension points, document key semantics in a mapping table, not prose"
      ]
    },
    {
      "file": "yvann-ba__ft_transcendence",
      "skeleton": "How to Run It, How It Works, Check our Team",
      "archetype": "web-app-service",
      "strengths": [
        "Screenshot grid literally first — product before words; 2x2 UI gallery under the hero image",
        "Whole bring-up in one copy-pasteable block with inline # comments as step labels ('# Create your .env file from example', '# Start the application with Docker')",
        "Platform branch inside the same block: 'make / # OR for Windows users / docker-compose ...' — no forked install sections",
        "Demo video parked in a <details> so first screen stays light; features grouped by reader concern (Game / User / Security)",
        "OAuth external-dependency caveat as a note directly under the run block"
      ],
      "weaknesses": [
        "No H1 project name at all — document opens on an image, title is buried in an H3 description; no License/Contributing section",
        "'Access the application' line 'https://localhost:8443' is a bare URL in the bash block, not a command — copy-paste breaks",
        "Meta section self-certifying 'Featured on Awesome README' is audience-pleasing filler"
      ],
      "reusable": [
        "Single commented command block as the entire quickstart, comments doubling as step names",
        "Put the OS-specific alternative as a '# OR for Windows users' line inside the same block",
        "Collapsible demo video to keep heavy media off the first screen"
      ]
    }
  ],
  "cluster_patterns": [
    "First screen formula (12+/17): logo, one-line pitch, one visual proof (GIF/screenshot/video-thumb), small truthful badge row; best pitches quantify — '10-50x faster', '2.9kB, zero dependencies', '235,000 pages, rebuilt weekly'",
    "Install is branched by intent, never one path: per role (Composer vs TER legacy), per mode (local vs global with a why sentence), per surface (Web UI vs CLI vs API comparison table), per OS ('# OR for Windows users' inline)",
    "Depth discipline: exemplars link out with a fixed device — release-it's '→ See [docs] for more details' repeated per topic; dbt/themer/aimeos keep README as router, docs hold depth",
    "<details> is the cluster's tool for the second dimension: alternative install methods (spark, numbered 1-6), secondary audiences (PostHog's agent section), platform gotchas (iOS permission), heavy media (demo video), TOC — collapses preserve searchability without wall-of-text",
    "Tables where axes exist, bullets for capabilities: OS/arch matrix with legend (dbt), version-runtime support (release-it), compiles/runs (spark), interface capability (themer), competitor comparison with self-❌ (Clean Coder); feature lists stay bullets, ideally with per-item demo links (react-parallax-tilt)",
    "Badged truthfulness over badges: honest losing cells (🟡 Windows ARM, 'Compiles ❌ Runs ✅', '❌ Terminal only'), explicit not-this disclaimers ('not live vehicle positions', 'not a turnkey clone-and-run setup', 'We do not provide support for open source deployments'), support matrices with stated legends",
    "Problem-first sections in 4+ files: 'Why?' narrating the failure mode (karma-sabarivka's fake coverage, multitool's FOMO story), 'Prior art' naming inspirations plus numbered differences (spark, themer)",
    "Collapsible/inline caveats placed where they bite: ordering warnings above the affected config, precedence notes after activation steps, known-bug notes inside the related flag docs",
    "Every mechanism cites its file path (transit-timetables throughout, aimeos config paths, CCOSTAN yaml links) — README as code map",
    "Community tail (backers/sponsors/star-asks) appears in 6+ files and is uniformly the weakest, most filler-dense zone"
  ],
  "anti_patterns": [
    "Empty shipped sections: htmlhint 'Example output' heading with zero content — reads as broken product",
    "Placeholder text shipped: colorls '(NEED TO ADD IMAGE)'; TODO-as-feature ('☑️ Add unit tests' in a shipped CLI's README)",
    "Heading-hierarchy abuse: colorls every-section-is-H1; CCOSTAN no-H2 h1/h3/h4 HTML soup; ft_transcendence opens on an image with no H1 title",
    "Stale/dead badges kept lit: Travis CI + Coveralls (gitpoint), LGTM (karma-sabarivka) — badge rot is a maintenance-truth lie",
    "Badge-as-link spam: CCOSTAN ~100 shields images used as nav buttons; 13-badge prelude (react-parallax-tilt); 3 metadata tables before prose (spark)",
    "Unsubstantiated superlatives + typos ('Probably the most intelligent AI coder out there') — max claim, min proof; contrast with quantified peers",
    "Sponsor walls of blank placeholder images (gitpoint's 10 repeated <img> slots) and repeated star-begging banners (CCOSTAN, Clean Coder, karma, multitool)",
    "TOC bloat on short docs: 24-line TOC with 13 flag anchors (colorls), 8-line TOC for 5 sections (htmlhint), TOC linking itself (PostHog)",
    "Broken/duplicate anchors and case-drifting headings (aimeos '#database-setup', duplicated 'Go to the Import View')",
    "Raw-file unreadability from numbered reference-style links everywhere (release-it) and fragile external image hotlinks (gitpoint on i.imgur.com)",
    "Wrong-audience docs: transit-timetables has no user-facing onboarding despite being a public site; PostHog README is a landing page that never reaches a command on screen one"
  ]
}
```

Summary: read all 17 cluster-4 READMEs in full. Extracted per-file skeletons, strengths, weaknesses, reusable techniques plus 10 cluster patterns and 11 anti-patterns. Standout novel finds: PostHog's agent-facing `<details>` README section, themer's interface-selection comparison matrix, release-it's uniform "→ See docs" hub pattern, transit-timetables' dated-incident honesty. No files created; findings delivered inline above. Not checked: rendered GitHub HTML of these files (analysis is raw-markdown-based; image validity unverified).