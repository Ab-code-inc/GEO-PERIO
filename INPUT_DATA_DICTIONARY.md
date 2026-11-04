# Scientific input dictionary

Paths below are relative to the assembled numerical project. `INPUT_FILES.csv` lists exact bytes and SHA-256 hashes. `PUBLIC_CONTENT_MANIFEST.json` is the executable integrity inventory.

| Location | Unit and interpretation |
|---|---|
| `data/geo/` | Deposited or format-assembled expression/count matrices and conversion sources; cohort specifications determine scale and preparation |
| `data/sc_added/` | Additional single-cell counts, features and barcodes |
| `data/cohorts/specs/` | Assay, contrast, case/reference labels, covariates, exclusions and analysis role |
| `data/cohorts/maps/` | Specimen-to-participant/condition maps and available covariates |
| `data/cohorts/SYNTHESIS_PLAN.json` | Cohort/contrast and recruitment-family membership of each synthesis |
| `data/cohorts/RECRUITMENT_FAMILY_MAP.tsv` | Accession-to-recruitment-family mapping for independence handling |
| `extraction/final/` | Current curated study-family records, including signals, panels, source assays, datasets and endpoint qualifications |
| `extraction/baseline_original_deposited/` | Separate scientific projection of original-deposited comparison inputs |
| `extraction/STUDY_CITATIONS.tsv` | Stable study identifiers and bibliographic title, author, year, journal and DOI |
| `extraction/RETRACTION_STATUS.tsv` | Source retraction status for sensitivity builds |
| `composition_provenance/` and public mapping manifests | Stable study/record/object mappings and explicit projection fields |
| `singlecell/` | Per-library sample maps, fixed cell markers and dataset roles |
| `env/reference/hgnc_complete_set.json` | Frozen HGNC reference |
| `00_admin/sealed/GENE_TOKEN_KEY.tsv` | Frozen scientific gene-token mapping used by the original analysis |
| `data/reference/genesets/` | Supplied Hallmark/Reactome table and separately acquired, checksum-pinned broad table staged for analysis |
| `data/reference/external/` | Fixed external-cohort selection and source metadata |
| `data/reference/fresh_cohorts/` | Curated metadata for three fresh cohorts; fitted-unit counts are generated from completed fits |
| `data/reference/replicated_claims/` | Frozen annotation snapshots with their original coverage |
| `code/current_source_assessments/data/source_claim_qualifications.json` | Forty-three assay, gene-identity and endpoint qualifications for current candidate assessment |

A record can contain multiple assays, endpoints or populations. Parent/child representation links do not establish independent populations. Measured RNA, protein, inferred-cell outputs and association endpoints retain separate descriptions.

Documentary scope and the exact-positive bulk-flag sensitivity are distinct; unclassified source status is retained. Raw reporting-item flags are operational record flags and remain separate from source-typed diagnostics. Frozen annotation caches retain their queried roster; unqueried genes are unknown in the qualified view.
