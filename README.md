# FEC_Analysis

**[Open in the browser](https://zack7891.github.io/FEC_Analysis/)**

Analysis of 2020 US federal election contribution and results data (FEC).

## What's here

- `docs/FEC Analysis.Rmd`: R Markdown source (tidyverse, caret, plotly, readxl).
- `docs/index.html`: the rendered "FEC Analysis" page.
- `index.html`: an earlier export titled "Fin Analysis Notebook".

- `data/`: the two public FEC files the notebook reads.
- `site/`, `scripts/`: page header and footer, plus the download and build scripts.

## Rebuild the page

`python3 scripts/get_data.py` downloads the two public FEC files into `data/` (street addresses are removed). `Rscript scripts/render.R` knits the notebook into `docs/index.html`.
