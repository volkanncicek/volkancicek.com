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
├── docs/               # How the site is hosted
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
Summary: One or two sentences for the post list and link previews.

Your content here...
```

A Turkish post also carries `Lang: tr`. `STANDARDS.md` has the rest of the rules for posts and images.

### Pages

Create a new `.md` file in `content/pages/`:

```markdown
Title: Page Title
Slug: page-slug

Your content here...
```

## Deployment

Every change reaches `main` through a pull request, which gets its checks from GitHub Actions and a preview from Cloudflare Pages; merging it deploys the site. `CONTRIBUTING.md` lists the checks, and `docs/infrastructure.md` covers the domain, DNS, hosting, security headers and analytics.

## License

Content © Volkan Çiçek, all rights reserved. The theme, the plugins and the rest of the code are under the MIT License; `LICENSE` draws the line between the two.
