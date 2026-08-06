# Repository Timeline

This file documents the chronological order in which the artefacts of
this reproduction package were produced.

---

## Phase 1 — ACQ derivation and saturation (February 2026)

**Artefacts produced in this phase:**

* `acqs/catalogue.md` — the 20 ACQs with source,
  class, dimensional signature.
* `acqs/saturation-trace.md` — per-standard new-signature
  trace; saturation declared after three consecutive standards yielded
  zero new (dimension, class) signatures.
* `acqs/queries/dmfo/ACQ-01_*.sparql` … `ACQ-20_*.sparql` — DMFO-side
  SPARQL bodies for the 20 ACQs. IDs are neutral sequential integers;
  the class attribution (I / II / III / IV) is stored separately in
  `acqs/class-of.json` so that IRR-triggered reclassifications do not
  require file renames.

**Ordering of standards:** UN/CEFACT BSP → GS1 EPCIS 2.0 → WCO Data
Model → IMO FAL.5/Circ.42 + ISPS → EU UCC + ICS2 + CER → IATA ONE
Record → PROV-O → FAIR Principles → ISO 8000-61 → FDA FSMA Rule 204 →
ISO 22005 → EU Regulation 178/2002 → (saturation reached after ISO
22005 and confirmed across the last three).

**Ordering of activity within Phase 1:** the 20 ACQ-IDs were assigned
first (catalogue file), then the SPARQL bodies were written *against
the DMFO anchor signature in `dmfo-state.ttl` + `dmfo-context.ttl` +
…* — i.e., the queries assume A1–A6 are present. A B1-friendly
non-bridged variant is **not** stored separately for each ACQ; the B1
score is obtained at evaluation time by stripping (A1)–(A6) from the
KB and re-running the same `ACQ-*.sparql` files (see
`validation/scripts/run_all_acqs.py --b1`).

---

## Phase 2 — DMFO-core implementation (March 2026)

**Artefacts:**

* `ontology/dmfo-base.ttl`, `dmfo-identity.ttl`, `dmfo-state.ttl`,
  `dmfo-evidence.ttl`, `dmfo-context.ttl`, `dmfo-activity.ttl`,
  `dmfo-location.ttl`, `dmfo-identity-deriv.ttl`, `dmfo-full.ttl`.
* `shapes/dmfo-core-shapes.ttl`, `shapes/identity-deriv-shapes.ttl`.
* `validation/scripts/validate_kb.py`, `conformance_validator.py`,
  `locality_check.py`.
* `acqs/queries/conformance/A1.ask.rq … A6.ask.rq`.

**Ordering within Phase 2:** modules in slot-order
(Identity → State → Evidence → Context → Activity → Location →
identity-deriv), with the bridge axioms (A1)–(A6) attached to the
*receiving* slot module per Theorem 2(b). The aggregated
`dmfo-full.ttl` is generated last and verified by `validate_kb.py`.

---

## Phase 3 — Profile implementation (March 2026)

**Maritime first**, food second.

* `profiles/maritime/{mar-tbox.ttl, mar-abox.ttl, mar-shapes.ttl}` —
  port-call sequence per IMO FAL.5/Circ.42; LCL deconsolidation
  pattern (`mar:CargoLot`, `mar:DeconsolidationActivity`) added to
  exercise ACQ-13/08.
* `profiles/food/{food-tbox.ttl, food-abox.ttl, food-shapes.ttl}` —
  FDA FSMA-204 KDE/CTE chain plus an explicit Split + Merge identity
  derivation.

Both ABoxes contain a *deliberate governance gap* (one
`mar:CustodyTransferSituation` / one `food:` lot without
`dmfo:governedBy`) so that ACQ-20 returns a non-empty result on
both instantiations.

---

## Phase 4 — B1 ablation (April 2026)

B1 = DMFO − (A1)–(A6). Implemented at evaluation time by
`validation/scripts/run_all_acqs.py --b1`, which loads the same KB
and removes the six axiom triples before running the same 20 ACQs.
No separate B1 SPARQL files (intentional: this guarantees that any
score difference DMFO ↔ B1 is attributable to the axioms, not to
phrasing of the queries).

---

## Phase 5 — B2-CCO baseline (April 2026)

After DMFO + B1 were evaluated, the alternative-architecture baseline
B2-CCO was built per `evaluation.md`. ADRs 001–006 were written in slot
order:

1. ADR-001 (Identity + State via Quality-Inherence)
2. ADR-002 (Activity via cco:Act + cco:Agent)
3. ADR-003a / ADR-003b (Evidence — two variants: SOSA co-import vs.
   CCO-native Measurement ICE)
4. ADR-004 (Context via cco:Process Regulation)
5. ADR-005 (Location via bfo:Site + bfo:located in)
6. ADR-006 (Identity-derivation via Act-mediated input/output chains)
7. ADR-007 (Identifier-schema property — F3-forbidden, recorded as
   *not allowed* with citation)

