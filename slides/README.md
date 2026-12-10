# Building the course slides

For future course offerings, see the [reuse plan](REUSE.md).

With Node.js 18+, npm and Chromium installed, build from the repository root:

```bash
npm --prefix slides ci
make slides
```

- Exports: lecture HTML, PDF and PPTX in `slides/exports/`. PowerPoint contains slide images. Edit lecture content in the Marp source.
- Install the Nunito Sans fonts from `slides/theme/fonts` so the figures use them in PDF and PowerPoint. The HTML embeds them. Set `CHROME_PATH` if Chromium is not at `/usr/bin/chromium`.
- For VS Code preview, use the Marp extension and enable `markdown.marp.enableHtml`.
- Lecture theme: `slides/theme/ai5049.css`, the corporate design of Hochschule Fulda. `python3 slides/tools/band.py` draws the pictures of the cover and session slides.
- [Diagram sources](assets/README.md) and [teaching data](assets/data/README.md) describe regeneration. Python 3 is needed for the generators.
- `npm --prefix slides run sampling` regenerates the synthetic timing-model data.

Edit CSS in `theme/ai5049.css`. `tools/sync-theme.mjs` generates the inline
`style:` block in both Markdown files for the VS Code preview. Do not edit that block by hand.

Edit the English original in [nmm.md](nmm.md) first. Match each change in
[nmm.de.md](nmm.de.md) at the same slide number. Keep both versions concise.
After comparing a revised pair, record the review with
`node slides/tools/translation.mjs --reviewed 246` from the repository root
(replace 246 with the reviewed slide number). The build lists any remaining
English slides awaiting translation. When adding or removing slides, update both
files in the same position.

Both versions use the same diagram geometry. Edit German figure text in
[assets/labels.de.json](assets/labels.de.json). After installing the slide
dependencies, `node slides/tools/translation.mjs` prepares the German SVGs for
editor preview. `make slides` also prepares them and builds both sets of exports.
Inspect both HTML versions after a course-day revision.
Keep commands, grading, the AI policy and project scope unchanged.

The [reading list](reading.md) provides further reading. Definitions, formulas and
worked examples stay in the lecture slides. Synthetic-data generators and inputs
are documented alongside their figures.
