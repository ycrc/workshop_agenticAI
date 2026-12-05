# Data dictionary

Each row represents one **synthetic** individual sample. The field names are deliberately generic, and values have been simulated rather than measured.

| Field | Description |
|---|---|
| `sample_id` | Unique synthetic sample identifier (`SMP_0001` … `SMP_0300`) |
| `cohort` | Simulated group membership, `Cohort_A` or `Cohort_B` (150 each) |
| `tissue` | Constant `Whole_Blood`, the hypothetical sampled tissue |
| `age_years` | Simulated donor age, years |
| `sex` | Simulated category (`F`, `M`); simplified for the workshop |
| `sequencing_batch` | Synthetic technical batch (`Batch_1` or `Batch_2`) |
| `variant_01` … `variant_05` | Genotype dosage at five independent, artificial biallelic markers: 0, 1 or 2 copies of a simulated alternate allele |
| `GENE_01` … `GENE_08` | Simulated gene expression in arbitrary **normalized log2 expression units**; these are not raw RNA-seq counts, TPM or real gene names |

All samples are complete (no missing data). Variant and gene labels are placeholders, **not** genomic coordinates or rsIDs. No causal biological claim should be drawn from these data.