For each ADR, both `acqs/queries/b2-cco-sosa/acq-NN-cco.rq` and
(where it diverges) `acqs/queries/b2-cco-native/acq-NN-cco-native.rq`
were written.
The two variant ABoxes are
`validation/b2-cco/abox/{maritime,food}-abox.ttl`.

---

## Phase 6 — Evaluation runs (April 2026)

Re-runnable in order from a clean checkout:

1. `bash validation/scripts/run_queries.sh` — full DMFO pipeline
   (validate_kb, conformance for both profiles, locality, SHACL,
   20 ACQs + B1 ablation, optional HermiT).
2. `bash validation/scripts/b2cco-run-acqs.sh` — B2-CCO baseline,
   sosa + native variants.
3. `python validation/scripts/perf-rdfs-symmetric.py` — Table 2
   (closure ms + per-class median).
4. `python validation/scripts/scale-benchmark.py` and
   `python validation/scripts/scale-benchmark-large.py` — rdflib
   scaling sweep N ∈ {1, 10, 25, 50, 100, 200, 500}.
5. `bash validation/scripts/jena-bench/run-jena-scale.sh` — Jena
   cross-engine replication of the scaling sweep.

Result JSONs land in `validation/results/`.

---

## Phase 7 — Inter-rater reliability study (May – July 2026)

After Phase 6 the ACQ catalogue was frozen and the coding scheme
externalised. Three annotators independent of the derivation
re-coded all 20 ACQs against the fixed codebook, blinded to the
DMFO axiom set, the SPARQL bodies, and the baseline results.

**Artefacts:**

* `acqs/irr/PLAN.md` — pre-registered protocol.
* `acqs/irr/annotator-packets/CODEBOOK-handout.md`,
  `calibration-items.md` — the coding scheme delivered to annotators.
* `acqs/irr/annotator-packets/R{2,3,4}/{stimulus-*.md, annotations-*.csv}`
  — per-annotator stimulus + returned coding.
* `acqs/irr/study-lead/items-master.csv` — R1 (author baseline)
  coding + item metadata.
* `acqs/irr/study-lead/analyse_irr.py`,
  `acqs/irr/study-lead/irr-results.log` — analysis script and its
  output.

**Reported figures (all pre-adjudication):**

* Fleiss κ on the class label, 4 raters over 20 items: **0.845**
  (95 % CI 0.678 – 0.964), above the pre-registered 0.80 target.
* Krippendorff α (nominal) on the joint (signature, class) label:
  **0.751**, at the 0.75 secondary threshold.
* MASI α (set-aware) on the joint label: 0.845.

---

## Phase 8 — Post-IRR catalogue revision (July 2026)

The IRR round surfaced exactly one **unanimous departure from R1**
(ACQ-13: R1 = III, R2 = R3 = R4 = II). Per the pre-registered decision
rule, a unanimous departure signals a codebook ambiguity resolvable by
review of the ACQ text rather than an unreliability finding, and does
not trigger a catalogue re-derivation. Review of the ACQ-13 SPARQL body
confirmed the external coding: the query traverses `prov:wasDerivedFrom`
and `prov:wasGeneratedBy` between two TVEs and does not access
`dmfo:manifestationOf`, so (A2) does not apply and the signature is a
single module traversal — Class II.

**Artefacts:**

* `acqs/class-revisions.md` — revision log documenting the
  III → II reclassification with rationale, rater matrix, and
  downstream impact.
* Updated `acqs/class-of.json`: `"ACQ-13": "II"`.
* Header comment on
  `acqs/queries/dmfo/ACQ-13_identity_split_chain.sparql` updated to
  Class II.
* Class-II description in `acqs/catalogue.md` refined
  ("one of A2–A6, or a single module traversal (identity-derivation)").
* `META_BASE` in `validation/scripts/b2cco-run-acqs.sh` updated for
  ACQ-13; latent bug fixed there (comparison-CSV writer used a wrong
  relative path from the `validation/b2-cco/` CWD and never ran on
  fresh regenerations).

**Effect on reported figures:**

* Class distribution shifts from 2 / 6 / 8 / 4 to **2 / 7 / 7 / 4**.
* DMFO 20/20, B1 8/20, B2-CCO/sosa 17/20, B2-CCO/native 15/20 —
  totals unchanged on both instantiations.
* The B2-CCO/native failing-item set (ACQ-08, ACQ-10, ACQ-11, ACQ-12,
  ACQ-19) is unchanged, so the paper's cluster-diagnosis distribution
  `I=0 / II=1 / III=3 / IV=1` (Table 4) carries over.
* IRR κ / α figures unchanged — they are computed against the R1
  pre-revision baseline and remain the honest measure of pre-IRR
  agreement.

**Version bump:** the reproduction package is tagged **v1.1.0** for
the post-IRR revision. v1.0.0 (Zenodo DOI 10.5281/zenodo.20074688)
remains the state of the package as reported at IRR-freeze; v1.1.0
supersedes it for the paper's Table 3 / Table 4 numbers.

