# ACQ Class Revisions

This file records changes to the class attribution in
[`class-of.json`](class-of.json). Item IDs (`ACQ-01` … `ACQ-20`) are
neutral and stable across revisions; only the class letter can change,
driven by IRR outcomes or codebook precisification.

## v1.0 → v1.1 (post-IRR)

### ACQ-13 (identity split chain): Class III → Class II

**Item.** [`acqs/queries/dmfo/ACQ-13_identity_split_chain.sparql`](queries/dmfo/ACQ-13_identity_split_chain.sparql)
— "For each successor TVE produced by a splitting activity, what
source TVE did it derive from and which activity effected the split?".
Source: FDA FSMA Rule 204 §1.1350(a); ISO 22005.

**Signature revision.** R1 (author baseline) coded the signature as
`{A2, identity-derivation}`. All three external annotators coded it as
`{identity-derivation}` alone. We adopt the annotator coding.

Reading the SPARQL body of ACQ-13 settles the point independently of
the codebook: the query traverses `prov:wasDerivedFrom` and
`prov:wasGeneratedBy` between successor and source TVEs, both
identity-derivation-module properties. `dmfo:manifestationOf` (A2) is
not present in the query — the question asks about the derivation edge
between two TVEs, not about the manifestation of any Manifestation.
R1's `A2` coding reflected the derivation being conceptually
"identity-projected", which the codebook does not warrant.

With A2 removed, the signature is `{identity-derivation}`, a single
module traversal. Under the codebook rule "Class II = single A-bridge
or module traversal", ACQ-13 is Class II.

**Class change.** III → II.

**Rater matrix.**

| Rater | Class assigned | Signature |
| --- | :---: | --- |
| R1 (author baseline) | III | A2 + idderiv |
| R2 (external) | II | idderiv |
| R3 (external) | II | idderiv |
| R4 (external) | II | idderiv |

Recorded in [`irr/study-lead/irr-results.log`](irr/study-lead/irr-results.log)
under *"Unanimous departure from R1"*.

**Trigger.** The v1.0 IRR round surfaced this as the only unanimous
departure from R1. Per PLAN §"Decision triggers", a unanimous departure
signals a codebook ambiguity that a review of the ACQ text can resolve.
The review confirmed the annotators. The pre-registered escalation
threshold ("more than 2 unanimous departures → catalogue v2.x
re-release") is not triggered.

**Effect on the reported figures.**

* **Class distribution** (2 / 6 / 8 / 4) → (**2 / 7 / 7 / 4**).
* **DMFO** unchanged: 20/20 on both profiles (per-class breakdown
  shifts to I=2/2, II=7/7, III=7/7, IV=4/4).
* **B1 (DMFO − A1–A6)** unchanged in total (8/20); the by-class
  breakdown shifts from `2/1/1/4` to `2/2/0/4`. ACQ-13 traverses only
  the identity-derivation module, which is preserved under the B1
  ablation, so ACQ-13 passes B1 both before and after the revision.
* **B2-CCO/sosa** unchanged in total (17/20); by-class breakdown
  shifts from `2/6/6/3` to `2/7/5/3`.
* **B2-CCO/native** unchanged in total (15/20); by-class breakdown
  shifts from `2/5/5/3` to `2/6/4/3`.
* **Cluster diagnosis** (Paper §4.3): the residual B2-CCO/native
  gap distribution is `I=0 / II=1 / III=3 / IV=1`. The failing-item
  set is unchanged (ACQ-08, ACQ-10, ACQ-11, ACQ-12, ACQ-19), so the
  cluster interpretation carries over.
* **IRR κ / α**: unchanged (the IRR figures are computed against the
  R1 pre-revision baseline and are the honest measure of pre-IRR
  agreement).

Downstream artefacts regenerated:
`validation/results/queries_{maritime,food}.json`,
`validation/results/ablation_{maritime,food}.json`,
`validation/b2-cco/results/b2-cco-results-*.json`,
`validation/b2-cco/results/b2-cco-perf.json`,
`validation/b2-cco/results/comparison-dmfo-vs-b2cco-*.csv`.

**Paper.** Documented in Paper §4.2 ("On one ACQ (ACQ-13) all three
external annotators recorded Class II against the baseline's Class
III …") and reflected in Table 3 (class totals I=2, II=7, III=7,
IV=4) and Table 4 (residual-gap cluster).
