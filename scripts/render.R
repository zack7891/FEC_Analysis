# Knit the notebook and wrap it in the website's header and footer.
# Run from the repo root: Rscript scripts/render.R
build <- tempfile("fec")
dir.create(build)
made <- rmarkdown::render("docs/FEC Analysis.Rmd", output_file = "page.html", output_dir = build,
                          intermediates_dir = build, knit_root_dir = normalizePath("docs"), quiet = TRUE)
out <- "docs/index.html"
text <- function(path) paste(readLines(path, encoding = "UTF-8", warn = FALSE), collapse = "\n")
insert <- function(html, mark, new, after = FALSE) {
  at <- tail(gregexpr(mark, html, fixed = TRUE)[[1]], 1)
  if (at < 0) stop("missing ", mark)
  if (after) at <- at + nchar(mark)
  paste0(substr(html, 1, at - 1), new, substr(html, at, nchar(html)))
}
html <- text(made)
html <- insert(html, "</head>", text("site/head.html"))
html <- insert(html, "<body>", text("site/top.html"), after = TRUE)
html <- insert(html, "</body>", text("site/bottom.html"))
writeLines(enc2utf8(html), out, useBytes = TRUE)
