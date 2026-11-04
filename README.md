# GEO-PERIO

Scientific inputs and analysis code for evaluating published periodontitis gene claims across independent cohorts, testing prediction, and characterising cellular and cross-disease responses.

## Release contents

The **v1.1.0** reproducibility release provides current curated literature records, cohort and participant maps, fixed references, numerical code and source-qualified candidate analyses. Molecular starting points are GEO-deposited expression matrices, gene counts and single-cell count triplets.

| Asset | Contents |
|---|---|
| `GEO_PERIO_v1.1.0_Code_Curated_Inputs_References.zip` | Current code, 449 curated study-family records, original-deposited comparison inputs, cohort definitions and fixed references |
| `01_Bulk_GEO_Inputs.zip` from v1.0.1 | Unchanged deposited bulk inputs and conversion sources |
| `02_Primary_SingleCell_Inputs.zip` from v1.0.1 | Unchanged primary single-cell counts, features and barcodes |
| `03_Additional_SingleCell_Inputs.zip` from v1.0.1 | Unchanged additional single-cell counts, features and barcodes |
| `GEO_PERIO_Current_Figures_Source_v1.1.0.zip` | Twenty-seven standalone figure units, embedded inputs and readable source tables |

[SHA256SUMS](SHA256SUMS) records all five archive checksums; [release-assets.json](release-assets.json) indexes their exact versions and source locations. The [release manifest](GEO_PERIO_v1.1.0_RELEASE_MANIFEST.json) pins archive checksums and every extracted numerical input. It selects only the required raw members from the three earlier archives. [INPUT_FILES.csv](INPUT_FILES.csv) lists assembled files; [INPUT_DATA_DICTIONARY.md](INPUT_DATA_DICTIONARY.md) explains their units and roles.

## Download and verify

Clone this repository and assemble a fresh working directory:

```bash
git clone https://github.com/Ab-code-inc/GEO-PERIO.git
cd GEO-PERIO
python3 download_reproducibility.py \
  --manifest GEO_PERIO_v1.1.0_RELEASE_MANIFEST.json \
  --asset-dir ../GEO_PERIO_Downloads \
  --output ../GEO_PERIO_v1.1.0
```

The helper checks archive sizes, SHA-256 hashes and the complete extracted-file inventory. Previously downloaded archives can be reused with `--offline`. Choose an empty output directory.

## Install and run

The recorded environment uses Python 3.12 and R 4.5.3 on Apple Silicon macOS. [INSTALL.md](INSTALL.md) describes the local environment paths and exact R source versions.

From the assembled numerical project:

```bash
cd ../GEO_PERIO_v1.1.0
conda create --yes --prefix "$PWD/env/py" --file ../GEO-PERIO/PYTHON_CONDA_EXPLICIT_PACKAGES.txt
env/py/bin/python -m pip install -r ../GEO-PERIO/PYTHON_PIP_ADDITIONS_REQUIREMENTS.txt
# Install R and the recorded R packages as described in INSTALL.md.
env/py/bin/python -B code/py/acquire_broad_msigdb.py --root .
zsh run_portable.sh
```

The broad mixed-collection MSigDB reference is acquired separately from its pinned upstream distribution under the collection terms; the supplied Hallmark/Reactome reference is included. The producer checks the exact exported table before analysis.

The workflow produces prepared matrices, fitted cohort models, synthesis, claim tests, prediction, single-cell/deconvolution results and cross-disease comparisons. It also runs the current candidate reconstruction and fixed partial-conjunction variants.

Eight source/retraction builds remain separate: four current documentary/exact-bulk views, two corrected-input deposited-gate comparisons, and two original-deposited-input comparisons. Documentary scope, the exact-positive bulk flag and source measurement annotations are distinct fields. Raw reporting-item flags and frozen Open Targets annotations retain their documented scope in separate outputs.

## Reproduce the figures

Download `GEO_PERIO_Current_Figures_Source_v1.1.0.zip` from the [v1.1.0 release](https://github.com/Ab-code-inc/GEO-PERIO/releases/tag/v1.1.0), then:

```bash
unzip GEO_PERIO_Current_Figures_Source_v1.1.0.zip
cd GEO_PERIO_Current_Figures_Source_v1.1.0
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run_figures.py --output "$PWD/rendered"
```

Use `--unit Figure_01` or `--unit Supplementary_Fig_01` for one unit. The runner records generated PDF, SVG and PNG paths in `OUTPUTS.json`. Each standalone generator includes its exact plotting inputs and source tables.

## Data, code and attribution

[DATA_CODE_AVAILABILITY.md](DATA_CODE_AVAILABILITY.md) provides an availability statement. Source-study citations, DOI/accession context and recruitment-family definitions accompany the curated inputs. [REFERENCE_NOTICES.md](REFERENCE_NOTICES.md) records upstream attribution and reference terms.

Cite the study and the [GEO-PERIO v1.1.0 release](https://github.com/Ab-code-inc/GEO-PERIO/releases/tag/v1.1.0). Reused raw-data archives remain pinned to v1.0.1; their URLs and checksums are part of the current assembly manifest.
