# bots-website

## What it is

This repository is a static GitHub Pages site that showcases the owner's Discord bots.
It is a single standalone page, `index.html`, styled with Tailwind CSS.
There is no build step and no `package.json`.

## Layout

- `index.html` is the page itself.
- `img/` holds the images used by the page.
- `_config.yml` sets the Jekyll theme (`theme: jekyll-theme-architect`). The page does not use that theme, because `index.html` is a standalone page.
- `tests/` holds the README check.
- `LICENSE` is the license for this repository.

## Deployment

GitHub Pages serves this repository directly from the `master` branch, with the root folder as the source.
Pushing or merging to `master` publishes the site.
There is no build or CI deploy step.
The source branch is set in the repository settings (Settings > Pages); confirm it there if it ever changes.

## Local preview

From the repository root, run `python3 -m http.server 8000`.
Then open http://localhost:8000 in a browser.
The page loads Tailwind from a CDN, so it needs internet access to render correctly.
