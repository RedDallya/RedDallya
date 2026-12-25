# Install — RedDallya / Living Source

1. Open https://github.com/RedDallya/RedDallya. Keep a backup of the existing README.
2. Upload the new README.md and entire assets directory to the root of the existing repository. The tools directory is optional but recommended so you can regenerate the graphics.
3. Commit to main and visit https://github.com/RedDallya. No GitHub Actions, third-party analytics, credentials, or external animation services are required.
4. Confirm that the LinkedIn, email and Y Digital links are current before publishing. These were carried forward from the prior profile draft. Check the education and technical exposure wording as well. Repository references to learning resources are not claims of authorship; check their public visibility before publishing.

## Regenerate artwork

Python 3 and Pillow are required: `python -m pip install Pillow`. Run `python tools/render.py` from the project root. The source uses Inter Display and DejaVu fonts installed locally (no fonts included); set REDDALLYA_FONT_DIR to the Inter directory if needed, or edit font paths for your system. It falls back to DejaVu Sans when possible. The GIFs are local raster animations with static PNG alternatives. GitHub's support for reduced-motion picture sources may vary; the default is animated.

## Design

The artwork is a custom mathematical interpretation of a dahlia: golden-angle points and curved edges animated across a continuous loop. Palette: #100B16, #EE319E, #A967E7, #F8EAF5, #BA9CBF. The second artwork encodes the engineering lifecycle. The security map shows learning domains, not capability scores.

No repository changes were made by creating this package. The HTML preview is not the exact GitHub renderer.
