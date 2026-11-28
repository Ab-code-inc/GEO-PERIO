# The limits of gene-level replication in human periodontitis

R and Python code for testing published gene-expression findings in independent gingival cohorts, evaluating gene signatures, localising expression by cell type and comparing periodontitis with other inflammatory diseases. The workflow also renders the five main and ten supplementary figures from their source tables.

## Reproduce the study

The recorded environment runs on Apple Silicon macOS with ARM64 Conda, the Xcode command-line tools and Arial installed. From a directory with space for the datasets and the analysis, run the following commands.

```sh
git clone --branch v2.0.0 --depth 1 https://github.com/Ab-code-inc/GEO-PERIO.git
cd GEO-PERIO
shasum -a 256 -c code.sha256
unzip -q GEO-PERIO_reproducibility_code.zip -d GEO-PERIO-2.0.0
cd GEO-PERIO-2.0.0
python3 environment/bootstrap.py install --runtime "$PWD/runtime"
runtime/py/bin/python run_study.py --runtime "$PWD/runtime" --work "$PWD/study_results"
```

The launcher verifies the six input archives, retrieves the recorded MSigDB reference, fits the cohort models and writes numerical results and figures under `study_results/`. The README inside the source archive gives the commands for offline execution, restarting a run and comparing independent repeats.

The [input manifest](data_archives.json) lists the download URLs and SHA-256 digests. The [input dictionary](INPUT_DATA_DICTIONARY.md) describes the measurements, cohort definitions and published findings. The [figure index](FIGURE_SOURCE_MANIFEST.json) identifies the code and data table for each figure.

## Journal figures

[Journal figure code and source tables](Journal_figure_code_and_data.zip) reproduces the five main and ten supplementary figures at publication size. The ZIP contains the plotting scripts, figure-specific tables and run instructions.

## Citation and licence

The software authors are **Abdullah Ijaz and Thanaphum Osathanon**. Please cite the software as Ijaz and Osathanon, *GEO-PERIO*, version 2.0.0 (2026), and the associated study as Ijaz et al., *The limits of gene-level replication in human periodontitis*. [Citation metadata](CITATION.cff) · [Code and data reuse](CODE_REUSE.md)
