# Appendix C — Per-Framework Result Matrix, Worked Examples and Component-Necessity Matrix

This appendix consolidates the per-framework ACQ result matrix
referenced by the paper's `\ref{tbl:matrix}` caption, the worked-example
material of §3.2–§3.3, and the component-necessity matrix referenced by
§4.3. It is split into:

* **C.1** — Per-framework result matrix (DMFO / B1 / B2-CCO/sosa /
  B2-CCO/native).
* **C.2** — Abstract pattern (one Manifestation, all five bridges).
* **C.3** — Maritime-profile binding (full Turtle, sample ABox).
* **C.4** — Food-traceability profile binding (full Turtle, sample
  ABox).
* **C.5** — Identity-derivation pattern: split.
* **C.6** — Identity-derivation pattern: merge.
* **C.7** — Strictest-applicable-obligation composition.
* **C.8** — Component-necessity matrix (per module/bridge × per ACQ).

The full ABoxes are in `profiles/maritime/mar-abox.ttl` and
`profiles/food/food-abox.ttl`; the excerpts below reproduce only the
load-bearing fragments.

---

## C.1 — Per-framework result matrix

The numbers below are the result of
`bash validation/scripts/run_queries.sh` +
`bash validation/scripts/b2cco-run-acqs.sh` on a clean checkout. The
full ACQ texts and source-clause pointers are in
[`acqs/catalogue.md`](../acqs/catalogue.md); this section reports the
per-framework outcome plus the ADR-keyed diagnosis for each B2-CCO gap.

Legend:
* ✓ — answerable (semantically complete result)
* ◑ — semantically shifted answer (rows > 0 but classification
  `(c)` or `(b/c)` per Paper §4.2 strict rubric)
* ✗ — not answerable / no result
* `(d)` — *known* not expressible under the relevant translation rule

| ACQ | Class | DMFO | B1 | B2-CCO/sosa | B2-CCO/native | B2 diagnosis (ADR) |
|---|---|---|---|---|---|---|
| ACQ-01   | I   | ✓ | ✓ | ✓ | ✓ | ADR-001 |
| ACQ-02   | I   | ✓ | ✓ | ✓ | ✓ | ADR-001+003a |
| ACQ-03  | II  | ✓ | ✓ | ✓ | ✓ | ADR-001 |
| ACQ-04  | II  | ✓ | ✗ | ✓ | ✓ | ADR-002 |
| ACQ-05  | II  | ✓ | ✗ | ✓ | ✓ | ADR-003a / 003b |
| ACQ-06  | II  | ✓ | ✗ | ✓ | ✓ | ADR-005 |
| ACQ-07  | II  | ✓ | ✗ | ✓ | ✓ | ADR-004 |
| ACQ-08  | II  | ✓ | ✗ | ✓ | ✗ `(d)` | ADR-003b (no SOSA → no observed-property quality) |
| ACQ-09 | III | ✓ | ✗ | ✓ | ✓ | ADR-001+002 |
| ACQ-10 | III | ✓ | ✗ | ◑ `(b/c)` | ◑ `(b/c)` | ADR-004 |
| ACQ-11 | III | ✓ | ✗ | ✓ | ✗ `(d)` | ADR-003b (no sensor concept in CCO) |
| ACQ-12 | III | ✓ | ✗ | ✗ `(d)` | ✗ `(d)` | ADR-002 (no PROV-O qualified usage / hadRole) |
| ACQ-13 | II  | ✓ | ✓ | ✓ | ✓ | ADR-006 (act-mediated derivation) |
| ACQ-14 | III | ✓ | ✗ | ✓ | ✓ | ADR-004+005 |
| ACQ-15 | III | ✓ | ✗ | ✓ | ✓ | ADR-002+005 |
| ACQ-16 | III | ✓ | ✗ | ✓ | ✓ | ADR-006 (transitive Act chain) |
| ACQ-17  | IV  | ✓ | ✓ | ✓ | ✗ `(d)` | ADR-003b |
| ACQ-18  | IV  | ✓ | ✓ | ✓ | ✓ | ADR-002 |
| ACQ-19  | IV  | ✓ | ✓ | ◑ `(c)`   | ◑ `(c)`   | ADR-007 (F3-prohibited typed scheme) |
| ACQ-20  | IV  | ✓ | ✓ | ✓ | ✓ | ADR-004 |

Score (strict rubric, identical on both instantiations):

| Framework | Total | by class (I / II / III / IV) |
|---|---|---|
| DMFO              | **20 / 20** | 2 / 7 / 7 / 4 |
| B1 (DMFO − A1–A6) | **8 / 20**  | 2 / 2 / 0 / 4 |
| B2-CCO/sosa       | **17 / 20** | 2 / 7 / 5 / 3 |
| B2-CCO/native     | **15 / 20** | 2 / 6 / 4 / 3 |

