# Reproduce the Quarto reports

The two finished reports in `results/` are ready to read. For a full render, start from the extracted professor review ZIP or supply the three inputs in the [data inventory](../data/README.md). Keep the source, figures, CSVs, and Python helper in their packaged relative locations.

## Software

- The Windows review build uses Quarto 1.10.18 and R 4.6.1. The Typst output uses Times New Roman.
- The R packages are `ggplot2`, `htmltools`, `jsonlite`, `knitr`, `pdftools`, `quanteda`, `readxl`, `rmarkdown`, `stopwords`, and `tibble`.
- The Python environment uses Python 3.11.16, spaCy 3.8.16, and the `en_core_web_sm` model version 3.8.0. Use the exact model version to reproduce the audit. [spaCy model release](https://github.com/explosion/spacy-models/releases/tag/en_core_web_sm-3.8.0)

Install the R packages from your R console if needed.

```r
install.packages(c("ggplot2", "htmltools", "jsonlite", "knitr", "pdftools",
                   "quanteda", "readxl", "rmarkdown", "stopwords", "tibble"))
```

Point `PICKERING_NER_PYTHON` to the Python interpreter with spaCy and the model installed. With Quarto and that Python interpreter available on `PATH`, run these commands in PowerShell from the package root.

```powershell
$env:PICKERING_SOURCE_PDF = (Resolve-Path -LiteralPath 'data/Pioneering in Formosa PDF.pdf').Path
$env:PICKERING_CORPUS_ZIP = (Resolve-Path -LiteralPath 'data/Pioneering_in_Formosa_text_analytics_corpus.zip').Path
$env:PICKERING_ENCOUNTER_REGISTER = (Resolve-Path -LiteralPath 'data/Pickering Indigenous Encounter Register.xlsx').Path
$env:PICKERING_NER_PYTHON = (Get-Command python -CommandType Application).Source
$env:LC_ALL = 'English_United States.utf8'
$env:LC_CTYPE = $env:LC_ALL
$env:LANG = $env:LC_ALL

Push-Location 'analysis/pickering-final-project'
try {
    quarto render pickering-final-project.qmd --to all
} finally {
    Pop-Location
}
```

Quarto writes the regenerated HTML and PDF next to the `.qmd`. The `results/` directory holds the frozen review copies.
