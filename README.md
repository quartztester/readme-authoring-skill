<!-- TODO: add a logo or banner at docs/logo.png -->

# readme-authoring skill

**A portable AI skill that writes dual-audience READMEs for apps, libraries and CLIs, distilled from 51 studied repos: 21 heavily-starred projects plus 30 curated awesome-readme examples.**

[![License](https://img.shields.io/github/license/quartztester/readme-authoring-skill)](LICENSE)

AI-generated READMEs drown readers in configuration tables, architecture notes, and 25-item feature walls. This skill produces the structure top projects actually ship: logo, one-sentence pitch, badges, screenshots, copy-paste install, with all depth behind links.

## Features

- One SKILL.md plus a fill-in template; works with any agent that loads SKILL.md files (Hermes Agent, Claude Code, Codex, and others)
- Structure proven across 21 starred repos (172 to 118k stars): 20/21 open with a logo, median length 126 lines, install sections around 20 words plus links
- Genre split from the awesome-readme corpus (30 curated examples, 102 curator notes): apps stay landing pages, libraries and CLIs are usage docs — usage snippet in the first screen, one example per capability, `\u003cdetails\u003e` disclosures for secondary depth (24/30)
- Depth rule: sections up to ~300 words stay inline, 300-500 get tightened first, and only 500+ (or 15+ table rows) moves out — never a docs/ folder for one slightly-over section; nothing is deleted without a linked home
- Writing rules that kill AI-isms ("This repository contains…", "blazing-fast", "seamless") and phrase features as benefits
- Verification checklist: badges checked against real workflow filenames, image paths must exist, screenshots sanitized
- Social-proof ladder with sample frequencies (website 17/21, chat 12/21, sponsors 8/21, contributors 4/21); include only what's true

## Install

Copy `SKILL.md` and `templates/` into your agent's skills directory:

```text
Claude Code:          .claude/skills/readme-authoring/  (per repo)  or  ~/.claude/skills/  (global)
Hermes Agent:         ~/.hermes/skills/software-development/readme-authoring/
Any SKILL.md loader:  readme-authoring/SKILL.md
```

Then ask your agent to "write a README for this repo" or "rewrite this README with the readme-authoring skill".

## What's here

| Path | What it is |
|---|---|
| `SKILL.md` | The skill |
| `templates/README-template.md` | Fill-in README skeleton |
| `references/awesome-readme.md` | Full awesome-readme corpus analysis: two-species table, curator-note frequencies, named patterns (details blocks, dark-mode logos, quick-links nav, known-issues callouts, badge row discipline, vhs GIFs), standard-readme section order, article summaries |
| `references/demo-rewrite.md` | Procedure for rewriting a README you don't own: asset mining, badge truth, upstream anchors, asset accounting |
| `scripts/link_check.sh` | Link checker: extracts every URL outside code fences and reports HTTP status |
| `demo/sveltia-cms-auth-README.md` | Sample: the sveltia/sveltia-cms-auth README rewritten with the skill, 135 to 68 lines, every fact kept or linked |
| `demo/openrazer-README.md` | Sample: openrazer/openrazer's README rewritten with the skill, 358 to 121 lines, every project asset embedded and link-verified (logo, banner, 13 distro icons, frontend icons) |
| `demo/openrazer-original-README.md` | The upstream OpenRazer README, for side-by-side comparison |
| `demo/discrub-README.md` | Sample: pratherbytecraft/discrub's README rewritten with the skill, 628 to 163 lines, all 31 screenshots in a captioned gallery |
| `demo/discrub-original-README.md` | The upstream Discrub README, for side-by-side comparison |
| `demo/remark42-README.md` | Sample: umputun/remark42's README rebuilt with the skill, 49 to 110 lines; the sparse direction: screenshot uncollapsed to hero, install and license sections added, 22-bullet feature wall compressed to 8 |
| `demo/remark42-original-README.md` | The upstream Remark42 README, for side-by-side comparison |
| `demo/wytui-README.md` | Sample: willuhmjs/wytui's README polished with the skill, 131 to 107 lines; logo and badge row added to an already-solid README, env table trimmed, TODO comments where the repo has no screenshots |
| `demo/wytui-original-README.md` | The upstream wytui README, for side-by-side comparison |
| `demo/linknexus-README.md` | Sample: willuhmjs/linknexus's README expanded with the skill, 72 to 107 lines; the build-out direction: all 10 portfolio screenshots surfaced as hero plus captioned galleries, license badge and section and Star History added, logo marked TODO |
| `demo/linknexus-original-README.md` | The upstream LinkNexus README, for side-by-side comparison |
| `demo/relaypoint-README.md` | Sample: willuhmjs/relaypoint's README tightened with the skill, 205 to 98 lines; the og-image promoted to banner, the 16-row config table trimmed to 10 with .env.example as the linked home, contributor sections compressed, Star History deferred per the zero-star rule |
| `demo/relaypoint-original-README.md` | The upstream RelayPoint README, for side-by-side comparison |
| `research/awesome-analysis.json` | Structural stats for the 30 fetched awesome-readme examples plus keyword frequencies over the 102 curator notes |
| `research/awesome-readme-list.md` | The awesome-readme list as fetched 2026-12-04 |
| `research/awesome-readmes/` | The 30 fetched example READMEs; content belongs to the respective projects |
| `research/analysis.json` | Structural analysis of all 21 repos: banners, badges, screenshots, install sizes, heading outlines, aggregate stats |
| `research/meta.json` | Repo metadata for the sample (stars, language, license) |
| `research/original-prompt.md` | The raw prompt that started this project, kept verbatim |
| `research/readmes/` | The 21 fetched READMEs the analysis is based on; content belongs to the respective projects |

## License

[AGPL-3.0](LICENSE). The fetched READMEs under `research/readmes/` remain with their respective projects under their original licenses. The rewrites under `demo/` are demonstration derivatives of the respective upstream READMEs, kept with attribution under their upstream terms (OpenRazer: GPL-2.0-or-later; wytui, Remark42, LinkNexus and RelayPoint: MIT).
