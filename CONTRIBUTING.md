# Contributing

This is a personal site, so its posts and pages are not open to contributions. A pull request that fixes a typo, a broken link or a bug in the theme or the plugins is welcome; for anything larger, open an issue first.

`README.md` has the setup, and `STANDARDS.md` has the rules for templates, content and images.

## Running the checks

CI runs exactly these:

```shell
uv run prek run --all-files   # ruff, secrets, workflows, markdown
uv run ty check
uv run pyright
uv run pelican content -s publishconf.py --fatal warnings
```

`uv run prek install` once makes the first of them run on every commit. CI also checks that every post with a diagram loads the script that draws it.

`main` takes changes only through a pull request that is squash merged, and Cloudflare Pages then deploys it. Every pull request gets a preview deployment, which is the place to look at a change before it goes live. Open the "Preview URL" from the Cloudflare comment, not the branch one: the page loads its files from that address only.
