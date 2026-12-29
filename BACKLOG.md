# Backlog

## Next

- [ ] **Switch the site to Turkish.** The posts are Turkish while the site declares itself English to readers and search engines. The scope is `DEFAULT_LANG`, `OG_LOCALE`, `SITE_DESCRIPTION`, `INTRO_TEXT`, the `PROJECTS` descriptions, the about page (its slug stays `about`), and the fixed English strings and the date format in the theme templates; industry terms stay English. Next: write the Turkish texts and have them approved before editing.
- [ ] **Enrich the about page.** A profile photo, dated career blocks, a line for talks and trainings, and a paragraph on what the blog covers. Next: collect the photo and the talk details, and write it together with the Turkish text.
- [ ] **Show the reading time on posts.** A plugin and one line in `article.html`, in Turkish. Next: check that `pelican-readtime` is maintained and runs on the pinned Python, then add it.

## Later

- [ ] **Add InputPause to the projects page.** It replaces the deleted Input Lock. **Trigger:** its first release is published, so the README's download link works.
- [ ] **Add tags and categories to the nav and let Google index them.** They carry `noindex` while they are thin. Next: remove the `noindex` branch in `head.html` and the `^tag/` and `^category/` lines in `SITEMAP`, then link them from `nav.html`. **Trigger:** every tag and category that would be linked holds five or more posts.
- [ ] **Render Mermaid to SVG at build time.** The client-side bundle is the heaviest thing a page with a diagram loads, and the diagrams never change after the build. `mermaid-cli` needs Chromium, which would make the Cloudflare Pages build heavy and fragile. **Trigger:** a renderer that needs no browser, or a move of the build off Pages.
- [ ] **Add a "Start here" page.** One page that points a new reader to the best posts. **Trigger:** ten posts are published.
- [ ] **Add a talks page.** Until then talks are a line on the about page, because a page with one entry is thin. **Trigger:** three talks to list.
- [ ] **Add a now page and a uses page.** Both need regular manual updates to stay true. **Trigger:** a commitment to update them monthly.

## Rejected

- **Photography page:** not a subject of this site. Refuted if it becomes one.
- **Guestbook:** does not fit a professional site. Refuted if readers ask for a place to comment.
- **Terminal animation on the homepage:** upkeep without a purpose, and the minimal style suits the site better. Refuted by a redesign that needs a hero.
