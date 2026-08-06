# Inter-rater Reliability Plan (ACQ Catalogue)

This document specifies the inter-rater reliability (IRR) protocol
referenced in Paper §4.2 ("Inter-rater reliability protocol"). The
executed study covered the full catalogue of 20 items with three
external annotators against the corresponding-author baseline; the
reported figures live in
[`study-lead/irr-results.log`](study-lead/irr-results.log).

---

## Annotation target

Each ACQ in [`../catalogue.md`](../catalogue.md) is annotated with
two labels:

1. **Bridge signature** — the set of bridges traversed,
   ⊆ {A2, A3, A4, A5, A6, id-deriv}, with `identity-only` for Class-I
   ACQs and `extra-chain` for additional-hop patterns.
2. **Complexity class** ∈ {I, II, III, IV} per the Paper §4.2
   definitions:
   * I — identity-only lookup (no inter-dimensional bridge).
   * II — single-bridge traversal (exactly one of A2–A6 is required).
   * III — multi-bridge traversal (≥ 2 bridges required).
   * IV — absence detection (`FILTER NOT EXISTS` over a missing
     bridge).

The classification is **structural**: it depends on the SPARQL
shape (number of bridge predicates traversed, presence of
`NOT EXISTS`), not on whether DMFO is the architecture in use.

Per item the annotator also records polarity (existence / absence),
time to code the item, self-reported confidence 1–5, and a one-to-two
sentence rationale. Full field spec is in the packet header of each
`stimulus-R{i}.md`.

---

## Raters

| ID | Role | Notes |
|---|---|---|
| R1 | corresponding-author baseline | labels already in `items-master.csv`; loaded automatically by `analyse_irr.py` |
| R2 | external annotator | independent of the initial catalogue derivation |
| R3 | external annotator | independent of the initial catalogue derivation |
| R4 | external annotator | independent of the initial catalogue derivation |

External raters are blinded to:

* the DMFO axiom set (they receive only the ACQ text + standard
  citation, not the SPARQL bodies),
* the corresponding-author labels (loaded post-hoc for reporting),
* the B1 / B2-CCO ablations,
* the fact that the ACQ counts are saturating at 20.

Annotator identities are held by the study lead outside this artefact.

---

## Materials given to external annotators

* The full ACQ text (the natural-language framework-level question,
  not the SPARQL).
* [`annotator-packets/CODEBOOK-handout.md`](annotator-packets/CODEBOOK-handout.md)
  — the coding scheme, including class definitions and the bridge
  signature rules.
* [`annotator-packets/calibration-items.md`](annotator-packets/calibration-items.md)
  — practice items worked before the scored items.

What is **withheld**:

* The DMFO TBox.
* The B1 / B2-CCO catalogues.
* The corresponding-author labels.

---

## Procedure

1. Each external annotator independently classifies the 20 items in
   an individually randomised order. Annotation is captured in
   `annotator-packets/R{i}/annotations-R{i}.csv`. Time and
   confidence are captured per item to discourage rushed labels.
2. The corresponding-author labels (R1) are loaded from
   `study-lead/items-master.csv` at reporting time only.
3. The pre-registered figures are computed by
   [`study-lead/analyse_irr.py`](study-lead/analyse_irr.py) and
   written to
   [`study-lead/irr-results.log`](study-lead/irr-results.log).

The reported figures are **pre-adjudication**. Adjudication is out
of scope for this artefact and can be added in a future release.

---

## Pre-registered metrics and thresholds

* **Primary:** Fleiss κ on the class label, over all four raters.
  Target ≥ 0.80 ("substantial-to-perfect" agreement per Landis &
  Koch 1977). 95 % bootstrap CI reported alongside the point
  estimate.
* **Secondary:** Krippendorff α (nominal) on the joint (signature,
  class) label. Target ≥ 0.75.

Companion diagnostics reported for context (not primary targets):
per-signature Cohen κ over each bridge, MASI α (set-aware) on the
joint label, and pairwise Cohen κ on the class label.

---

## Reproduce

```bash
cd acqs/irr/study-lead
python3 analyse_irr.py \
    ../annotator-packets/R2/annotations-R2.csv \
    ../annotator-packets/R3/annotations-R3.csv \
    ../annotator-packets/R4/annotations-R4.csv
```

Overwrites `irr-results.log`. Requires only the Python standard
library.

---

## Reported outcome (from `study-lead/irr-results.log`)

* **Fleiss κ (class):** 0.845 [95 % CI 0.678–0.964] — above the
  0.80 primary target.
* **Krippendorff α (nominal, joint):** 0.751 — at the 0.75
  secondary threshold.
* **Krippendorff α (nominal, class only):** 0.847 — matches Fleiss
  within the small-sample correction, confirming the joint-label
  gap is attributable to the signature axis, not to metric
  selection.
* **MASI α (set-aware, joint):** 0.845.
* **Per-signature Cohen κ:** ≥ 0.86 on A3, A4, A5, A6 and
  identity-only. Weakest signatures: A2 (κ = 0.59) and extra-chain
  (κ = 0.35, prevalence 1/20). A2 is the codebook precisification
  point for v1.1.

The framework coverage results of Paper §4.2 depend on SPARQL
outcomes over the KB, not on the class label; the IRR figures
attest that the class label is reproducible enough to make the
class-level ablation table (Table 4) meaningful.
