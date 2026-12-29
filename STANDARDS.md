# STANDARDS.md

Conventions this repository holds itself to. `AGENTS.md` describes how the site is built; this file describes what "correct" looks like inside it. When a rule here and the code disagree, the code is wrong.

Each rule exists because breaking it caused a real defect, and the defect is named so the rule can be retired if it stops applying.

---

## Theme layer

**No inline scripts, ever.** Every `<script>` the theme or a plugin emits carries a `src` pointing at `theme/js/<name>.js`. Behaviour goes in `theme/static/js/`, the same way styling goes in `theme/static/css/`.

*Why:* the Content-Security-Policy in `content/extra/_headers` sets `script-src 'self'`, with no `'unsafe-inline'` and no per-script hashes. An inline script is not blocked at build time, it is blocked in the reader's browser, silently, with no build error. Hashes were tried first and rejected: they turn any whitespace edit into a silent breakage.

**No inline `style` attributes or `<style>` blocks in templates.** All styling lives in `theme/static/css/style.css`, themed through the CSS custom properties defined at the top of that file. Dark mode comes from `prefers-color-scheme` only, with no JavaScript toggle.

*Why:* `style-src` still carries `'unsafe-inline'`, but only because mermaid injects styles as it renders. That exception belongs to mermaid, not to us, and it should be removable the day mermaid stops needing it.

**Third-party scripts are pinned and integrity-checked.** Any `<script>` pointing off-site names an exact version and carries an `integrity` hash plus `crossorigin="anonymous"`. The version and hash live next to each other with the command to regenerate them, as in `plugins/merlican/merlican.py`.

*Why:* an unpinned CDN URL executes whatever upstream publishes next, including a compromised release. Pinning without SRI is only half the fix, since the CDN itself can serve something else.

**Every off-site origin appears in the CSP.** Adding a script, font, image host or XHR target means adding its origin to the matching directive in `content/extra/_headers`, which lists the current set.

*Why the local build is not enough:* Cloudflare injects its Web Analytics beacon at the edge, so that origin exists only on the deployed site. A clean local run does not prove a clean production console. Load the deployed URL after the first deploy that changes the CSP.

**Links go through the URL form that returns 200 directly.** Internal links, canonical tags and sitemap entries use the extensionless form, never `*.html`, because Cloudflare Pages answers `*.html` with a 308.

---

## Content and images

**Post frontmatter carries `Title`, `Date`, `Category`, `Tags`, `Slug`, `Summary`.** `Slug` is mandatory and ASCII: without it Pelican derives one from a Turkish title and the URL pattern breaks. A Turkish post also carries `Lang: tr`, because the site itself is declared English and the page would otherwise tell browsers and search engines the wrong language. `Summary` stays within 160 characters, where the meta description is cut, and carries the words a reader would search for. `Image` is optional and adds a social preview.

**Source images live at `content/images/<slug>/`**, the lead image as `hero.<ext>`, and are committed at full resolution. Renaming a published one takes a line in `content/extra/_redirects`, because link previews elsewhere keep the old address. Never hand-optimise a source image; commit what came out of the camera or the export and let the build shrink it.

*Why:* derivatives are reproducible, sources are not. A source that has already been squeezed cannot be re-derived at a higher resolution later.

**Body images carry the transform class and their intrinsic dimensions:**

```markdown
![Alt text]({static}/images/<slug>/<file>){: .image-process-article width=2551 height=1913}
```

`image-process-article` generates the 672w and 1344w WebP variants and the `srcset`. `width` and `height` are the *source* dimensions and exist purely so the browser can reserve the right aspect ratio before the image arrives.

*Why:* omitting them cost 0.165 CLS on the DGX post, well past the 0.1 threshold. The plugin does not add them; only the author knows them.

**Social preview images are declared as `Image: images/<slug>/<file>`** and are rewritten automatically to a JPEG derivative capped at 1200px. Aim for a source with a 1.91:1 ratio so the preview is not letterboxed.

*Why:* the derivative stays JPEG on purpose. Several social scrapers still do not decode WebP.

**Templates must not prefix `article.image` with `SITEURL`.** `image_process` resolves that URL itself when it rewrites the tag.

*Why:* prefixing produced `https://volkancicek.com/https://volkancicek.com/images/...` in every social preview tag.

**Alt text is written for someone who cannot see the image**, describing what it shows rather than repeating the caption.

**Turkish prose takes no em dash.** Use a colon, a semicolon, parentheses, or split the sentence. English text is unaffected.

**Everything else written to a file is English:** code, comments, docstrings, commit messages, filenames. The exception is a file whose content is already Turkish, such as a blog post: match the file rather than mixing two languages inside one.

---

## Projects

The Projects page is driven entirely by the `PROJECTS` tuple in `pelicanconf.py`. There is no `content/pages/projects.md`.

**Entry shape:**

```python
{
    "name": "git-relay",
    "description": "One or two sentences. What it does and who it is for, not how it is built.",
    "url": "https://github.com/volkanncicek/git-relay",
    "status": "active",
}
```

**`status` accepts exactly three values,** because `theme/static/css/style.css` styles exactly three and an unknown value renders as an unstyled pill:

| Value | Meaning |
| --- | --- |
| `active` | Still being worked on, or a live product still running |
| `completed` | Finished and working; no further work planned |
| `archived` | No longer maintained, kept for the record |

**Ordering:** live products first, then repositories by most recent activity. The list is short enough to reorder by hand and long enough that recency is the only rule that stays honest.

**Only link to something that is reachable.** A project whose link is dead comes off the page, or gets repointed at its repository.

*Why:* `pydataarchive.com` sat on the page marked `active` while its domain was suspended and resolving to `127.0.0.1`.

**Forks do not go on the Projects page.** The page is for work that is yours.

---

## Verification

Before pushing anything that touches the theme, the plugins or `_headers`, load the built site in a browser with the real response headers applied and confirm the console is clean. A CSP mistake produces no build error and no visible failure on the page that broke; it only shows up in the console.

The `yayin-oncesi` skill covers the per-post checks: production build, link scan, frontmatter, og:image, em dash, date arithmetic.
