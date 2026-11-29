# Analysis inputs

The professor review ZIP includes the exact working inputs below in this folder. The public repository shares the reports, their source and supporting code, published tables and figures, and these source details.

| Input | Used for |
| --- | --- |
| `Pioneering in Formosa PDF.pdf` | Source pagination, OCR provenance checks, actor concordances, and passage verification |
| `Pioneering_in_Formosa_text_analytics_corpus.zip` | Cleaned chapters and indexed token counts for the chapter word-count chart and vocabulary analysis |
| `Pickering Indigenous Encounter Register.xlsx` | Episode extracts, page references, and the actor-name index |

The PDF used in the calculations is the Cornell scan of the 1898 edition. Use the checksum to identify the exact working PDF when retrieving the source. The memoir can also be found in other digitized editions with different PDF pagination. [Internet Archive source item](https://archive.org/details/cu31924023237898)

The source PDF has MD5 `6dfda0931ccbd804783f6b7d98b84621`. The cleaned archive has SHA-256 `cb392cb9f354beafefbb880b4e3a08742ec7023ba9c4ad47b6b775d307af4bfd`.

The chapter counts, source figures, actor frequency audit, Python helper, and NER reference CSV are distributed alongside the Quarto source under `analysis/`.
