# ACQ Catalog (20 Anchor Competence Questions)

The ACQ catalog is the empirical workload of Paper §4.2. Each ACQ was
derived from one of thirteen internationally standardised catalogs
through the four-step procedure of Paper §4.2:

1. **Identification** of requirements concerning persistently
   identifiable, state-varying entities.
2. **Reformulation** as framework-level questions.
3. **Dimensional assignment** (which slots / bridges does the question
   traverse?).
4. **Classification** by inferential complexity.

Saturation was reached after three consecutive standards yielded no new
(dimension, class) signature.

## Classification

| Class | Description | Bridges required | Count |
|---|---|---|---|
| I   | Identity-only lookup    | none / A2 only | 2 |
| II  | Single-bridge traversal | one of A2–A6, or a single module traversal (identity-derivation) | 7 |
| III | Multi-bridge traversal  | ≥ 2 of A1–A6   | 7 |
| IV  | Absence detection       | `FILTER NOT EXISTS` over a missing bridge | 4 |

Total: **20 ACQs**. See [`class-of.json`](class-of.json) for the
authoritative class attribution and
[`class-revisions.md`](class-revisions.md) for the revision history.

## Catalog

| ID | Class | Source standard | Bridges | File |
|---|---|---|---|---|
| ACQ-01   | I   | UN/CEFACT, GS1 EPCIS 2.0 | identity layer only | [identity_persistence](../../acqs/queries/dmfo/ACQ-01_identity_persistence.sparql) |
| ACQ-02   | I   | GS1 EPCIS 2.0 §6 (4-attribute) | A2 minimal | [epcis_4attribute](../../acqs/queries/dmfo/ACQ-02_epcis_4attribute.sparql) |
| ACQ-03  | II  | ISO 22005, GS1 EPCIS 2.0 | A2 | [state_history](../../acqs/queries/dmfo/ACQ-03_state_history.sparql) |
| ACQ-04  | II  | PROV-O, IATA ONE Record | A5 | [state_to_activity](../../acqs/queries/dmfo/ACQ-04_state_to_activity.sparql) |
| ACQ-05  | II  | SOSA/SSN, ISO 8000-61 | A3 | [state_to_evidence](../../acqs/queries/dmfo/ACQ-05_state_to_evidence.sparql) |
| ACQ-06  | II  | GeoSPARQL 1.1, IMO ISPS | A6 | [situation_to_zone](../../acqs/queries/dmfo/ACQ-06_situation_to_zone.sparql) |
| ACQ-07  | II  | DUL/DnS, EU Reg. 178/2002 | A4 | [situation_to_regime](../../acqs/queries/dmfo/ACQ-07_situation_to_regime.sparql) |
| ACQ-08  | II  | ISO 8000-61, SOSA/SSN | A3 | [observation_quality](../../acqs/queries/dmfo/ACQ-08_observation_quality.sparql) |
| ACQ-09 | III | PROV-O, IATA ONE Record | A2 + A5 | [state_activity_agent](../../acqs/queries/dmfo/ACQ-09_state_activity_agent.sparql) |
| ACQ-10 | III | WCO, EU UCC, IMO ISPS | A2 + A4 | [state_situation_regime](../../acqs/queries/dmfo/ACQ-10_state_situation_regime.sparql) |
| ACQ-11 | III | SOSA/SSN, ISO 8000-61, FAIR | A2 + A3 | [state_evidence_sensor](../../acqs/queries/dmfo/ACQ-11_state_evidence_sensor.sparql) |
| ACQ-12 | III | PROV-O, GS1 EPCIS BizSteps | A5 + PROV chain | [causal_antecedent](../../acqs/queries/dmfo/ACQ-12_causal_antecedent.sparql) |
| ACQ-13 | II  | FDA FSMA Rule 204, ISO 22005 | identity-deriv | [identity_split_chain](../../acqs/queries/dmfo/ACQ-13_identity_split_chain.sparql) |
| ACQ-14 | III | WCO, EU UCC, EU ICS2 | A2 + A4 + A6 | [customs_consistency](../../acqs/queries/dmfo/ACQ-14_customs_consistency.sparql) |
| ACQ-15 | III | IATA ONE Record, UN/CEFACT MMT | A2 + A5 + A6 | [air_record_visibility](../../acqs/queries/dmfo/ACQ-15_air_record_visibility.sparql) |
| ACQ-16 | III | FDA FSMA Rule 204 | A2 + A5 + identity-deriv | [fsma_traceability](../../acqs/queries/dmfo/ACQ-16_fsma_traceability.sparql) |
| ACQ-17  | IV  | ISO 8000-61, FAIR | A3 negation | [evidence_gap](../../acqs/queries/dmfo/ACQ-17_evidence_gap.sparql) |
| ACQ-18  | IV  | PROV-O, IATA ONE Record | A5 negation | [causal_gap](../../acqs/queries/dmfo/ACQ-18_causal_gap.sparql) |
| ACQ-19  | IV  | FAIR (F1) | identity layer + NOT EXISTS | [identifier_scheme_gap](../../acqs/queries/dmfo/ACQ-19_identifier_scheme_gap.sparql) |
| ACQ-20  | IV  | EU Reg. 178/2002, FDA FSMA 204 | A4 negation | [governance_gap](../../acqs/queries/dmfo/ACQ-20_governance_gap.sparql) |

## Inter-rater reliability

The full pre-registered protocol (sample seed, annotator briefing,
adjudication procedure, κ / α thresholds) is in
[`irr/PLAN.md`](irr/PLAN.md) and will be executed before the
camera-ready release. The submitted version is single-annotator.

## Reproducing the ACQ run

```bash
python validation/scripts/run_all_acqs.py --all
```

Outputs:

* `validation/results/queries_maritime.json`  — per-ACQ row counts on
  the maritime instantiation.
* `validation/results/queries_food.json` — same for food.
* `validation/results/ablation_maritime.json` — DMFO vs. B1 ablation.
* `validation/results/ablation_food.json` — same for food.
