<!-- Upstream: https://github.com/willuhmjs/relaypoint — MIT licensed. Assets:
     static/favicon.svg + static/screenshots/dashboard.png (hero; only screenshot
     upstream; privacy-scanned: seeded demo user "Alex Rivera <alex@example.com>",
     fixture data, no real PII). og-image.png excluded (duplicates hero). No invented
     paths; every URL HTTP 200 at write time (2026-12-03); external figures read live
     that day from their linked pages. v1.1: Law-6 pitch. v1.2: density budget —
     alternatives table + mechanism story added; config detail and two cut FAQ items
     stay reachable (.env.example upstream; moved-FAQ marker at file end). -->

<div align="center">

<img src="./static/favicon.svg" alt="RelayPoint logo" width="96"/>

# RelayPoint

**Self-hosted signage for the screens you already own — no per-screen fees.**

[![CI](https://github.com/willuhmjs/relaypoint/actions/workflows/ci.yml/badge.svg)](https://github.com/willuhmjs/relaypoint/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/github/license/willuhmjs/relaypoint)](./LICENSE)
[![Node.js](https://img.shields.io/badge/node-%E2%89%A522-brightgreen)](https://nodejs.org)

</div>

![RelayPoint dashboard showing display groups with live slide previews](./static/screenshots/dashboard.png)
*The dashboard: display groups, live slide previews, and broadcast controls.*
<!-- CAPTURE RECIPE for maintainer — the one GIF that would carry this page: 6 s,
     two panes at 1080p; left = dashboard, clicking publish on a playlist; right = a
     /view/<id> kiosk window flipping to the new slide the same instant. Record with
     obs or vhs after `docker compose up -d` + `npm run dev`; export 960w @ 6 fps mp4.
     TODO: embed the GIF at this marker once captured — no path before the file exists. -->

[Features](#features) · [The alternatives](#the-alternatives) · [How a slide gets on the wall](#how-a-slide-gets-on-the-wall) · [Quickstart](#quickstart) · [Configuration](#configuration) · [Deployment](#deployment) · [FAQ](#faq) · [Contributing](./CONTRIBUTING.md)

Hosted signage bills the meter: every screen, every month, forever. RelayPoint's dashboard runs on your server; any browser — phone, tablet, TV — becomes a display flipping slides on one shared timeline.

Your server. Your screens. Your slides.
## Features

- **Broadcast** — publish a playlist; every screen updates within seconds.
- **PowerPoint in** — slides on the wall, original kept downloadable.
- **Playlists** — per-slide durations and transitions, group-wide.
- **Groups and teams** — role-based access for multi-user installs.
- **Your auth** — existing SSO, or built-in login on a fresh install.
- **One compose file** — app, database, storage, converter on your server.
## The alternatives

Yodeck and ScreenCloud win one thing outright: no server of yours to babysit. Anthias is free and self-hosted too — its ✅ are real.

| | RelayPoint | Yodeck | ScreenCloud | Anthias |
| --- | --- | --- | --- | --- |
| **Price** | Free; no screen fees | Metered per screen | Metered per screen | Free; no screen fees |
| **Content lives where** | Your S3 bucket | Their cloud | Their cloud | Device disk |
| **Runs on your hardware** | ✅ Any browser | ✅ Pi, Windows, Android, TV | ◑ Vetted devices only | ✅ Pi or x86 PC |
| **Offline** | ✅ Last state, cached | ✅ Up to 35 days | ◑ Most content cached | ✅ LAN-only by design |
Priced alternatives: Yodeck Basic €8, ScreenCloud Core $20 per screen/month, billed annually ([Yodeck pricing](https://www.yodeck.com/pricing/), [ScreenCloud pricing](https://screencloud.com/pricing)), checked 2026-12-03.
Cells' sources: [Yodeck players](https://www.yodeck.com/digital-signage-players/) and [feature list](https://www.yodeck.com/pricing/); ScreenCloud [device rules](https://help.screencloud.com/en/articles/10115438-which-devices-and-operating-systems-can-i-use-with-screencloud-and-what-are-the-minimum-requirements), [no Pi/Roku/Apple TV](https://help.screencloud.com/en/articles/10115414-devices-and-operating-systems-that-are-not-supported-by-or-recommended-with-screencloud), [offline](https://help.screencloud.com/en/articles/10121054-offline-support-playing-without-an-internet-connection-using-screencloud); Anthias [site](https://anthias.screenly.io/) and [FAQ](https://anthias.screenly.io/faq/) — all checked 2026-12-03.
## How a slide gets on the wall

1. You publish a playlist; the server stores it with a shared timeline base timestamp.
2. The change is broadcast over open WebSockets to every display in the group.
3. Clients that stop sending heartbeats are evicted from the group.
4. Each screen computes the current slide from the shared timestamp — clocks, not messages, are the source of truth.
5. The `/view/<id>` kiosk page renders it in any browser; media is served from the Service Worker cache.
6. On a dropped link, the client shows the last published state, retries with exponential backoff, and resyncs from the timestamp.
## Quickstart

There is no hosted demo — which suits the pitch: the only server in this story is yours. Docker Compose is the fastest way to try RelayPoint, starting Postgres, MinIO (S3), and Gotenberg alongside the app.
### Prerequisites

- Node.js v22+ (dev scripts, including the admin promotion tool)
- Docker with the Compose plugin
### 1. Configure the environment

```sh
cp .env.example .env
```

Open `.env` and set at least:

| Variable | Purpose |
| --- | --- |
| `POSTGRES_PASSWORD` | Password for the Postgres container |
| `S3_ACCESS_KEY` / `S3_SECRET_KEY` | MinIO credentials (any non-empty values for local use) |
| `AUTH_SECRET` | Auth.js secret — generate with `openssl rand -base64 32` |
For a local login without an OAuth provider, nothing extra is needed: when no `AUTH_PROVIDERS` are configured, the email/password form enables itself. The **first** account you create becomes the admin; further signups stay closed until you set `AUTH_LOCAL_ALLOW_SIGNUP="true"`.
### 2. Start everything

```sh
docker compose up -d
```

Migrations run automatically on boot. Open [http://localhost:3000](http://localhost:3000) — the login page confirms the stack is up; create the first account there to get the admin role.
### 3. Promote an existing user later (optional)

```sh
npx tsx scripts/promote-admin.ts
```
## Configuration

Three variables are required — `POSTGRES_PASSWORD`, `S3_ACCESS_KEY`/`S3_SECRET_KEY`, `AUTH_SECRET` — walked through in Quickstart step 1. The rest, annotated: [`.env.example`](./.env.example).
## Deployment

The [`Dockerfile`](./Dockerfile) builds a production image running a custom Node server (SvelteKit + the WebSocket layer). Run it behind a TLS-terminating reverse proxy and point `ORIGIN`/`APP_URL` at the public URL.
> [!NOTE]
> By design, the bucket policy in [`public-policy.json`](./public-policy.json) grants public read to display content — display clients fetch slides without credentials. Keep anything you don't want world-readable out of the content bucket.
## FAQ

<details>
<summary>FAQ — displays, storage, sync</summary>

**Do displays need accounts or logins?**
No — each opens the public kiosk URL (`/view/<id>`) in any browser and keeps itself in sync.

**Where does my content live?**
On your own S3-compatible bucket (MinIO ships in the compose stack). No third parties.

**How do screens stay in sync, and offline?**
Slides ride a shared timeline broadcast over WebSockets; offline screens keep the last published state and resync on return.

</details>

## Contributing

PRs welcome — read [CONTRIBUTING.md](./CONTRIBUTING.md) before opening one; for security issues, see [SECURITY.md](./SECURITY.md); planned work (not yet shipped) lives in [ROADMAP.md](./ROADMAP.md). The e2e suite needs reachable Postgres and S3 (see [`.github/workflows/ci.yml`](./.github/workflows/ci.yml)); where `npx playwright install` can't download a browser, point `PLAYWRIGHT_EXECUTABLE_PATH` at an existing Chromium binary.

<details>
<summary>Running RelayPoint from source: dev setup and checks</summary>

```sh
npm install
cp .env.example .env          # then edit as in the Quickstart
docker compose up -d postgres s3 gotenberg
npx prisma migrate dev
npm run dev
```

```sh
npm run check   # type checking
npm run lint    # ESLint + Prettier
npm run test    # Playwright e2e (seeds its own user/display/session)
```

</details>

## Acknowledgements

Built on SvelteKit (Svelte 5), TypeScript, Prisma, PostgreSQL, Tailwind CSS + shadcn-svelte, Auth.js, and `ws`; PowerPoint conversion via Gotenberg + Poppler; storage on any S3-compatible bucket; tested with Playwright.
## License

Distributed under the [MIT License](./LICENSE).
<!-- MOVED OUT — cut FAQ items, link a docs home when one exists -->
**Does it work on flaky networks?**
Clients reconnect with exponential backoff, cache slides in the Service Worker, and show the last published state while offline.

**Can I use it without an identity provider?**
Yes. With no OAuth/OIDC configured, a local email/password login is enabled automatically; the first account becomes the admin and self-signup stays closed unless you opt in.
