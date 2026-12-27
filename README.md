# FEC_Analysis

**[Open in the browser](https://zack7891.github.io/FEC_Analysis/)**

Analysis of 2020 US federal election contribution and results data (FEC).

## What's here

- `docs/FEC Analysis.Rmd`: R Markdown source (tidyverse, caret, plotly, readxl).
- `docs/index.html`: the rendered "FEC Analysis" page.
- `docs/FEC Analysis.nb.html`: the R Markdown notebook output.
- `index.html`: an earlier export titled "Fin Analysis Notebook".

## How to run

The page is static: open `docs/index.html` in a browser. No code runs.

The source Rmd is not run in this repo. It reads `candidate_summary_2020.csv` and `federalelections2020.xlsx` from a local Downloads folder, and neither file is included. To knit it, place both files where the `read.csv2()` and `read_excel()` calls expect them (or edit those paths) and run `rmarkdown::render("docs/FEC Analysis.Rmd")`.

What was verified: the R code in the Rmd extracts with `knitr::purl` and parses without syntax errors (R 4.3.3).
