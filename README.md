# FEC_Analysis

**[Open in the browser](https://zack7891.github.io/FEC_Analysis/)**

Did the candidate with more money win in 2020? This matches FEC finance records to the official results for every House and Senate race.

**Answer:** usually, yes. The candidate who raised the most won 401 of 464 contested races (86%). Being the incumbent mattered more: when a challenger raised more than the incumbent, the incumbent still won 37 of 43 times.

## What's here

- `docs/FEC Analysis.Rmd`: the analysis (R, tidyverse, ggplot2, plotly). It stops with an error if the race counts or winners do not add up.
- `docs/index.html`: the published page.
- `data/`: the three public FEC files it reads.
- `site/`, `scripts/`: page header and footer, plus the download and build scripts.
- `index.html`: an old export, kept for history. Its results are out of date.

## Rebuild the page

`python3 scripts/get_data.py` downloads the FEC files into `data/` (street addresses are removed). `Rscript scripts/render.R` builds `docs/index.html`.