The five ACQs that B2-CCO/native fails are the same set on both
profiles (II-06, III-02, III-03, III-04, IV-03); the paper's Table
`\ref{tbl:cluster}` distribution `I=0 / II=1 / III=3 / IV=1` therefore
applies to both instantiations.

Source JSONs:

* DMFO: `validation/results/queries_{maritime,food}.json`,
  `validation/results/ablation_{maritime,food}.json`
* B2-CCO: `validation/b2-cco/results/b2-cco-results-{maritime,food}{,-native}.json`,
  `validation/b2-cco/results/comparison-dmfo-vs-b2cco-*.csv`

### C.1.1 Reproducing the matrix

```bash
# 1. DMFO + B1
bash validation/scripts/run_queries.sh

# 2. B2-CCO (sosa + native variants)
bash validation/scripts/b2cco-run-acqs.sh

# 3. Render the matrix
python validation/scripts/perf-final-table2.py        # writes JSON
```

The strict-rubric scoring is implemented by `status_for(rows,
classification)` in `validation/scripts/b2cco-run-acqs.sh`; the
diagnosis ADR pointer is propagated through `META_BASE` /
`VARIANT_OVERRIDES`. The B1 ablation strips the six bridge axioms by
triple shape (see `strip_a1_a6` in
`validation/scripts/run_all_acqs.py`); the same 20 ACQ files are
re-evaluated on the stripped graph.

---

## C.2 — Abstract pattern: one Manifestation, all five bridges

```turtle
@prefix dmfo: <https://w3id.org/dmfo#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix dul:  <http://www.ontologydesignpatterns.org/ont/dul/DUL.owl#> .
@prefix geo:  <http://www.opengis.net/ont/geosparql#> .
@prefix ex:   <https://w3id.org/dmfo/example#> .

ex:Entity_001     a dmfo:TimeVaryingEntity ;
                  dmfo:hasIdentifier "ID-001" .

ex:M_InYard       a dmfo:Manifestation, prov:Entity, dul:Event,
                    sosa:FeatureOfInterest ;
                  dmfo:manifestationOf       ex:Entity_001 ;          # A2
                  dmfo:stateWasGeneratedBy   ex:Activity_Arrival ;    # A5
                  dmfo:evidencedBy           ex:Observation_AIS ;     # A3
                  dmfo:manifestationTimestamp "2026-04-15T08:30:00Z"^^xsd:dateTimeStamp .

ex:Sit_001        a dul:Situation ;
                  dul:hasSetting             ex:M_InYard ;
                  dmfo:governedBy            ex:Regime_ISPS ;         # A4
                  dmfo:situatedAt            ex:Zone_Yard1 .          # A6

ex:Activity_Arrival a prov:Activity .
ex:Observation_AIS  a sosa:Observation ;
                    sosa:hasFeatureOfInterest ex:M_InYard .
ex:Regime_ISPS      a dul:Description .
ex:Zone_Yard1       a geo:Feature .
```

This nine-statement pattern triggers all five bridges (A2 through A6).
A1 is satisfied implicitly by `ex:M_InYard a dmfo:Manifestation,
prov:Entity, dul:Event, sosa:FeatureOfInterest` (the joint typing
required by the anchor sub-class axiom).

The corresponding SPARQL — "what activity generated the in-yard
state of ID-001 under what regime, in which zone, evidenced by
what observation?" — traverses A2 + A3 + A4 + A5 + A6 in one go.
This is the maximal Class-III ACQ and is structurally equivalent
to ACQ-15 (air-record visibility, IATA ONE Record).

---

## C.3 — Maritime-profile binding (excerpt)

Full source: [`profiles/maritime/mar-tbox.ttl`](../profiles/maritime/mar-tbox.ttl)
+ [`profiles/maritime/mar-abox.ttl`](../profiles/maritime/mar-abox.ttl).

### TBox (slot bindings)

```turtle
mar:Container             rdfs:subClassOf dmfo:TimeVaryingEntity .
mar:InYard                rdfs:subClassOf dmfo:Manifestation .
mar:CraneTransfer         rdfs:subClassOf prov:Activity .
mar:ISPSZone              rdfs:subClassOf geo:Feature .
mar:Observation_AIS       rdfs:subClassOf sosa:Observation .
mar:CustodyTransferSituation
                          rdfs:subClassOf dul:Situation .
mar:RegulatedZone         rdfs:subClassOf dul:Description .
mar:CargoLot              rdfs:subClassOf dmfo:TimeVaryingEntity .
mar:DeconsolidationActivity rdfs:subClassOf prov:Activity .
```

