# volkancicek.com

Personal website and blog built with [Pelican](https://getpelican.com/).

## Quick Start

### Prerequisites

- Python at the version in `.python-version`, which uv and the Cloudflare Pages build both read, so local and production builds run the same interpreter
- [uv](https://docs.astral.sh/uv/) package manager

### Setup

```bash
# Create the virtual environment and install the locked dependencies
uv sync
```

### Development

```bash
# Start development server with live reload
uv run pelican --listen --autoreload
```

The site will be available at `http://localhost:8000`.

### Build

```bash
# Build the site
uv run pelican content

# Build for production
uv run pelican content -s publishconf.py
```

## Project Structure

```text
volkancicek.com/
├── content/
│   ├── extra/          # Copied verbatim to site root (robots.txt, cv.pdf, favicons, _headers)
│   ├── images/         # Source images, full resolution; variants are generated at build
│   ├── pages/          # Static pages (about.md)
│   └── posts/          # Blog posts (*.md)
├── plugins/
│   ├── llms/           # LLMs.txt generator plugin
│   └── merlican/       # Mermaid diagram rendering
├── theme/
│   ├── static/css/     # Stylesheets (with dark mode support)
│   ├── static/js/      # Behaviour; the theme ships no inline scripts
│   └── templates/
│       ├── partials/   # Reusable template parts (head, nav, footer)
│       └── *.html      # Page templates
├── output/             # Generated site (git ignored)
├── pelicanconf.py      # Development config
├── publishconf.py      # Production config
├── pyproject.toml      # Dependencies and tool settings
└── uv.lock             # The exact versions every build installs
```

## Writing Content

### Blog Posts

Create a new `.md` file in `content/posts/`:

```markdown
Title: My Post Title
Date: 2026-01-27 10:00
Category: Blog
Tags: tag1, tag2
Slug: my-post-title

Your content here...
```

### Pages

Create a new `.md` file in `content/pages/`:

```markdown
Title: Page Title
Slug: page-slug

Your content here...
```

## Infrastructure

> Live infra reference. Future contributors and agents should work from this, not guesswork.

### Domain & DNS

- **Domain:** `volkancicek.com` (apex). All traffic canonicalised to apex.
- **DNS provider:** Cloudflare (zone uses Cloudflare nameservers `cameron.ns.cloudflare.com`, `teagan.ns.cloudflare.com`).
- **Registrar:** Cloudflare Registrar (transferred from IHS Telekom in August 2026). Transfer lock is on. Cloudflare Registrar requires the domain to stay on Cloudflare nameservers.
- **DNSSEC:** enabled. Cloudflare Registrar publishes the DS record to the registry itself by reading the zone's `CDS`/`CDNSKEY` records, so the DS is never entered by hand.

  > **Turn DNSSEC off before changing nameservers or transferring the domain away.** If the DS record at the registry stops matching the zone's keys, the domain becomes unresolvable for every validating resolver. On `.com` the registry fixes the DS record's TTL at 24 hours, so that mistake is slow to undo.

- **CAA:** the zone permits only the certificate authorities Cloudflare uses. Cloudflare injects its own CAA records on top of whatever the zone declares, and those injected records are invisible in the dashboard.

  > Querying CAA needs care: the answer exceeds 512 bytes, so a plain UDP query without EDNS comes back truncated and looks like "no records". Windows `nslookup` and `Resolve-DnsName` do not support the CAA type at all. Use `dnspython` with `payload=4096` or over TCP.

DNS records (Cloudflare → DNS → Records):

| Type | Name | Content | Proxy | Purpose |
| ------ | ------ | --------- | ------- | --------- |
| CNAME | `volkancicek.com` | `volkancicek.pages.dev` | Proxied | Apex → Cloudflare Pages origin |
| CNAME | `www` | `volkancicek.com` | Proxied | Caught by Redirect Rule → apex (see below) |
| TXT | `volkancicek.com` | `v=spf1 -all` | DNS only | SPF: no server is authorised to send mail from this domain |
| TXT | `_dmarc` | `v=DMARC1; p=reject;` | DNS only | DMARC: reject mail that claims to be from this domain |
| MX | `volkancicek.com` | `.` (priority `0`) | DNS only | Null MX per [RFC 7505](https://www.rfc-editor.org/rfc/rfc7505): this domain accepts no mail |
| TXT | `volkancicek.com` | `google-site-verification=...` | DNS only | Auto-added by Search Console via Cloudflare integration; **do not delete** |

This domain neither sends nor receives email; the owner uses `volkanciicek@gmail.com`. The three records above say that in the three ways a receiving server checks: SPF authorises no sender, DMARC rejects anything claiming to be from here, and the null MX declares that no host accepts mail. The null MX matters because a domain with *no* MX record at all makes some senders fall back to the A record, which here is a Cloudflare proxy IP.

The DMARC record deliberately carries no `rua`/`ruf` reporting addresses. It used to point at a `gmail.com` address, but [RFC 7489](https://www.rfc-editor.org/rfc/rfc7489#section-7.1) requires the receiving domain to publish a record authorising reports for a third-party domain, and Google does not, so those reports were never being delivered. If aggregate reports are wanted later, enable Cloudflare's DMARC Management instead, which collects them in-zone and avoids the authorisation problem.

### Hosting — Cloudflare Pages

- **Project name:** `volkancicek` (origin at `volkancicek.pages.dev`)
- **Connected repo:** [`volkanncicek/volkancicek.com`](https://github.com/volkanncicek/volkancicek.com) (branch: `main`)
- **Auto-deploy:** every push to `main` triggers a production build and every other branch a preview build, via Cloudflare Pages' GitHub integration. GitHub Actions only runs the checks.
- **Build settings:**

| Setting | Value |
| --------- | ------- |
| Build system version | `3` |
| Build command | `pip install uv && uv run --locked --no-dev pelican content -s publishconf.py --fatal warnings` |
| Build variable | `SKIP_DEPENDENCY_INSTALL` = `1` |
| Build output directory | `output` |
| Root directory | `/` |

Pages does not ship uv, so the build command installs it, and uv then installs exactly what `uv.lock` pins on the Python that `.python-version` names. `SKIP_DEPENDENCY_INSTALL` stops Pages from running an install of its own first. A failed build is not deployed, so the live site stays on the last good one.

### Zone settings that matter

Most of the zone runs on defaults. These are the ones that were changed deliberately or that must not drift:

| Setting | Value | Why |
| --- | --- | --- |
| SSL/TLS mode | `Full (strict)` | Validates the origin certificate rather than merely encrypting to it |
| Minimum TLS version | `1.2` | The default is 1.0; TLS 1.0 and 1.1 are deprecated |
| **Rocket Loader** | **Off** | Leave it off. It rewrites page scripts and injects an inline one, which `script-src 'self'` blocks — a silent breakage with no build error |
| HSTS (zone level) | Off | Deliberate: HSTS is issued by `content/extra/_headers`, which stays the single source for response headers |

### Edge rules (Cloudflare)

- **Redirect Rule — "WWW to root"**: any request matching hostname `www.volkancicek.com` returns `301` to `https://volkancicek.com/${path}`. Runs at edge before Pages, fully bypasses the origin so `www` never has to be configured as a Pages custom domain.

### Predecessor site (kept alive as a redirect)

- **Repo:** [`volkanncicek/volkanncicek.github.io`](https://github.com/volkanncicek/volkanncicek.github.io) (branch: `master`)
- **Hosting:** GitHub Pages (workflow `.github/workflows/static.yml`)
- **Behaviour:** `index.html` + `404.html` are tiny stubs that send all traffic to `https://volkancicek.com/` via `<meta http-equiv="refresh">`, JS `location.replace`, and `<link rel="canonical">`. Zero ongoing maintenance.
- **Why kept:** Preserves old links from CV / LinkedIn / search index without losing SEO equity.

### SEO & indexing

- **Google Search Console:** Domain property for `volkancicek.com`, verified via Cloudflare DNS integration (auto-added TXT). Sitemap submitted: `https://volkancicek.com/sitemap.xml`.
- **Bing Webmaster Tools:** Property imported from Search Console (no separate verification needed).
- **Sitemap:** generated by Pelican `sitemap` plugin (configured in `pelicanconf.py`). Auto-includes all posts, pages, tags, categories.
- **Optional config hooks** in `pelicanconf.py` (currently empty, available if Domain verification ever needs a fallback meta tag):
  - `GOOGLE_SITE_VERIFICATION`
  - `BING_SITE_VERIFICATION`

### Security headers

Response headers are declared in `content/extra/_headers`, which Pelican copies to the site root and Cloudflare Pages applies at the edge. That file is the single source of truth for them, so read it there rather than restating values here. It sets a Content-Security-Policy, HSTS, `X-Frame-Options`, `Permissions-Policy` and `Cross-Origin-Opener-Policy`.

Two things about the CSP are easy to trip over:

- **`script-src` is `'self'` plus a short allowlist, with no `'unsafe-inline'`.** The theme therefore ships no inline scripts; behaviour lives in `theme/static/js/`. Adding an inline script produces no build error, only a blocked script in the reader's browser.
- **Cloudflare injects its Web Analytics beacon at the edge,** so `static.cloudflareinsights.com` appears only on the deployed site and never in a local build. A clean local console does not prove a clean production one. After any CSP change, load the deployed URL and check the console.

### Third-party front-end assets

Off-site scripts are pinned to an exact version and guarded with a subresource integrity hash, so a compromised or simply changed upstream release cannot execute here.

- **Mermaid** is pinned in `plugins/merlican/merlican.py` (`MERMAID_VERSION` / `MERMAID_SRI`), loaded from jsDelivr and injected only into pages that actually contain a diagram. Upgrading means bumping the version **and** recomputing the hash; the command to do that is in the comment above those constants. A version bump without a matching hash silently stops the diagrams from rendering.
- **GoatCounter** (`gc.zgo.at`) is loaded from an explicit `https://` URL. It was protocol-relative once, which the CSP blocked on first deploy.

### Local development → production flow

1. Edit content / templates locally.
2. `uv run pelican --listen --autoreload` for live preview at `http://localhost:8000`.
3. Commit + push to `main`.
4. Cloudflare Pages auto-builds with the build command above and deploys.
5. Cache propagates globally in ~30–90 seconds.

## Analytics

Privacy-friendly, cookieless web analytics via [GoatCounter](https://www.goatcounter.com/). No cookies, no personal data, no GDPR banner needed.

- Dashboard: [volkancicek.goatcounter.com](https://volkancicek.goatcounter.com/) (private — owner login required)
- Configured in `pelicanconf.py` via `GOAT_COUNTER` and injected by `theme/templates/partials/analytics.html`.

## License

Content © Volkan Çiçek, all rights reserved. The theme, the plugins and the rest of the code are under the MIT License; `LICENSE` draws the line between the two.
