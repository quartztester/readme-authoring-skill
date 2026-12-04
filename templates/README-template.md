<!-- README template for the readme-authoring skill.
     Copy, fill in, delete unused parts and these comments.
     Budget: one-sentence pitch, max 6 badges, 5-10 feature bullets,
     copy-paste install, under 200 lines total. -->

<div align="center">

  <!-- TODO: add logo at docs/logo.png, or use an existing image from the repo.
       Dark-mode-aware variant (PostHog pattern) if the logo needs a light version on dark:
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo-dark.svg">
    <img src="docs/logo.png" alt="APP logo" width="200">
  </picture> -->
  <img src="docs/logo.png" alt="APP logo" width="200"/>

  # APP NAME

  **One-sentence pitch: what it does and who it's for.**

  <!-- Badges: max 6, all true. The CI badge must use the real workflow filename. -->
  [![CI](https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/ci.yml)
  [![License](https://img.shields.io/github/license/OWNER/REPO)](LICENSE)
  [![Release](https://img.shields.io/github/v/release/OWNER/REPO)](https://github.com/OWNER/REPO/releases/latest)
  [![Downloads](https://img.shields.io/github/downloads/OWNER/REPO/total)](https://github.com/OWNER/REPO/releases)
  [![Chat](https://img.shields.io/discord/SERVERID)](https://discord.gg/INVITE)

  <!-- Quick links: only ones that exist -->
  [Website](https://example.com) • [Docs](https://example.com/docs) • [Chat](https://example.com/chat)

</div>

<!-- Hero: the app doing its main job. A short GIF beats a static image.
     CLI tools: script the GIF with `vhs` so it regenerates when the tool changes. -->
![APP in use](docs/screenshot-main.png)
*Caption: one line about what's happening.*

<!-- Known gotcha every user hits (system dependency, unstable paths, unsigned
binary)? GitHub alert callout at the step where it bites, not a bold-text note:
> [!WARNING]
> Brief one-line warning; details linked or in a <details> block below.
Version wall on a major release: name the legacy branch in the same callout
("v3 needs host >= 1.6; older hosts: see the legacy-1.5 branch").
-->

## Features

- Benefit-phrased, one line each
- Works on Windows, macOS and Linux
- (5-10 bullets max; house shape: verb + **bold object**, or
  **Bold name** - benefit clause; link each bullet to its docs section)

<!-- Positioning, when competitors exist: generous-then-gap ("X is excellent
at A, but...") or a "Not for you if..." disqualifier — the honest ❌ sells the
✅ rows of any comparison table. -->

## Quick start

### Using it

Grab the latest release for your OS from the [releases page](https://github.com/OWNER/REPO/releases/latest):

<!-- Pin download rows to /releases/latest/download/FILE so links never rot
     (sniffnet); add "Only download from these two places" for binaries; if
     the binary is unsigned, pre-empt SmartScreen under the buttons:
     > [!TIP] SmartScreen warning? Click More info, then Run anyway.
     Store apps: App Store / Play badges as the primary CTA instead. -->

- **Windows**: `APP-Setup-x64.exe` (or `winget install APP`)
- **macOS**: `APP.dmg` (or `brew install --cask app`)
- **Linux**: Flatpak, `.deb` or `.AppImage`

### Running it yourself

```bash
docker run -d --name app -p 8080:8080 ghcr.io/owner/app

# Trivial OS differences go in ONE commented block, not duplicated sections:
# macOS and Linux, Homebrew
# brew install owner/app
# OR for Windows users
# winget install owner.app
```

Verify it works — every install path ends in the same check, or show the
expected success output verbatim (sniffnet/ogma/voltagent pattern):

```bash
app --version
```

Build from source and full configuration: see the [documentation](https://example.com/docs).
The depth-link device for every other topic: ≤1 paragraph inline, then
"→ See [docs](https://example.com/docs) for more details." (release-it).

<!-- Library/CLI instead of an app: usage code is the demo. Snippet goes between
Features and Quick start, linted like code. Caption + ONE command per teaching
block (httpie); expected output as a trailing comment; config edits as ```diff
fences with +/- lines (size-limit); dual ESM+CommonJS (or ObjC+Swift) variants
where ecosystems fork:
```bash
npm install app   # or pip install app
```
```js
import { app } from 'app';
app.run(); // => Hello from APP
```
-->

<!-- Secondary depth with nowhere to link (FAQ, alt install options, long tables):
<details>
<summary>More install options (npm, pnpm, yarn, from source)</summary>

Content here, never install or usage basics. Write the summary informative
while collapsed; never hide H2 headings inside.

</details>
-->

<!-- Optional, only if the docs expose those endpoints (PostHog/slate pattern):
<details>
<summary>Using APP with AI agents</summary>

MCP server: `npx @owner/app-mcp` · machine-readable docs: /llms.txt

</details>
-->

## Documentation

Configuration, deployment and troubleshooting live in the [documentation](https://example.com/docs).

## Community

- [Issue tracker](https://github.com/OWNER/REPO/issues)
- [Chat](https://example.com/chat)

<!-- Optional, established projects only:
## Contributors

[![Contributors](https://contrib.rocks/image?repo=OWNER/REPO)](https://github.com/OWNER/REPO/graphs/contributors)

## Sponsors

[OpenCollective backers and sponsors images, or a GitHub Sponsors link]
-->

## Contributing

PRs welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first.

## License

[MIT](LICENSE)

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=OWNER/REPO&type=Date)](https://star-history.com/#OWNER/REPO&Date)
