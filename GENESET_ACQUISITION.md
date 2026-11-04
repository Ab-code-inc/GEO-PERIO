# Exact gene-set acquisition

The analysis uses msigdbr 26.1.1 and MSigDB 2026.1. The broad mixed-collection table is obtained separately from the pinned upstream distribution, under the applicable collection terms.

From the assembled project after environment installation:
    env/py/bin/python -B code/py/acquire_broad_msigdb.py --root .

Upstream ZIP: https://zenodo.org/records/18968178/files/msigdb.2026.1.zip?download=1
MD5: 512ba99c6827141a9d471972b812d4ac

The exporter writes data/reference/genesets/GENESETS_MSIGDB_ALL.tsv: 69,679,926 bytes; SHA-256 9356a6bd75b406e5027dd4d18e9169f72979ac39eca879c7404f0985895668cb.
The supplied Hallmark/Reactome table is 5,189,966 bytes; SHA-256 e3e5726569d63ad0c500a6c045077cbf00a1b8da0aed162e7e7740df950adc1c.

MSigDB terms: https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp
KEGG terms: https://www.kegg.jp/kegg/legal.html
BioCarta terms: https://data.broadinstitute.org/gsea-msigdb/msigdb/biocarta/biocarta_disclaimer_of_liability_and_of_warranties.txt
The original analytical exporter and table definitions remain unchanged.
