# Tutorial — Authoring a Minimal DMFO-Conformant Profile

This walkthrough builds a minimal DMFO-conformant profile from
scratch. It is the companion of the formal five-step procedure in
[`docs/specifications/PROFILE_AUTHORING.md`](specifications/PROFILE_AUTHORING.md);
where the procedure is a checklist, this file is a step-by-step
narrative.

By the end of the tutorial you will have a working
`profiles/minimal-example/` directory containing a TBox, an ABox, and
SHACL shapes; you will have run the conformance validator four times
(after each meaningful step) and seen it move from *NON-CONFORMANT*
to *CONFORMANT*; and you will have seen a SPARQL query resolve the
five bridges A2–A6 on your own data.

The scenario is intentionally small: a fictional *asset-tracking*
domain with one identity class (`ex:Asset`), one state class
(`ex:Deployed`), one activity (`ex:Installation`), one observation
(`ex:StatusReport`), one situation class (`ex:GovernanceContext`), and
one location class (`ex:Site`). This is enough to exercise all five
bridges once.

## Prerequisites

```bash
conda env create -f environment.yml   # or: pip install rdflib pyshacl owlrl
conda activate dmfo
bash validation/scripts/fetch_imports.sh
```

## Step 0 — Create the directory

```bash
mkdir -p profiles/minimal-example
cd profiles/minimal-example
```

The profile lives in three files:

- `minex-tbox.ttl` — anchor bindings (subclass axioms only).
- `minex-abox.ttl` — instance data exercising every bridge.
- `minex-shapes.ttl` — profile-level SHACL constraints (optional but
  recommended for deployment).

## Step 1 — Skeleton TBox with imports

Create `minex-tbox.ttl`:

```turtle
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix ex:   <https://w3id.org/dmfo/profiles/minimal-example#> .

<https://w3id.org/dmfo/profiles/minimal-example>
    a owl:Ontology ;
    rdfs:label "DMFO minimal-example profile" ;
    owl:imports <https://w3id.org/dmfo> .
```

Run the validator:

```bash
python validation/scripts/conformance_validator.py profiles/minimal-example
```

Expected: **NON-CONFORMANT** — no domain classes bind into any slot
yet. The report at `validation/results/conformance_minimal-example.json`
tells you exactly which slots are empty.

## Step 2 — Bind Identity + State (mandatory slots)

Extend `minex-tbox.ttl` with the two mandatory bindings:

```turtle
@prefix dmfo: <https://w3id.org/dmfo#> .

ex:Asset      a owl:Class ;
              rdfs:subClassOf dmfo:TimeVaryingEntity ;
              rdfs:label "Asset (physical tracked object)" .

ex:Deployed   a owl:Class ;
              rdfs:subClassOf dmfo:Manifestation ;
              rdfs:label "Deployed state" .
```

Re-run the validator. Expected: still **NON-CONFORMANT**, but the
report now lists only the optional slots as unbound. A1 (joint
Manifestation typing) is entailed by the import; A2 (identity ↔ state
projection) becomes available on any `ex:Deployed` individual through
`dmfo:manifestationOf`.

## Step 3 — Bind the four optional slots

For each of Activity / Evidence / Context / Location, add one domain
class:

```turtle
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix dul:  <http://www.ontologydesignpatterns.org/ont/dul/DUL.owl#> .
@prefix geo:  <http://www.opengis.net/ont/geosparql#> .

ex:Installation      a owl:Class ; rdfs:subClassOf prov:Activity .
ex:StatusReport      a owl:Class ; rdfs:subClassOf sosa:Observation .
ex:GovernanceContext a owl:Class ; rdfs:subClassOf dul:Situation .
ex:MaintenanceRegime a owl:Class ; rdfs:subClassOf dul:Description .
ex:Site              a owl:Class ; rdfs:subClassOf geo:Feature .
```

Re-run the validator. Expected: **CONFORMANT** on the TBox side —
(A1)–(A6) are all now available to any ABox using these classes.
`validation/results/conformance_minimal-example.json` shows every
axiom `PASS`.

## Step 4 — Write a minimal ABox exercising the bridges

Create `minex-abox.ttl`:

