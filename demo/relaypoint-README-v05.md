<!-- Demo rewrite of the README for https://github.com/willuhmjs/relaypoint (MIT license).
     Assets used: static/og-image.png (brand banner) and static/screenshots/dashboard.png
     (hero screenshot) — the only presentation assets in the repo; both returned 200 on
     raw.githubusercontent.com/main at write time. Excluded: static/favicon.svg — a
     generic Bootstrap "bi-cast" UI icon (app-internal media, not a README asset).
     All absolute URLs were link-checked at write time; relative paths exist on upstream main. -->

<div align="center">

<img src="./static/og-image.png" alt="RelayPoint banner: tagline 'Open-source digital signage, managed from anywhere', with one display broadcasting to Lobby TV and Room 4B" width="400"/>

# RelayPoint

**Open-source digital signage, managed from anywhere.**

[![CI](https://github.com/willuhmjs/relaypoint/actions/workflows/ci.yml/badge.svg)](https://github.com/willuhmjs/relaypoint/actions/workflows/ci.yml)
[![License](https://img.shields.io/github/license/willuhmjs/relaypoint)](./LICENSE)
[![Node](https://img.shields.io/badge/node-%E2%89%A522-brightgreen)](https://nodejs.org)

[Features](#features) · [Quick start](#quick-start) · [Configuration](#configuration) · [FAQ](#faq) · [Contributing](#contributing)

</div>

![The RelayPoint dashboard](./static/screenshots/dashboard.png)
*The dashboard: content, playlists and connected displays in one view.*

RelayPoint is a self-hosted digital signage platform. A single dashboard lets you upload images, videos, HTML, and PowerPoint decks, arrange them into playlists with transitions, and push them to any number of displays — phones, tablets, browsers, or Android TV boxes — which stay in sync over WebSockets.

## Features

- **Broadcast in real time** — slides, playlists, and settings reach every connected display instantly over WebSockets.
- **Drop in a PowerPoint file** — decks convert to slide images via Gotenberg + Poppler, with the original kept for download.
- **Build playlists** — order slides, set per-slide durations and transition effects, and broadcast a whole group at once.
- **Organize screens and people** — display groups, multi-user teams, and role-based access.
- **Bring your own auth** — plug in any OAuth/OIDC provider (Google, GitHub, Keycloak, custom SSO) through environment variables alone.
- **Log in with no identity provider** — email/password login enables itself automatically when none is configured, so a fresh install is usable out of the box.
- **Keep running on flaky networks** — clients reconnect with exponential backoff and cache slides in a Service Worker, showing the last published state while offline.

Not for you if you want a sign-up-and-go hosted service: RelayPoint runs only on infrastructure you control, and display clients fetch slide images from a public-read bucket by design, so content on that bucket is retrievable without credentials.

## Quick start

The default path is Docker Compose, which starts the app alongside Postgres, MinIO (S3), and Gotenberg.

Prerequisites: Node.js v22+ and Docker with the Compose plugin.

### 1. Configure the environment

```sh
cp .env.example .env
```

Open `.env` and set at least:

| Variable                          | Purpose                                                  |
| --------------------------------- | -------------------------------------------------------- |
| `POSTGRES_PASSWORD`               | Password for the Postgres container                      |
| `S3_ACCESS_KEY` / `S3_SECRET_KEY` | MinIO credentials (any non-empty values for local use)   |
| `AUTH_SECRET`                     | Auth.js secret — generate with `openssl rand -base64 32` |

No OAuth provider is needed for a local start: with no `AUTH_PROVIDERS` configured, the email/password login form enables itself automatically.

### 2. Start everything

```sh
docker compose up -d
```

Migrations run automatically on boot. Running it should give you a working dashboard: open [http://localhost:3000](http://localhost:3000) and you should see RelayPoint's login page. The **first** account created (or, with SSO, the first user to sign in) is automatically granted the admin role; further local signups stay closed until you set `AUTH_LOCAL_ALLOW_SIGNUP="true"`.

To promote an existing user to admin later:

```sh
npx tsx scripts/promote-admin.ts
```

## Configuration

Everything is environment-driven: public origin (`ORIGIN`/`APP_URL`), `DATABASE_URL`, Auth.js (`AUTH_SECRET`, `AUTH_PROVIDERS`, per-provider `AUTH_<PROVIDER>_ID`/`_SECRET`/`_ISSUER`, `AUTH_CUSTOM_OIDC_*` for providers outside the Auth.js catalog, `AUTH_LOCAL_ENABLED`, `AUTH_LOCAL_ALLOW_SIGNUP`, `AUTH_ADMIN_GROUP`, `PUBLIC_AUTH_PROVIDER_<ID>_LABEL`), storage (`PUBLIC_S3_ENDPOINT`/`_BUCKET_NAME`/`_REGION`, `S3_ACCESS_KEY`/`S3_SECRET_KEY`), conversion (`GOTENBERG_URL`), uploads (`MAX_UPLOAD_BYTES_MB`/`BODY_SIZE_LIMIT`), and UI branding (`PUBLIC_ORGANIZATION_NAME`). → See [`.env.example`](./.env.example) for the full annotated list.

> [!NOTE]
> The upload cap lives in two places — `MAX_UPLOAD_BYTES_MB` (app-level) and `BODY_SIZE_LIMIT` (HTTP layer). Keep both in sync or uploads fail at the layer you didn't set.

## Testing

```sh
npm run check   # type checking
npm run lint    # ESLint + Prettier
npm run test    # Playwright e2e (seeds its own user/display/session)
```

The e2e suite needs a reachable Postgres and S3 endpoint — see the `DATABASE_URL` / `S3_*` env vars in [`.github/workflows/ci.yml`](./.github/workflows/ci.yml).

> [!NOTE]
> On machines where `npx playwright install` can't download a browser, point `PLAYWRIGHT_EXECUTABLE_PATH` at an existing Chromium binary.

## Deployment

The [`Dockerfile`](./Dockerfile) builds a production image running a custom Node server (SvelteKit + the WebSocket layer). Run it behind a TLS-terminating reverse proxy and point `ORIGIN`/`APP_URL` at the public URL.

> [!WARNING]
> The bucket policy in [`public-policy.json`](./public-policy.json) grants public read to display content by design — display clients fetch slides without credentials. Don't put anything in the bucket you wouldn't publish.

<details>
<summary>Repository layout and tech stack</summary>

```
src/
  lib/
    components/   Svelte components (ui/ = shadcn-svelte primitives)
    server/       Server-side logic: auth, S3, WebSockets, Prisma
    stores/       Client-side state
  routes/         SvelteKit routes (dashboard, display client, API)
prisma/           Database schema and migrations
e2e/              Playwright end-to-end tests
scripts/          Operational CLI (promote-admin)
```

Built with SvelteKit (Svelte 5) · TypeScript · Prisma · PostgreSQL · Tailwind CSS + shadcn-svelte · Auth.js · WebSockets (`ws`) · S3-compatible object storage · Playwright.

</details>

## FAQ

**Do displays need accounts or logins?**
No. Each display opens a public kiosk URL (`/view/<id>`) in any browser — Chrome in kiosk mode, a tablet browser, or an Android TV WebView — receives its playlist from the display API, and keeps itself in sync.

**Where does my content live?**
Entirely on your own S3-compatible bucket (MinIO is included in the compose stack). Nothing is proxied through third parties.

**How do screens stay in sync?**
Every slide change broadcasts over a WebSocket, but the carousel itself is computed from a shared timeline base timestamp — clocks, not messages, are the source of truth. Reconnecting clients resync instantly.

**Can I use it without an identity provider?**
Yes. With no OAuth/OIDC configured, a local email/password login is enabled automatically; the first account becomes the admin and self-signup stays closed unless you opt in.

## Community

- [Issue tracker](https://github.com/willuhmjs/relaypoint/issues) — bugs and feature requests.

## Contributing

Read [CONTRIBUTING.md](./CONTRIBUTING.md) before opening a pull request; it covers the full local development workflow (bring up the Postgres/MinIO/Gotenberg services, run migrations, start the dev server). Security issues: [SECURITY.md](./SECURITY.md). Planned work: [ROADMAP.md](./ROADMAP.md).

## License

Distributed under the [MIT License](./LICENSE).
