# Study inputs

| Input in the assembled run | Contents |
| --- | --- |
| `primary/extraction/` | Publication identifiers, reported genes and contrasts, dataset use and source-based classifications |
| `primary/data/geo/` and `primary/data/sc_added/` | Deposited expression matrices, count files, features and cell barcodes |
| `primary/data/cohorts/` | Cohort definitions, participants and specimens, model contrasts, recruitment families and independent evaluation sets |
| `primary/data/reference/` | Gene identifiers, gene sets, reference requirements and public accession provenance |
| `extension/python_analysis/data/` | Publication gene lists, clinical variables, cohort effect tables and inflammatory-disease comparisons |
| `extension/independent_checks/inputs/` and `extension/r_checks/cohort_inputs/` | Deposited counts, sample annotations and numerical references for the independent R and Python checks |
| `figures/source/` | Plotting code, displayed values and source tables for each main and supplementary figure |
| `verification/` | Source-located gene hypotheses, publication accessions and independent cell annotations used to check sensitivity and localisation |

The [file index](INPUT_FILES.csv) lists archive members and their SHA-256 checksums. Upstream accessions and transformations are recorded in `primary/data/reference/RAW_INPUT_PROVENANCE.csv`. The [archive manifest](data_archives.json) records the download locations and extraction paths. The [figure index](FIGURE_SOURCE_MANIFEST.json) lists the supporting files for each figure.
