# Environment and execution

Run from the assembled `GEO_PERIO_v1.1.0` directory. Use `env/py/bin/python`, `env/R/bin/Rscript` and the separate ambient-RNA library `env/R_decontx_lib`.

## Python

```bash
conda create --yes --prefix "$PWD/env/py" --file ../GEO-PERIO/PYTHON_CONDA_EXPLICIT_PACKAGES.txt
env/py/bin/python -m pip install -r ../GEO-PERIO/PYTHON_PIP_ADDITIONS_REQUIREMENTS.txt
```

The Python Conda snapshot is recorded in the repository's PYTHON_CONDA_EXPLICIT_PACKAGES.txt and PYTHON_CONDA_PACKAGE_LOCK.json; four separately installed packages are pinned in PYTHON_PIP_ADDITIONS_REQUIREMENTS.txt. These commands assume the repository clone is the adjacent GEO-PERIO directory. The archive retains its observed Python inventory for traceability. The scikit-misc wheel reports a local 0.0.0 build label; its exact binary source is the recorded Conda 0.5.2 package. The source inventory, rather than that local wheel label, defines the installation pin.

## R

The numerical run used R 4.5.3. `env/R_CONDA_EXPLICIT_PACKAGES.txt` pins the Conda-managed base to Apple Silicon macOS (`osx-arm64`/`noarch`). On that platform:

```bash
conda create --yes --prefix "$PWD/env/R" --file env/R_CONDA_EXPLICIT_PACKAGES.txt
```

`env/R_PACKAGE_VERSIONS_OBSERVED.tsv` gives the complete installed package versions, including source-installed additions beyond the Conda lock. Install remaining main-library packages into `env/R`; Bioconductor packages use release 3.22. Additional source pins are:

| Package | Version | Source |
|---|---|---|
| MuSiC | 1.0.0 | `xuranw/MuSiC@f21fe67f5670d5e9fca0ad7550abaae3423eb59c` |
| BisqueRNA | 1.0.5 | `cozygene/bisque@8640250dff0b103919518ee78b2a3ea536e830a7` |

Install packages marked `AMBIENT_RNA_LIBRARY` into `env/R_decontx_lib`, including decontX 1.8.0. The ambient sensitivity launcher uses that library only for the DecontX step. `env/R_PACKAGES_USED_BY_SOURCE.txt` lists directly requested analytical packages. Other operating systems need platform-appropriate packages at the recorded versions rather than the Apple Silicon binary URLs.

## Acquire the pinned broad gene-set reference

The broad mixed-collection table is acquired separately under the upstream terms. After installing msigdbr 26.1.1, run:

```bash
env/py/bin/python -B code/py/acquire_broad_msigdb.py --root .
```

The producer verifies the MSigDB2026.1 archive MD5 and the exact 69,679,926-byte exported table SHA-256 before the analytical workflow.

## Verify and execute

```bash
env/py/bin/python -B code/py/verify_public_release.py --root . --with-external-references
zsh run_portable.sh
```

The launcher configures project-local temporary files, caches and R profiles, creates output directories, and stages the supplied references before the ordered stages. Outputs are written under `analysis/`, `results/`, `logs/` and `singlecell/`. Runtime binaries are installed locally.

The source-aware A01 compiler accepts the included public manifest and checksum; the full workflow supplies these automatically. All eight metadata configurations remain separate.
