# Backlog

## Next

- [ ] **Show the reading time on posts.** A plugin and one line in `article.html`. Next: check that `pelican-readtime` is maintained and runs on the pinned Python, then add it.

## Later

- [ ] **Add InputPause to the projects page.** It replaces the deleted Input Lock. **Trigger:** its first release is published, so the README's download link works.
- [ ] **Switch the rest of the site to Turkish.** The Turkish posts declare their language; the menu, the homepage, the about page, the projects page and the welcome post are English. The scope is `DEFAULT_LANG`, `OG_LOCALE`, `SITE_DESCRIPTION`, `INTRO_TEXT`, the `PROJECTS` descriptions, those two pages' texts, and the fixed strings and date format in the theme. A draft of the texts is in `docs/turkish-texts.md`. **Trigger:** the decision that the site is for Turkish readers first.
- [ ] **Compare the search clicks before and after the text changes.** The titles, descriptions and post summaries were rewritten on 2026-12-29 because the about page and the post on agents were shown in search and never clicked. Next: compare the four weeks before and after that date in Search Console, and rewrite the texts that still get no clicks. **Trigger:** 2027-01-26.
- [ ] **Drop the Pygments override.** `pyproject.toml` lifts Pygments past the version Pelican allows, to get a security fix. Next: remove `override-dependencies`, run `uv lock` and compare the build. **Trigger:** a Pelican release that accepts Pygments 2.20 or later.
- [ ] **Take the Pillow fix for GHSA-rr9w-vmjp-9cg9.** Nothing here uses the affected `ImageMath` module, so the alert stays open until there is a version to move to. Next: merge the pull request Dependabot opens. **Trigger:** a fixed Pillow release.
- [ ] **Add tags and categories to the nav and let Google index them.** They carry `noindex` while they are thin. Next: remove the `noindex` branch in `head.html` and the `^tag/` and `^category/` lines in `SITEMAP`, then link them from `nav.html`. **Trigger:** every tag and category that would be linked holds five or more posts.
- [ ] **Render Mermaid to SVG at build time.** The client-side bundle is the heaviest thing a page with a diagram loads, and the diagrams never change after the build. `mermaid-cli` needs Chromium, which would make the Cloudflare Pages build heavy and fragile. **Trigger:** a renderer that needs no browser, or a move of the build off Pages.
- [ ] **Add a "Start here" page.** One page that points a new reader to the best posts. **Trigger:** ten posts are published.
- [ ] **Add a photo, talks and events to the about page.** The rewrite does not wait for them. **Trigger:** the photo and the list of talks and events, each with its date and link, are collected.
- [ ] **Add a talks page.** Until then talks are a line on the about page, because a page with one entry is thin. **Trigger:** three talks to list.
- [ ] **Add a now page and a uses page.** Both need regular manual updates to stay true. **Trigger:** a commitment to update them monthly.

## Rejected

- **Photography page:** not a subject of this site. Refuted if it becomes one.
- **Guestbook:** does not fit a professional site. Refuted if readers ask for a place to comment.
- **Terminal animation on the homepage:** upkeep without a purpose, and the minimal style suits the site better. Refuted by a redesign that needs a hero.
