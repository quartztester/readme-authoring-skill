All 17 read fully. Findings:

```json
{
"per_readme": [
{"file":"AntonioFalcaoJr__EventualShop","archetype":"web-app-service",
"skeleton":"About, The Solution Architecture, Research, Performance, Running, Tests, References, Tech Stack, Contributing, Versioning, Authors, License",
"strengths":[
"Per-module CI badge matrix: 8 services x Command/Query stacks = 16 workflow badges in one markdown table — per-deployable-unit build truth at a glance",
"Honest status disclosure directly under badges: ':construction: Work in Progress (WIP)'",
"All essay/research depth folded in <details><summary> blocks (Reactive DDD, Event Sourcing, CQRS...) — README stays skimmable while proof-of-study stays inline",
"Every borrowed figure has numbered caption + citation link: '[Fig. 7: MSDN. Event Sourcing pattern]' — academic-grade attribution"]
,"weaknesses":[
"README doubles as literature review: ~70% is blockquoted third-party definitions; no quickstart to actually run one service; 85KB/1157 lines buries the operator path",
"Shipped '// TODO' placeholders visible in Production and Integration Tests sections",
"'Give a Star!' beg section inline inside About"]
,"reusable":[
"Multi-service repos: badge matrix table keyed by service x pipeline instead of badge soup",
"Wrap background/rationale prose in <details>; keep first screen operational",
"Caption + cite every borrowed figure, numbered"]},

{"file":"EduardaSRBastos__my-essential-toolbox","archetype":"web-app-service",
"skeleton":"Table of Contents, Included Tools, How to Use, Features, PageSpeed Insights Performance Score, Contributing, License",
"strengths":[
"For a 17-tool app, a category-grouped inventory (Converters/Finance/Health/Productivity/Text) each entry one verb-line: 'BMI Calculator - Calculate Body Mass Index based on height (cm) and weight (kg)' — scannable catalog beats feature prose",
"Performance claims backed by real PageSpeed desktop+mobile score screenshots in a table — earned badge via evidence, not shield",
"How to Use = 2 steps because usage is a live URL — zero-install path leads for web apps"]
,"weaknesses":[
"Features section is pure filler: 'Simple and intuitive interface. Useful tools for daily tasks.' says nothing",
"Star-beg as first Contributing bullet; repo-size vanity badge"]
,"reusable":[
"Multi-tool/utility collections: inventory list grouped by user goal, one line per tool",
"Substitute third-party audit screenshots (Lighthouse, codecov) for self-declared quality adjectives"]},

{"file":"IgorAntun__node-chat","archetype":"web-app-service",
"skeleton":"Buy me a coffee, Features, Setup, Usage, License",
"strengths":[
"One-sentence pitch enumerates concrete capabilities: 'provides the main functions you'd expect from a chat, such as emojis, private messages, an admin system'",
"'Live Demo' badge sits beside stars/version — demo treated as first-class status",
"Admin tiers phrased cumulatively: 'Moderator: The above plus the ability to kick and ban users' — no repetition, order carries meaning"]
,"weaknesses":[
"Donation appeal occupies section 2, above Features — monetization outranks content",
"'npm install' duplicated verbatim in Setup and Usage",
"'Other awesome features yet to be implemented' filler; screenshots hotlinked to imgur (rot risk)"]
,"reusable":[
"Cumulative 'The above plus...' phrasing for permission/tier lists"]},

{"file":"NASA__ogma","archetype":"cli-tool",
"skeleton":"Features, Table of Contents, Installation, Usage, Contributions, Acknowledgements, License",
"strengths":[
"Install paths ordered easiest-first with named fast path: 'Ubuntu 25.10 / Debian Forky or newer... sudo apt-get install ogma' before compile-from-source",
"Every install path ends with same verification: 'To test that Ogma is available, execute... ogma --help'",
">[!NOTE] callout refuses to vouch for LLM translation: 'Ogma does not guarantee that the result of a translation carried out by... --parse-prop-via is correct. It is your responsibility' — truthfulness about a fuzzy feature",
"Two animated GIFs under Features with italic captions prove integration before any words about install"]
,"weaknesses":[
"36KB usage reference (template vars, file formats) fully inlined — should link to docs; H1s used for all top sections so hierarchy flattens",
"Linux-from-source and Mac-from-source blocks near-verbatim duplicates",
"'Troubleshooting' is a stub pointing at issues/Dockerfiles"]
,"reusable":[
"Repeat a fixed verify-command after every install variant, including manual builds",
"Explicit GH-alert callouts for correctness limits of AI/external-tool features",
"List install fast paths newest/easiest distro package first, source-build last"]},

{"file":"Skydio__revup","archetype":"cli-tool",
"skeleton":"Features, Compatibility, Installing, Tutorial, More features, Configuring revup, Appendix",
"strengths":[
"Named Compatibility section with hard minimums and the reason: 'requires python 3.8 or higher and git 2.45 or higher... Revup uses flags only present in newer git versions'",
"Tutorial starts by telling you where NOT to run it: 'Creating test PRs can be spammy so don't do the tutorial on other people's repos' — anticipates blast radius",
"Each tutorial step: commands, then GIF of real result, then one-sentence 'Under the hood' explanation",
"Config precedence chain stated in one sentence, four file locations in order",
"Appendix 'Peer projects' credits tools it borrows from: 'revup builds on code from this project, especially graphql usage' + unofficial-product disclaimer"]
,"weaknesses":[
"Some code fences lack language tags; git-version prerequisite resolved by external link instead of per-OS command"]
,"reusable":[
"Compatibility section pattern: minimum versions + one-clause why",
"Credit sibling/inspiration tools with what exactly was borrowed — trust signal",
"Tell users the safe sandbox for trying destructive/social side-effect steps"]},

{"file":"amitmerchant1990__electron-markdownify","archetype":"desktop-app",
"skeleton":"Key Features, How To Use, Download, Emailware, Credits, Related, Support, You may also like..., License",
"strengths":[
"Hero GIF (not static shot) directly under centered logo+tagline+nav pills — motion demo above fold",
"Feature phrased name-dash-benefit with subline: 'LivePreview - Make changes, See changes / Instantly see what your Markdown documents look like in HTML as you create them.'",
"Every line of the copy-paste block carries its own comment ('# Clone this repository', '# Install dependencies')",
"Emailware ask is a distinctive one-friction ask, explained in-line: 'Meaning, if you liked using this app... send me an email'"]
,"weaknesses":[
"Non-informational badges (SayThanks.io, donate) dilute the version/CI signal",
"Donation asked three times (badge row, Emailware, Support) — 30% of file is monetization",
"Real users' path (Download releases) buried under dev clone-and-run path"]
,"reusable":[
"Feature template: bold name - imperative benefit - one concrete elaboration",
"Inline '#' comment per step in quickstart blocks"]},

{"file":"choojs__choo","archetype":"framework",
"skeleton":"Table of Contents, Features, Example, Philosophy, Events, State, Routing, Server Rendering, Components, Optimizations, FAQ, API",
"strengths":[
"Quantified-constraint pitch: 'A 4kb framework for creating sturdy frontend applications' — number does the persuading",
"Runnable full app (~30 lines) precedes Philosophy — working code before manifesto",
"Features uniform '__label:__ evidence' form: '__minimal size:__ weighing 4kb' ... '__small api:__ with only 6 methods there's not much to learn'",
"FAQ disarms objections in voice: 'Is choo production ready? Sure.'; API section signposts learning order: 'consider reading through the handbook first'",
"Philosophy sells a stance ('frameworks should be disposable, and components recyclable') — converts values into differentiator"]
,"weaknesses":[
"~120 lines of opencollective sponsor/backer avatar grids bloat tail; freenode chat link dead; travis-era badges stale"]
,"reusable":[
"Minimal complete runnable example as section 2, before concept sections",
"Reference-vs-tutorial split declared in README: API here, handbook for learning"]},

{"file":"doomemacs__doomemacs","archetype":"framework",
"skeleton":"Introduction, Features, Prerequisites, Install, Roadmap, Getting help, Contribute, LLM Policy",
"strengths":[
"First element is a trust alert: '[!CAUTION] doomemacs.com is not associated with nor endorsed by this project!' — anti-typosquat warning above own branding",
"Audience-named positioning sentence: 'tailored for Emacs bankruptcy veterans who want less framework in their frameworks'",
"Design mantras as bolded imperatives with rationale: 'Gotta go fast.' 'Opinionated, but not stubborn.' 'Your system, your rules.'",
"Prerequisites split 'Required' vs 'Optional, but recommended', then [!WARNING] names exact bad-version shapes: 'These end in .50, .60, or .9X'",
"Install is exactly 2 commands, then hands off: 'read our Getting Started guide' — inline minimal, depth linked; help section is an escalation ladder (docs > in-app help keys > doom doctor > FAQ > issue search > Discord)",
"LLM Policy as named section with numbered criteria + footnote explaining the file-upload rule"]
,"weaknesses":[
"20+ flat feature bullets with no grouping; commented-out stale CI badge left in source"]
,"reusable":[
"Two-line install + one-line handoff to full guide; never inline the whole setup",
"Getting-help as ordered escalation path, each rung one link",
"Warn with machine-checkable specifics (version suffixes), not 'use stable versions'"]},

{"file":"eylon-44__Buzz-OS","archetype":"hardware/embedded",
"skeleton":"Quick Start for Turtles, Manual for Wizards, Features, Issues",
"strengths":[
"Audience-tiered top-level split with persona names — 'Quick Start for Turtles 🐢' vs 'Manual for Wizards 🧙': progressive disclosure encoded in headings + TOC",
"Requirements table maps each dependency to its exact install command: '| Qemu | sudo apt install qemu-system |' — no hunting",
"Every usage step has a height-fixed screenshot/GIF directly beneath the sentence it proves; Quick Tips blockquote lists keyboard shortcuts right after first boot",
"Self-aware claim: 'probably the best operating system in the world (as of 1918 A.D.)' — humor signals hobby scope honestly"]
,"weaknesses":[
"Unix-only build stated in prose; Windows users offloaded to a stale release binary link",
"Commented-out TOC scaffolding left in source; typos ('issuse', 'inputing')"]
,"reusable":[
"Requirements/dependency table with per-row install command",
"Persona-named quickstart vs manual tiers for hobby/complex-system projects"]},

{"file":"gui-cs__Terminal.Gui","archetype":"library/sdk",
"skeleton":"Terminal.Gui enables building sophisticated console applications with modern UIs, Quick Start, Simple Example, Showcase, Documentation, Installing, Contributing, History",
"strengths":[
"One-line positioning statement as page 2: 'Cross-platform UI toolkit for building sophisticated terminal UI (TUI) applications on Windows, macOS, and Linux/Unix.'",
"Hero GIF's alt text doubles as stat sheet: '+11k stars, +50 built-in views, +1.7M downloads... MIT-licensed' — accessibility copy doing marketing work",
"Quick Start (4 template commands to running app) separated from Installing (library add); plus 'Run the comprehensive UI Catalog demo to explore all controls' — interactive demo over screenshot gallery",
"Docs links split by reader state: Getting Started vs 'Migration & Deep Dives' with a v1→v2 migration guide — serves newcomers and upgraders separately",
"Feature bullets bold-capability + payoff: 'Keyboard First; Mouse First Too - ...the user's hands never need to leave the keyboard; full mouse support too.'"]
,"weaknesses":[
"Mixed H1/H2 levels (# and ## as peer top-levels) — outline is incoherent",
"Undated vanity stats in alt text; competitor-anchored bullet (Claude Code/Copilot/Codex CLI) will date"]
,"reusable":[
"Ship a browsable catalog/demo app command instead of static screenshots for GUI libs",
"Two-audience docs block: new-user track + migration track"]},

{"file":"iharsh234__WebApp","archetype":"web-app-service",
"skeleton":"Demo, Site, Mobile support, Usage, Built with, To-do, Team, License",
"strengths":[
"Live demo URL is the second thing on the page, one line after intro",
"'Site' section is a screenshot tour sequenced as the user flow: Landing Page → Query Filled Form → Charts",
"Quantified investing claim in pitch: 'the principle of momentum investing, which returns 1% per month on average'",
"To-do section as public roadmap with invitation: 'Decide comparison models of Stocks. (suggestions are most welcome)'",
"Bug-report instruction specifies payload: 'including your search query and the expected result'"]
,"weaknesses":[
"Intro wrapped in raw <table> HTML — brittle, pointless",
"Section titled 'Usage' actually contains contribution workflow — mislabeled; no install/run steps at all",
"Team table mixes author avatar with data-provider logo as equals"]
,"reusable":[
"Screenshots ordered as task flow, not arbitrary gallery",
"State what a good bug report must contain in one sentence"]},

{"file":"ma-shamshiri__Human-Activity-Recognition","archetype":"data-science-ml",
"skeleton":"Table of Contents, About The Project, Prerequisites, Folder Structure, Dataset, Roadmap, Preprocessing, Results and Discussion, References, Contributors",
"strengths":[
"Papery IMRaD-shaped IA for a course DS project: About → Prerequisites → Folder Structure → Dataset → Roadmap → Method → Results → References",
"Folder tree maps every notebook/script to a pipeline role before reader opens a file",
"Dataset card in prose: source link, 20 Hz sampling, 51 subjects, 18 activities, device placement — reproducibility basics in README",
"Proper academic References list (7 papers, full citation format) + course attribution footnote"]
,"weaknesses":[
"Heavy inline-HTML scaffolding (<p align=justify>, rainbow divider images x10) — brittle decoration",
"Results tables are PNG images — unsearchable, inaccessible, unverifiable; typos indicating broken spacing edits ('whatWeiss', 'toexplore')",
"Plaintext personal emails of 4 contributors"]
,"reusable":[
"DS repos: annotated folder tree + dataset card (source, size, rate, link) as first-class sections",
"Cite the baseline paper(s) your comparison targets in the README itself"]},

{"file":"php-censor__php-censor","archetype":"web-app-service",
"skeleton":"System requirements, Features, Changelog, Installing, Updating, Configuring project, Migrations, Code style, Tests, Documentation, License",
"strengths":[
"Requirements lead with the disqualifier: 'Unix-like OS (**Windows isn't supported**)' — bolded negative saves everyone time",
"README-as-index discipline: '## Installing — See Installing section in documentation;' one line each for install/update — hard link-out",
"Shows the actual artifact users will write (`.php-censor.yml` project config) inline, plus the zero-config escape hatch enumerated",
"Every feature bullet deep-links its plugin doc; dogfoods own product: its own CI server badge in the badge row"]
,"weaknesses":[
"Migrations/Code style/Tests are maintainer detail inlined in README (belongs in CONTRIBUTING); DB-test example embeds credential-shaped strings"]
,"reusable":[
"Bolded 'not supported' rows in requirements",
"For self-hosted servers: inline the minimal user-authored config file, link everything else"]},

{"file":"sebyddd__SDVersion","archetype":"library/sdk",
"skeleton":"Requirements, Installation, Usage, API Reference, Privacy, Contributing, License",
"strengths":[
"Coverage stated as enumerable ranges, not vague: 'including all devices from iPhone 4 through iPhone 16... all Mac models including Apple Silicon (M1 through M4)'",
"Multi-PM install with declared default: '### Swift Package Manager (Recommended)' then CocoaPods then Manual — recommendation marker kills choice anxiety",
"Same capability shown in Objective-C and Swift back to back — dual-language examples for ObjC-era library",
"'Privacy' section preempts App Store compliance anxiety: 'includes a Privacy Manifest (PrivacyInfo.xcprivacy)... uses the utsname system call... does not require privacy declarations'"]
,"weaknesses":[
"~80 lines of raw supported-enum listings inline — prime <details>/link-out candidate",
"API Reference is signature dumps with no params/returns — half-reference worse than none"]
,"reusable":[
"'(Recommended)' marker on the default install path among N",
"Platform-compliance section (privacy manifest, permissions) for SDKs in regulated stores"]},

{"file":"sindresorhus__pageres","archetype":"library/sdk",
"skeleton":"Install, Usage, API, Task runners, Built with Pageres, Related",
"strengths":[
"Pitch = use case + quantified benchmark: 'A good way to make sure your websites are responsive. It's speedy and generates 100 screenshots from 10 different websites in just over a minute.'",
"Sibling product cross-linked at line 2 in italics: 'See pageres-cli for the command-line tool.' — library/CLI split without duplication",
"Platform caveat is a one-line note under Install, not a section: 'Note to Linux users: If you get a \"No usable sandbox!\" error...'",
"API section is a strict per-option schema: Type / *(unit)* / Default: / behavior, uniformly — 20 options, zero ambiguity",
"Advanced option gets full runnable snippet + guardrail: 'This gives you a lot of power to do custom stuff... Note: Make sure to not call page.close()'"]
,"weaknesses":[
"Title is a promo image only — no text project name for search/alt contexts (minor)"]
,"reusable":[
"Quantified workload claim (N x M in T time) instead of 'fast'",
"Uniform Type/Default/Description option reference",
"One-line caveat under Install for known per-OS errors, with fix link"]},

{"file":"supunlakmal__thismypc","archetype":"desktop-app",
"skeleton":"App Screenshots, Folder Structure, What (This my pc) ?, Why (This my pc) ?, How to (Wiki) ?, Developing, Angular Project, Electron Project, Node Server, Graphql, REST API, Database, Licensing",
"strengths":[
"Question-form WHY/WHAT/HOW triad for motivation; usage offloaded to wiki, README stays index",
"Annotated monorepo tree comments each dir: 'thisMyPCApp  # Electron JS app folder' — orientation for a 4-component repo",
"Per-component setup follows identical shape (cd X / npm i / run) so reader repeats pattern 3x without re-learning",
"Honest maturity table: '| Linux | Pending |' — per-platform status instead of claiming support",
"Each command paired with terminal GIF replay of that exact command"]
,"weaknesses":[
"Four API/socket tables with every Description cell '-' — scaffold without content",
"Copy-paste bugs: Electron step says 'cd thisMyPCWeb'; 'npm node index.js' is not a command; website badge checks shields.io not thismypc.com"]
,"reusable":[
"Annotated folder tree for multi-component repos, one comment per top-level dir",
"Per-platform status table (Developing/Pending/Ready) as truthful support matrix"]},

{"file":"voltagent__voltagent","archetype":"framework",
"skeleton":"Core TypeScript Framework, Sponsors, Quick Start, Examples, VoltOps Console, Learning VoltAgent, Contribution, Contributor Thanks, License",
"strengths":[
"Opens by splitting the product in two with anchor targets: 'two main parts: Open-Source TypeScript Framework / VoltOps Console Cloud Self-Hosted' — OSS-evaluator and buyer routed immediately",
"Quick Start ends with verbatim expected terminal output including banner 'VOLTAGENT SERVER STARTED SUCCESSFULLY' — shows what success looks like",
"Every capability bullet links its docs page — inline breadth, linked depth, ~13 features in 13 lines",
"Numbered 5-step console interaction walkthrough with playable GIF demo; live demo URL for the hosted product",
"i18n language switcher row (5 README translations) beside hero"]
,"weaknesses":[
"Console section is ~10 marketing screenshots duplicating docs; sponsor table + contributor image wall add weight",
"Mixed html <h2 id=> and markdown headings"]
,"reusable":[
"Split-product README: name OSS part vs paid part in first paragraph, anchor-linked",
"Print expected success output after quickstart commands",
"Capability list where every item is a docs link — README as table of contents with claims"]
}
],
"cluster_patterns": [
"First screen formula in 12+/17: centered logo or hero GIF, one-line pitch, badge row, then nav pill line or TOC before any prose (markdownify, voltagent, Terminal.Gui, choo, node-chat, toolbox, Buzz-OS, php-censor, thismypc...)",
"Quantified claims beat adjectives: '4kb framework', '100 screenshots from 10 websites in just over a minute', 'iPhone 4 through iPhone 16', 'python 3.8... git 2.45 or higher', 'more than 70 functions' (choo, pageres, SDVersion, revup, Buzz-OS)",
"Minimal inline install, depth linked: doomemacs 2 commands + handoff; php-censor one-line stub sections; Terminal.Gui quickstart vs docs site; revup 'see the docs or run revup -h'; choo API-as-reference with handbook-first pointer",
"Verify-after-install ritual: fixed verify command per path (ogma 'ogma --help', revup 'revup -h') or verbatim success output (voltagent banner)",
"Multi-platform/multi-PM install = subsections per OS/package-manager, ordered easiest-first, with declared default '(Recommended)' and one-line platform caveats (ogma, SDVersion, revup Compatibility, pageres Linux note, markdownify WSL note, Buzz-OS dependency table)",
"Demos adjacent to the claim: GIF/screenshot directly under the step it proves (revup tutorial steps, Buzz-OS, thismypc, voltagent console, markdownify hero)",
"Benefit-phrased bold-label features: capability name + payoff clause (Terminal.Gui, markdownify, choo '__label:__ evidence', doomemacs mantras)",
"Deliberate truthfulness devices cluster together: WIP banner (EventualShop), Compatibility minimums (revup), platform status table (thismypc), unverified-output NOTE (ogma), unofficial-product disclaimer (revup), CAUTION domain warning (doomemacs), 'Windows isn't supported' (php-censor)",
"Annotated folder tree as orientation for multi-component/notebook repos (thismypc, Human-Activity-Recognition, Buzz-OS, revup generated-file listing)",
"Sibling-product split via cross-link not duplication: pageres↔pageres-cli, voltagent framework↔VoltOps, markdownify↔web version, Terminal.Gui↔moved examples repo",
"Contribution/help sections specify payload: bug report contents (WebApp, revup '-v verbose logs'), commit conventions with exact format (ogma 'Refs #<ISSUENUMBER>'), help escalation ladder (doomemacs)"],
"anti_patterns": [
"Monetization above content: donation block before Features (node-chat), donation asked 3x (markdownify), star-beg as Contributing bullet #1 (toolbox, EventualShop, Buzz-OS); non-informative badges (SayThanks.io, forthebadge, repo-size) dilute real CI signals",
"README-as-docs-dump: 70-90% of file is reference/literature (EventualShop 85KB, ogma 36KB usage reference, choo full API) — first-screen value lost for evaluators",
"Step duplication across platforms/sections: ogma Linux≈Mac blocks, node-chat Setup vs Usage both 'npm install'",
"Table scaffolding without content: all Description cells '-' (thismypc); results as PNG screenshots unsearchable (HAR)",
"Mislabeled sections: 'Usage' containing contributing steps (WebApp); '## Installing' pointing at '## Installing' in docs (php-censor, borderline)",
"Shipped TODO placeholders in real sections: 'Production // TODO' (EventualShop)",
"Host/link rot: imgur screenshots, dropbox-hosted logo, freenode IRC link, shields.io website badge pointed at shields.io not own site, commented-out stale CI badges (node-chat, SDVersion, choo, thismypc, doomemacs)",
"Broken/duplicated copy-paste commands: 'npm node index.js', wrong 'cd' target (thismypc) — comment-styled blocks go unchecked",
"Brittle decorative HTML: <table>-wrapped intro, rainbow divider images, align=justify everywhere (WebApp, HAR)",
"30-120 line sponsor/backer avatar grids and contributor image walls mid-document (choo, voltagent)",
"Undated vanity stats embedded in image alt text (Terminal.Gui); plaintext personal emails (HAR)"]
}
```

Skipped: no per-file re-render check of relative image paths; a couple of H2-skeleton lists truncated at 12 per spec (choo/voltagent have extras like License).