Each binding pins one anchor class. The profile remains a
*conservative extension* of the DMFO core because the bindings only
*sub-class* anchor classes; no new bridge property is introduced
(F3-equivalent prohibition).

### ABox (port-call sequence, abridged)

```turtle
ex:CTU_1234           a mar:Container ;
                      dmfo:hasIdentifier "CSQU3054383" ;       # GS1 SSCC

ex:CraneTransfer_002  a mar:CraneTransfer ;
                      prov:startedAtTime "2026-04-15T08:30:00Z"^^xsd:dateTimeStamp ;
                      prov:endedAtTime   "2026-04-15T08:42:00Z"^^xsd:dateTimeStamp ;
                      prov:wasAssociatedWith ex:Operator_HHLA .

ex:M_InYard_002       a mar:InYard ;
                      dmfo:manifestationOf      ex:CTU_1234 ;
                      dmfo:stateWasGeneratedBy  ex:CraneTransfer_002 ;
                      dmfo:evidencedBy          ex:AISObs_002 ;
                      dmfo:manifestationTimestamp "2026-04-15T08:42:00Z"^^xsd:dateTimeStamp .

ex:Sit_002            a mar:CustodyTransferSituation ;
                      dul:hasSetting   ex:M_InYard_002 ;
                      dmfo:governedBy  ex:ISPS_Regime_HamburgPort ;
                      dmfo:situatedAt  ex:ISPS_Zone_HamburgYard1 .
```

This fragment exercises ACQ-03 through ACQ-15 once.

LCL deconsolidation (one cargo lot split into three sub-cargo-lots)
is in the full file; it activates ACQ-13 + ACQ-16.

---

## C.4 — Food-traceability profile binding (excerpt)

Full source: [`profiles/food/food-tbox.ttl`](../profiles/food/food-tbox.ttl)
+ [`profiles/food/food-abox.ttl`](../profiles/food/food-abox.ttl).

### TBox (slot bindings)

```turtle
food:Batch              rdfs:subClassOf dmfo:TimeVaryingEntity .
food:KDE                rdfs:subClassOf dmfo:Manifestation .   # KDE = Key Data Element
food:CTE                rdfs:subClassOf prov:Activity .        # CTE = Critical Tracking Event
food:FSMARecord         rdfs:subClassOf sosa:Observation .
food:TraceabilityRegime rdfs:subClassOf dul:Description .
```

Per FDA FSMA-204 the two relevant constructs are KDE (state record)
and CTE (the activity that generated the KDE) — they map cleanly
onto Manifestation and Activity, with A5 connecting them.

### ABox (split + merge sequence, abridged)

```turtle
ex:Batch_FB001       a food:Batch ;
                     dmfo:hasIdentifier "GTIN-04012345-LOT-2026-001" .

ex:Split_001         a prov:Activity, dmfo:SplitSourceIdentity ;
                     prov:used                  ex:Batch_FB001 ;
                     prov:startedAtTime         "2026-04-15T10:00:00Z"^^xsd:dateTimeStamp .

ex:SubBatch_FB001a   a food:Batch ;
                     prov:wasDerivedFrom        ex:Batch_FB001 ;
                     prov:wasGeneratedBy        ex:Split_001 ;
                     dmfo:hasIdentifier         "GTIN-04012345-LOT-2026-001-A" .

ex:KDE_002a          a food:KDE ;
                     dmfo:manifestationOf       ex:SubBatch_FB001a ;
                     dmfo:stateWasGeneratedBy   ex:CTE_Split_001 ;
                     dmfo:evidencedBy           ex:FSMARecord_002a .
```

A merge mirror exists with `dmfo:MergeSourceIdentity` and three input
sub-batches converging into one output batch.

The deliberate governance gap (one FSMA record without
`dmfo:governedBy`) lives in the full ABox and ensures ACQ-20
returns ≥ 1 row.

---

## C.5 — Split pattern (abstract)

```turtle
ex:Source_A     a dmfo:TimeVaryingEntity .

ex:Split_AC     a prov:Activity, dmfo:SplitSourceIdentity ;
                prov:used  ex:Source_A .

ex:Derived_A1   a dmfo:TimeVaryingEntity ;
                prov:wasDerivedFrom  ex:Source_A ;
                prov:wasGeneratedBy  ex:Split_AC .

ex:Derived_A2   a dmfo:TimeVaryingEntity ;
                prov:wasDerivedFrom  ex:Source_A ;
                prov:wasGeneratedBy  ex:Split_AC .
```

