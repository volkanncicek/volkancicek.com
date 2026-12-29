# AGENTS.md

## Project overview

Personal portfolio and blog built with **Pelican** (Python static site generator). Content is written in Markdown; the theme lives under `theme/`. Deployment is covered under [Deployment](#deployment).

This file describes how the site is built. `STANDARDS.md` describes the conventions it is held to: theme layer rules (no inline scripts or styles, pinned third-party scripts), content and image rules (frontmatter, transform classes, alt text, language), and the `PROJECTS` schema — read it before editing templates, plugins, `content/extra/_headers` or `PROJECTS`.

## Setup

```bash
uv sync
```

## Dev commands

```bash
# Development server with live reload (http://localhost:8000)
uv run pelican --listen --autoreload

# Build for development
uv run pelican content

# Build for production
uv run pelican content -s publishconf.py
```

## Architecture

### Config split

- `pelicanconf.py` — dev config (`SITEURL = ""`, `RELATIVE_URLS = True`, feeds disabled)
- `publishconf.py` — production config (imports pelicanconf, overrides `SITEURL`, enables Atom feeds)

Production builds use `publishconf.py`, not `pelicanconf.py`: building production with the dev config breaks Atom feeds and absolute links. Always check which config a command targets before running it.

### Content

- `content/posts/*.md` — blog articles; required frontmatter: `Title`, `Date`, `Category`, `Tags`, `Slug`, and `Lang: tr` on a Turkish post. Frontmatter and image conventions are in `STANDARDS.md`; the one that bites hardest is a missing `Slug`, which makes Pelican derive one from a Turkish title so the URL pattern breaks on non-ASCII characters
- `content/pages/*.md` — static pages
- `content/extra/` — files copied verbatim to site root (CV, robots.txt, favicons, `_headers`); anything dropped there becomes a top-level URL, so be careful with filenames
- `content/images/<slug>/` — source images, committed at full resolution; `image_process` derives the served variants
- URL pattern: posts are linked as `blog/{slug}` (`ARTICLE_URL`) and written to `blog/{slug}.html` (`ARTICLE_SAVE_AS`)

### Theme (`theme/`)

- `templates/base.html` — master layout; all templates extend it
- `templates/partials/` — `head.html`, `nav.html`, `footer.html`, `analytics.html`
- `templates/index.html` — homepage; driven by `INTRO_TEXT`, `PROJECTS`, `SOCIAL` in config
- `templates/projects.html` — projects page; data comes entirely from the `PROJECTS` tuple in `pelicanconf.py`. There is no `content/pages/projects.md`: to add a project, edit the tuple, not a Markdown file. The entry schema is in `STANDARDS.md`
- `static/css/` — stylesheets with dark mode support
- `static/js/` — behaviour; the theme ships no inline scripts

A CSP mistake fails silently. `content/extra/_headers` sets a `script-src` allowlist, so an inline script or a new off-site origin produces no build error and no visible failure — it only appears in the browser console, on the page that broke. Verify in a browser with the real headers applied before pushing. Rules in `STANDARDS.md`.

### Plugins

- `sitemap` — third-party; configured under `SITEMAP` in `pelicanconf.py`
- `neighbors` / `series` — third-party; prev/next links, and grouping posts into a series
- `image_process` — third-party; configured under `IMAGE_PROCESS` and `IMAGE_PROCESS_METADATA`
- `plugins.llms` — custom plugin at `plugins/llms/llms.py`; generates `llms.txt` for LLM crawlers
- `plugins.merlican` — custom plugin at `plugins/merlican/`; converts `mermaid` code fences and injects the pinned mermaid bundle into pages that contain one

`plugins/llms/` and `plugins/merlican/` are **local** custom plugins. Do not look for them on PyPI; if they break, fix them in-tree.

#### Plugin decisions

The active plugin list is `PLUGINS` in `pelicanconf.py` — read it for what is installed. What follows are the durable defer/skip decisions, which are not derivable from that list (last verified 2026-08-03). Undecided plugins are backlog and live in `BACKLOG.md`.

- **`pelican-seo` — skip, do not install.** `theme/templates/partials/head.html` already hand-rolls canonical, `og:*`, twitter card and JSON-LD. The plugin would duplicate those tags and conflict. If asked to add SEO automation, push back and point at the existing manual implementation; only revisit if `head.html`'s SEO drifts out of date.

## Code style

- Jinja2 templates for HTML; follow existing indentation and partial-include patterns
- CSS uses custom properties for theming; dark mode via `prefers-color-scheme`
- Python config files use double quotes and trailing commas in multi-line tuples/lists/dicts
- No JavaScript framework — vanilla JS only if needed

## Deployment

`main` takes changes only through a squash-merged pull request, and Cloudflare Pages builds each merge with output directory `output`; the build settings are in `docs/infrastructure.md`. The checks to run first are in `CONTRIBUTING.md`. Never commit `output/`: it is the build artifact and is git-ignored.
