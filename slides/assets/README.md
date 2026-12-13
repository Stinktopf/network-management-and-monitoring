# Diagram sources

SVG generators: [diagrams.py](../tools/diagrams.py) and [visual-assets.py](../tools/visual-assets.py). [normalize-palette.py](../tools/normalize-palette.py) applies the shared colors. Run `npm run diagrams` from `slides/` to rebuild them.

Edit the generators for changes that should survive regeneration. Direct SVG edits also work, but the next generator run overwrites them.

## Data and interpretation

- Protocol and incident diagrams explain relationships. They are not product screenshots or measured traces.
- `b4-traffic-engineering.svg` is a conceptual illustration based on [Google’s B4 paper](https://research.google/pubs/b4-experience-with-a-globally-deployed-software-defined-wan/).
- `capacity-hidden-demand.svg` uses a synthetic 200 ms burst at 75 Mbit/s on the 50 Mbit/s Lagoon egress. It illustrates sampling, not a recorded lab measurement.
- `forecast-comparison.svg` is generated from `../resources/source-graphics/forecast.svg`. [Teaching data](data/README.md) documents predictions and evaluation settings.
- `stale-panel.svg` is an illustration, not a Grafana screenshot.
- `research-journey.svg`, `question-funnel.svg`, `review-selection.svg` and `design-logic.svg` show the research workflow. `factor-interaction.svg` uses fictional completion times to show a treatment effect reversing with workload.
- `literature-argument.svg` connects searching, appraisal and synthesis to a research question. The workshops distinguish published research from synthetic teaching data.

Text and headings are black. Diagram labels, connectors and boxes use neutral grays. Fulda green (`#72bf44`) distinguishes the second series in the paired comparison and forecast plots.

`snowballing.svg` shows backward and forward citation searching, relevance screening and repetition with newly included papers. Arrows show the search process.

The outage example uses five synthetic detection delays per alert rule from `data/outage-pairs.csv`. The paired and distribution plots use this file. The interaction plot illustrates a separate load comparison. The interval and bias diagrams are schematic. Regenerate the figures with `diagrams.py`.

`forecast-evaluation.svg`, `intent-assurance.svg` and `agent-verification.svg` show conceptual workflows for Workshop 4. They contain no measurements. Their sources are cited on the corresponding slides. Regenerate them with `diagrams.py`.

The editable SVGs `core-link-proof.svg` and `routing-decision.svg` illustrate a single-edge failure and the traffic-splitting method in [Learning to Route](https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf).

The German edition uses the same SVGs with the labels in [labels.de.json](labels.de.json). The slide build writes the translated figures to `assets/de/`.
