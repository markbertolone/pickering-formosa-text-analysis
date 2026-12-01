# Characterizing Historical Taiwan Indigenous Response to Foreign Powers

**Mark R. Bertolone · American University · ITEC-724**

This project examines how W. A. Pickering describes Indigenous actors and responses to external powers in his 1898 memoir *Pioneering in Formosa*. The Quarto report accompanies the HICSS paper and documents the corpus, analysis code, source checks, and findings.

## Read the report

- [PDF report](results/pickering-final-project.pdf) has the narrative, figures, results, and an index of all 91 register records.
- [Interactive HTML report](results/pickering-final-project.html) has the visible code, the full search comparison, and a searchable encounter register. Download the HTML file and open it in a browser for the search and record links to work.
- [Quarto source](analysis/pickering-final-project/pickering-final-project.qmd) contains the literate analysis in R and Python. See the [rendering instructions](docs/reproducing.md) and [input inventory](data/README.md) to reproduce both formats.

## Find the evidence

| Research question | Where to look in the Quarto supplement |
| --- | --- |
| RQ1 (Inductive), named actors and wordings | Three-method discovery audit and the full comparison of 71 audited wordings |
| RQ2 (Inductive), recurring phrases and chapter vocabulary | Phrase frequencies and chapter TF-IDF heatmap |
| RQ3 (Deductive), response categories and dictionary evaluation | Dictionary screening results and page-linked contextual check |
| RQ4 (Deductive), political action and encounter context | Evidence tables for reviewed encounters and comparative counts |
| RQ5 (Elective extension), named entity recognition | spaCy and spelling-list comparison, scores for the 64 selected excerpts, and the excerpt-level evidence table |

The chapter word-count chart is under **Corpus inputs and verification**. The full register is under **Appendix — Encounter register**. The elective evaluation compares spaCy and the spelling list against [AI-assisted reference annotations](analysis/pickering-final-project/pickering-ner-reference.csv) for 64 selected encounter excerpts.