```turtle
@prefix ex:   <https://w3id.org/dmfo/profiles/minimal-example#> .
@prefix inst: <https://w3id.org/dmfo/profiles/minimal-example/example#> .
@prefix dmfo: <https://w3id.org/dmfo#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix dul:  <http://www.ontologydesignpatterns.org/ont/dul/DUL.owl#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

inst:Asset_001         a ex:Asset ;
                       dmfo:hasIdentifier "TAG-000001" .

inst:M_Deployed_001    a ex:Deployed, prov:Entity, dul:Event,
                         sosa:FeatureOfInterest ;
                       dmfo:manifestationOf       inst:Asset_001 ;
                       dmfo:stateWasGeneratedBy   inst:Install_001 ;
                       dmfo:evidencedBy           inst:Report_001 ;
                       dmfo:manifestationTimestamp
                           "2026-05-01T09:00:00Z"^^xsd:dateTimeStamp .

inst:Install_001       a ex:Installation ;
                       prov:startedAtTime "2026-05-01T09:00:00Z"^^xsd:dateTimeStamp .

inst:Report_001        a ex:StatusReport ;
                       sosa:hasFeatureOfInterest inst:M_Deployed_001 .

inst:Sit_001           a ex:GovernanceContext ;
                       dul:hasSetting  inst:M_Deployed_001 ;
                       dmfo:governedBy inst:Regime_A ;
                       dmfo:situatedAt inst:Yard_A .

inst:Regime_A          a ex:MaintenanceRegime .
inst:Yard_A            a ex:Site .
```

Run the validator once more; add a `--json` for the machine-readable
report:

```bash
python validation/scripts/conformance_validator.py profiles/minimal-example --json
```

Expected: **CONFORMANT: YES**. SHACL passes trivially — there are no
profile-level shapes yet — and A1–A6 all resolve on the single
Manifestation individual.

## Step 5 — Optional: profile-level SHACL

Create `minex-shapes.ttl` for a deployment-time constraint. Example:
every `ex:Deployed` must carry a `dmfo:manifestationTimestamp`.

```turtle
@prefix sh:   <http://www.w3.org/ns/shacl#> .
@prefix ex:   <https://w3id.org/dmfo/profiles/minimal-example#> .
@prefix dmfo: <https://w3id.org/dmfo#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:DeployedShape a sh:NodeShape ;
    sh:targetClass ex:Deployed ;
    sh:property [
        sh:path     dmfo:manifestationTimestamp ;
        sh:datatype xsd:dateTimeStamp ;
        sh:minCount 1 ;
        sh:severity sh:Violation ;
        sh:message  "Every Deployed state must carry a timestamp." ;
    ] .
```

Re-run the validator. Expected: still **CONFORMANT**; the SHACL block
now reports one shape actively enforced.

## Step 6 — Query one of the bridges

Copy an ACQ query template and re-target it against your example
namespace:

```sparql
PREFIX dmfo: <https://w3id.org/dmfo#>
PREFIX ex:   <https://w3id.org/dmfo/profiles/minimal-example#>

SELECT ?asset ?state ?activity WHERE {
    ?state a ex:Deployed ;
           dmfo:manifestationOf     ?asset ;
           dmfo:stateWasGeneratedBy ?activity .
}
```

Run against the loaded profile (any Turtle-aware SPARQL engine; Jena,
rdflib, or Apache Fuseki). Expected: one row —
`(inst:Asset_001, inst:M_Deployed_001, inst:Install_001)`.

At this point the minimal profile answers a Class-II ACQ end-to-end.
Extending it toward Class-III is a matter of writing multi-hop SPARQL
patterns over the same bridges; the maritime and food profiles at
[`profiles/maritime/`](../profiles/maritime/) and
[`profiles/food/`](../profiles/food/) are the reference implementations
of that step.

## Where to go next

- [`docs/specifications/PROFILE_AUTHORING.md`](specifications/PROFILE_AUTHORING.md)
  — the compact five-step reference procedure this tutorial expands.
- [`docs/appendix-C-examples.md`](appendix-C-examples.md) §C.2–§C.4 —
  the abstract pattern, plus the maritime and food bindings, in full.
- [`acqs/queries/dmfo/`](../acqs/queries/dmfo/) — the 20-ACQ SPARQL
  bodies; adapt them to your namespace for a full workload against
  your profile.
- [`validation/scripts/conformance_validator.py`](../validation/scripts/conformance_validator.py)
  — the validator source, if you need to understand what "CONFORMANT"
  means in mechanical detail.