Acyclicity of `prov:wasDerivedFrom` is enforced by SHACL
(`shapes/identity-deriv-shapes.ttl`). OWL alone cannot exclude
cycles under open-world.

## C.6 — Merge pattern (abstract)

```turtle
ex:Merge_BCD    a prov:Activity, dmfo:MergeSourceIdentity ;
                prov:used  ex:Source_B, ex:Source_C, ex:Source_D .

ex:Merged_X     a dmfo:TimeVaryingEntity ;
                prov:wasDerivedFrom  ex:Source_B, ex:Source_C, ex:Source_D ;
                prov:wasGeneratedBy  ex:Merge_BCD .
```

The `prov:wasDerivedFrom` set carries the merge fan-in; the
`prov:wasGeneratedBy` chain is single (one merge activity per output).

---

## C.7 — Strictest-applicable-obligation composition

Two regimes simultaneously apply to one situation. The "strictest"
obligation is computed by SHACL (or by SPARQL aggregation):

```turtle
ex:Sit_X            a dul:Situation ;
                    dmfo:governedBy  ex:RegimeA, ex:RegimeB .

ex:RegimeA          a dul:Description ;
                    ex:requiresClearanceWithin "PT24H"^^xsd:duration .

ex:RegimeB          a dul:Description ;
                    ex:requiresClearanceWithin "PT4H"^^xsd:duration .
```

```sparql
SELECT ?sit (MIN(?dur) AS ?strictest)
WHERE {
    ?sit  a            dul:Situation ;
          dmfo:governedBy   ?regime .
    ?regime ex:requiresClearanceWithin ?dur .
}
GROUP BY ?sit
```

The shape-level form (SHACL) instantiates this pattern with a
`sh:SPARQLConstraint` that fires when the strictest requirement is
violated by the manifestation timestamp. Full shape body in
`profiles/maritime/mar-shapes.ttl`.

---

## C.8 — Component-necessity matrix

For every DMFO module/bridge, this table records which ACQs require
it. ✓ = the ACQ becomes unanswerable when the row component is
removed (B1-style ablation, restricted to that single component).

| Component                       | ACQ-01 | I-02 | II-01 | II-02 | II-03 | II-04 | II-05 | II-06 | III-01 | III-02 | III-03 | III-04 | III-05 | III-06 | III-07 | III-08 | IV-01 | IV-02 | IV-03 | IV-04 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| `dmfo:TimeVaryingEntity` (Identity anchor) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `dmfo:Manifestation` (State anchor, A1)    |   |   | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |   | ✓ |
| **A2** `dmfo:manifestationOf`              |   | ✓ | ✓ |   |   |   |   |   | ✓ | ✓ | ✓ |   | ✓ | ✓ | ✓ | ✓ |   |   |   |   |
| **A3** `dmfo:evidencedBy`                  |   |   |   |   | ✓ |   |   | ✓ |   |   | ✓ |   |   |   |   |   | ✓ |   |   |   |
| **A4** `dmfo:governedBy`                   |   |   |   |   |   |   | ✓ |   |   | ✓ |   |   |   | ✓ |   |   |   |   |   | ✓ |
| **A5** `dmfo:stateWasGeneratedBy`          |   |   |   | ✓ |   |   |   |   | ✓ |   |   | ✓ |   |   | ✓ | ✓ |   | ✓ |   |   |
| **A6** `dmfo:situatedAt`                   |   |   |   |   |   | ✓ |   |   |   |   |   |   |   | ✓ | ✓ |   |   |   |   |   |
| Identity-derivation module                  |   |   |   |   |   |   |   |   |   |   |   |   | ✓ |   |   | ✓ |   |   |   |   |
| `dmfo:hasIdentifier` (datatype)             | ✓ | ✓ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | ✓ |   |

**Reading.** Removing the State anchor (A1) breaks 18/20 ACQs. A2 alone
breaks 10/20. The most-localised bridge is A6 (3/20). Identity-derivation
is needed only for ACQ-13 and ACQ-16, but those two are
otherwise unanswerable. Every column has at least one ✓ (no ACQ is
trivial); every row has at least two ✓ (no component is unused) —
this is the **necessity** part of "component necessity".

The matrix is regenerated as JSON by
`validation/scripts/run_all_acqs.py --component-matrix` (planned;
current matrix above is the hand-curated reference).

---

## Cross-reference to paper

* §3.2 worked example → C.2.
* §3.3 identity-derivation → C.5 + C.6.
* §4.2 Table `\ref{tbl:matrix}` (per-framework results) → C.1.
* §4.3 component-necessity statement → C.8.
* §4.4 profile authoring → [`docs/specifications/PROFILE_AUTHORING.md`](specifications/PROFILE_AUTHORING.md).
