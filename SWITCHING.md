# Switching designs

The live site (branch `main`) uses the one-page card design: `index.html`, `style.css` and `app.js`.

The multi-page design is saved on the branch `modern-site`, with its source in `build/` (edit `build/content.py`, run `build/build.py`).
Its generated pages (`work/*.html`, `site.css`, `site.js`) are still in this repo but are not linked from the card design.

To switch to the multi-page design, in the GitHub web UI:
1. Open Settings > Pages.
2. Under "Build and deployment", change the branch from `main` to `modern-site` and save.

To return to the card design, set the branch back to `main`.
