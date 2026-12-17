# DMFO — A Modular Alignment Architecture for Situationally Interpretable State Representations

> **Reproduction package** for the paper *"DMFO: A Modular Alignment
> Architecture for Situationally Interpretable State Representations"*.
>
> **Version:** 1.3.0 (December 2026)
**License:** code [Apache-2.0](LICENSE.txt) · ontology & data [CC BY 4.0](LICENSE-DATA.txt)
> **OWL profile:** OWL 2 DL / SROIQ(D)

---

## What is DMFO?

DMFO is an **OWL 2 DL Ontology Design Pattern Network** in which a
*situation* decomposes into six dimensional slots — **Identity, State,
Location, Activity, Context, Evidence** — connected by typed bridge
relations. Each slot has an **anchor class**; domain ontologies bind to
those anchors via subclassing. Six **alignment axioms (A1)–(A6)** act
as conformance constraints that bind domain classes to imported W3C /
OGC vocabularies (PROV-O, SOSA/SSN, DUL/DnS, GeoSPARQL, OWL-Time) into
a cross-dimensional whole.

**Key claim** (Paper §1, §3): co-importing established vocabularies is
*necessary but not sufficient* for situational answerability. The
typed inter-dimensional bridges (A1)–(A6) are the *alignment layer* a
candidate ontology must explicitly commit to in order to expose
cross-dimensional query paths from a state assertion to its activity,
evidence, normative context, or institutional location.

DMFO contributes only **four classes** and **five object properties**;
all other slot anchors come from the imported vocabularies. The
contribution is the alignment layer, not new vocabulary.

| Class | Purpose |
|---|---|
| `dmfo:TimeVaryingEntity` | Identity anchor (TVE) |
| `dmfo:Manifestation` | State anchor — A1: jointly typed `prov:Entity ⊓ dul:Event ⊓ sosa:FeatureOfInterest` |
| `dmfo:SplitSourceIdentity` | Identity-derivation marker (split) |
| `dmfo:MergeSourceIdentity` | Identity-derivation marker (merge) |

| Property | Bridge | Axiom |
|---|---|---|
| `dmfo:manifestationOf` | Identity ↔ State | A2 |
| `dmfo:evidencedBy` | State ↔ Evidence | A3 (⊑ inverse `sosa:hasFeatureOfInterest`) |
| `dmfo:governedBy` | Context-internal | A4 (`dul:Situation` × `dul:Description`) |
| `dmfo:stateWasGeneratedBy` | State ↔ Activity | A5 (⊑ `prov:wasGeneratedBy`) |
| `dmfo:situatedAt` | Context ↔ Location | A6 (⊑ `geo:sfWithin`) |

---

## Repository structure

```
DMFO/
├── ontology/                # 8 modular DMFO TBox files + aggregated dmfo-full.ttl
│   ├── dmfo-base.ttl              ← O_base
│   ├── dmfo-identity.ttl          ← O_Id (dmfo:TimeVaryingEntity)
│   ├── dmfo-state.ttl             ← O_St + b(Id,St)  (A1, A2)
│   ├── dmfo-evidence.ttl          ← O_Ev + b(St,Ev)  (A3)
│   ├── dmfo-context.ttl           ← O_Co (A4 Context-internal)
│   ├── dmfo-activity.ttl          ← O_Act + b(St,Act)(A5)
│   ├── dmfo-location.ttl          ← O_Lo + b(Co,Lo)  (A6)
│   ├── dmfo-identity-deriv.ttl    ← O_identity-deriv (split/merge)
│   ├── dmfo-full.ttl              ← all-modules import
│   ├── catalog-v001.xml           ← Protégé catalog
│   └── imports/                   ← cached W3C / OGC vocabularies
│
├── profiles/                # the two paper instantiations + agricultural profile
│   ├── maritime/                  ← Instantiation I  (port-call IMO FAL.5)
│   │   ├── mar-tbox.ttl
│   │   ├── mar-abox.ttl
│   │   └── mar-shapes.ttl
│   ├── food/                      ← Instantiation II (FDA FSMA-204 KDE/CTE)
│   │   ├── food-tbox.ttl
│   │   ├── food-abox.ttl
│   │   └── food-shapes.ttl
│   └── agri/                      ← agricultural profile, see its README
│       ├── agri-tbox.ttl
│       ├── agri-abox.ttl
│       ├── agri-shapes.ttl
│       ├── agri-tests.ttl         ← boundary fixtures
│       ├── evaluate.py            ← CQs, tests, SHACL, baselines, runs
│       └── expected-results.json, results.json, derived.ttl
│
├── shapes/                  # DMFO core SHACL shapes
│   ├── dmfo-core-shapes.ttl       ← (A1)–(A6) conformance
│   └── identity-deriv-shapes.ttl  ← acyclicity of prov:wasDerivedFrom
│
├── validation/
│   ├── scripts/                  ← single canonical script folder
│   │   ├── validate_kb.py               ← syntax + bridge-GCI check
│   │   ├── conformance_validator.py     ← A1–A6 + SHACL conformance
│   │   ├── locality_check.py            ← top-locality classification
│   │   ├── run_all_acqs.py              ← ACQ catalog + B1 ablation
│   │   ├── run_hermit_reasoner.py       ← HermiT TBox+ABox reasoning
│   │   ├── run_queries.sh               ← end-to-end orchestrator
│   │   ├── fetch_imports.sh             ← downloads imported vocabs
│   │   ├── perf-*.py                    ← closure / strip / RDFS-vs-OWL-RL benchmarks
│   │   ├── scale-benchmark*.py          ← rdflib scaling sweep (N ∈ {1…500})
│   │   ├── generate_scaled_abox.py      ← synthetic ABox generator
│   │   ├── b2cco-run-acqs.sh            ← B2-CCO baseline runner (sosa + native)
│   │   ├── b2cco-consistency-check.sh   ← HermiT/OWL-RL consistency on CCO
│   │   ├── b2cco-oops-check.sh          ← OOPS! pitfall scan
│   │   ├── b2cco-perf-benchmark.py      ← high-rep DMFO/CCO timing benchmark
│   │   └── jena-bench/                  ← Apache Jena Docker replication
│   │       ├── Dockerfile, JenaBenchmark.java, run-jena-scale.sh
│   │       └── queries-native-merged/   ← strict-CCO-native query overlay
│   ├── scale-test/               ← generated scaled ABoxes (N=1…500)
│   ├── results/                  ← reproduction-pipeline outputs
│   └── b2-cco/                   ← Common-Core-Ontologies baseline (B2 in paper §4)
│       ├── ontology/, abox/, vendor/cco-2.0/
│       ├── docs/                     ← ADRs, slot-mapping, manuscript inputs
│       └── results/                  ← B2-CCO ACQ + perf JSON + comparison CSVs
│
├── acqs/                       ← all 20 ACQs in one place (paper §4.2)
│   ├── catalogue.md                  ← ACQ catalog with source standard, class
│   ├── saturation-trace.md           ← per-standard new-signature trace
│   ├── queries/
│   │   ├── dmfo/                     ← ACQ-{I,II,III,IV}-*.sparql (20 files)
│   │   ├── b2-cco-sosa/              ← acq-NN-cco.rq (SOSA co-import variant)
│   │   ├── b2-cco-native/            ← strict-CCO-native overrides for 4 ACQs
│   │   ├── conformance/              ← A1.ask.rq … A6.ask.rq
│   │   └── ablation/B1, B2/          ← alignment-ablation specs
│   └── irr/                          ← IRR plan + delivery slot
│       ├── PLAN.md                   ← pre-registered protocol
│       └── README.md
│
├── docs/
│   ├── architecture/ARCHITECTURE.md     ← architectural deep dive
│   ├── architecture/MODULES.md          ← per-module reference
│   ├── specifications/ALIGNMENT_AXIOMS.md  ← A1–A6 formal spec (Manchester + Turtle + locality)
│   ├── specifications/PROFILE_AUTHORING.md ← 5-step profile-authoring guide
│   ├── appendix-A-formal.md            ← per-axiom Turtle, locality, imports
│   ├── appendix-B-scaling.md           ← N=1…500 scaling test
│   ├── appendix-C-examples.md          ← per-framework result matrix + worked examples + necessity matrix
│   └── DEVELOPER_GUIDE.md
│
├── visualization/
│   ├── visualize_abox.py            ← interactive vis.js graph (maritime + food)
│   └── results/                     ← `abox_{maritime,food}_<date>.html`
├── Dockerfile
├── environment.yml
├── CITATION.cff
└── .github/workflows/ci.yml
```

---

## Quickstart

### One-shot reproduction

```bash
docker build -t dmfo:1.3.0 .
docker run --rm -v "$PWD/validation/results:/work/validation/results" dmfo:1.3.0
```

The container runs the full pipeline (validate, conformance, locality,
SHACL, 20 ACQs + B1 ablation, optional HermiT) and writes results into
`validation/results/`.

### Local Python install

```bash
conda env create -f environment.yml
conda activate dmfo

bash validation/scripts/fetch_imports.sh           # cache W3C/OGC vocabs
python validation/scripts/validate_kb.py           # KB syntax + bridge-GCI check
python validation/scripts/conformance_validator.py profiles/maritime
python validation/scripts/conformance_validator.py profiles/food
python validation/scripts/conformance_validator.py profiles/agri
python validation/scripts/locality_check.py        # Theorem 2 reproduction
python validation/scripts/run_all_acqs.py --all    # 20 ACQs + B1 ablation
python profiles/agri/evaluate.py                   # agri profile evaluation
```

### Single SPARQL query

```bash
# rdflib (with OWL-RL closure already applied by the runner):
python validation/scripts/run_all_acqs.py --profile maritime

# or with Apache Jena ARQ (after running fetch_imports.sh):
arq --data ontology/dmfo-full.ttl \
    --data profiles/maritime/mar-tbox.ttl \
    --data profiles/maritime/mar-abox.ttl \
    --query acqs/queries/dmfo/ACQ-09_state_activity_agent.sparql
```

### Visualization

Render an interactive vis.js graph of the maritime **and** food ABoxes
(slot- and bridge-coloured, browser-side filters, presets per
alignment axiom):

```bash
python visualization/visualize_abox.py                 # both profiles → visualization/results/
python visualization/visualize_abox.py --profile food
python visualization/visualize_abox.py --profile maritime
```

### Protégé

1. `File → Open → ontology/dmfo-full.ttl` (the catalog points imports at
   the cached vocabs in `ontology/imports/`).
2. `Reasoner → HermiT 1.4 → Start Reasoner` — expected: consistent, 0
   unsatisfiable classes.
3. To inspect a profile: open `profiles/maritime/mar-tbox.ttl` (it
   imports `https://w3id.org/dmfo`).

---

## Reproduced results

Output of `python validation/scripts/run_all_acqs.py --all` with
`owlrl.OWLRL_Semantics` materialisation, against the synthetic ABoxes in
`profiles/`:

| Profile | DMFO | B1 | Δ |
|---|---|---|---|
| Maritime (Inst. I)  | 20 / 20 | 8 / 20 | 12 ACQs lost without (A1)–(A6) |
| Food (Inst. II)     | 20 / 20 | 8 / 20 | 12 ACQs lost without (A1)–(A6) |

Both instantiations score 20/20 because the maritime ABox includes
the LCL deconsolidation pattern (UN/CEFACT MMT, IMO FAL.5/Circ.42 §3.5)
that exercises the same identity-derivation chain (ACQ-13 +
ACQ-16) as food's split/merge scenario.

Locality: per `python validation/scripts/locality_check.py`, two axioms
in `O_St + b(Id,St)` are definitional (A1, A2 — Paper Theorem 2(b)); all
other axioms are top-local (Theorem 2(a)).

Conformance: both maritime and food profiles pass A1–A6 ASK-checks +
SHACL validation against the DMFO core shapes.

KB metrics reproducing every count that appears in the paper —
`python validation/scripts/kb_metrics.py` writes
`validation/results/kb_metrics.json`. Headline numbers:

* **DMFO core**: 4 classes; 6 object properties = 5 bridges (A2–A6) +
  1 OWL-Time hook (`dmfo:hasManifestationTime`); 3 datatype
  properties; 162 raw triples.
* **Maritime ABox**: 171 asserted triples, 154 of them example-scoped
  (the delta of 17 is bnode-rooted RDF-list triples reachable only
  from inside those 154 subject IRIs — they are loaded into the
  reasoner and count toward the closure below); profile total
  (TBox + ABox) 267; profile + DMFO core 429; OWL-RL closure 1 207;
  RDFS closure 928.
* **Food ABox**: 112 asserted triples, 99 of them example-scoped
  (delta 13, same reason); profile total 183; profile + core 345;
  OWL-RL closure 992; RDFS closure 752.
* **B2-CCO closures** (same rdflib + OWL-RL / RDFS run as DMFO):
  sosa maritime 795 / 557; native maritime 789 / 551.
* **Aggregate** (DMFO core + both profiles, named-IRI counting):
  45 classes; 6 object properties (5 bridges A2–A6 + 1 OWL-Time hook);
  6 datatype properties; 612 raw triples; OWL-RL closure 1 701;
  RDFS closure 1 300.

Every number above is a field in `kb_metrics.json` — Table 2 in the
paper is derivable in full from this single artefact JSON.

The maritime accounting the paper caption of Table 2 and §4.2 cite is
*171 asserted ABox triples, 154 of them example-scoped*. The closure
columns (`OWL-RL 1 207`, `RDFS 928`) are computed over the full 171,
since bnode-rooted list triples are load-bearing under reasoning even
when they carry no example-namespace subject.

---

## Documentation

### Architecture & specification

- [Architecture deep dive](docs/architecture/ARCHITECTURE.md) — six
  slots, five bridges, alignment-layer claim, conservativity.
- [Module reference](docs/architecture/MODULES.md) — per-module signature,
  imports, axioms.
- [Alignment axioms (A1)–(A6)](docs/specifications/ALIGNMENT_AXIOMS.md)
  — Manchester syntax, Turtle, locality classification.
- [ACQ catalog](acqs/catalogue.md) — 20 ACQs with
  source standard, class, bridge dependency, expected outcome.
- [Profile authoring](docs/specifications/PROFILE_AUTHORING.md) —
  5-step reference procedure to author a new DMFO-conformant profile.
- [Profile authoring tutorial](docs/TUTORIAL_MINIMAL_PROFILE.md) —
  step-by-step walkthrough that builds a minimal profile from scratch
  and runs the conformance validator after each step.
- [Developer guide](docs/DEVELOPER_GUIDE.md) — how to extend, contribute,
  release.

### Paper appendices (consolidated)

- [Appendix A — Formal Properties](docs/appendix-A-formal.md) —
  per-axiom Turtle, OWL 2 DL construct table, decidability check,
  per-module locality classification, imports manifest with hashes.
- [Appendix B — Scaling test (N=1…500)](docs/appendix-B-scaling.md)
  — rdflib + Jena cross-engine replication, crossover analysis.
- [Appendix C — Per-framework result matrix, worked examples,
  component-necessity matrix](docs/appendix-C-examples.md) —
  DMFO / B1 / B2-CCO/sosa / B2-CCO/native per-ACQ results with
  ADR-keyed diagnosis; abstract pattern, maritime + food bindings,
  split/merge, strictest-applicable-obligation; per-component × per-ACQ
  necessity matrix.

### Methodology artefacts

- [TIMELINE.md](TIMELINE.md) — chronological development phases.
- [ACQ saturation trace](acqs/saturation-trace.md) —
  per-standard new-signature counts.
- [IRR plan](acqs/irr/PLAN.md) — pre-registered protocol.

### B2-CCO baseline

- [Faithful-Translation-Rule (F1–F5)](validation/b2-cco/docs/faithful-translation-rule.md)
- [SOSA × CCO integration](validation/b2-cco/docs/sosa-cco-integration.md)
- [ADRs 001–007](validation/b2-cco/docs/adr/) — one per slot,
  plus ADR-003a/b for the two evidence variants and ADR-007 for
  the F3-prohibited identifier-scheme property.

---

## License

This repository is dual-licensed to separate the software from the
ontology and data artifacts:

| Component                                   | License      | File          |
|---------------------------------------------|--------------|---------------|
| Source code (scripts, validators, runners)  | Apache-2.0   | [`LICENSE.txt`](LICENSE.txt) |
| Ontology modules, profiles, SHACL shapes, ACQ catalogue, ABoxes, benchmarks | CC-BY-4.0 | [`LICENSE-DATA.txt`](LICENSE-DATA.txt) |

In short: **code is Apache-2.0, the ontology and data artifacts are
CC-BY-4.0.** When reusing the ontology or data, please attribute via the
canonical citation below.

---

### Citation

> Redlich, J. C., Kloke, P., & Bosse, S. (2026). *DMFO: A Modular Alignment
> Architecture for Situationally Interpretable State Representations* (v1.2)
> [Software]. Zenodo. https://doi.org/10.5281/zenodo.20074687

Concept DOI (all versions): https://doi.org/10.5281/zenodo.20074687 ·
v1.0.0 version DOI: https://doi.org/10.5281/zenodo.20074688 ·
v1.1.0 version DOI: assigned on next Zenodo release.


---

## Contact

**Jan Christian Redlich** (corresponding) · jan.redlich@bonnsystems.com · Bonn Systems GmbH, Bonn, Germany
**Peter Kloke** · peter.kloke@bonnsystems.com · Bonn Systems GmbH, Bonn, Germany
**Sebastian Bosse** · sebastian.bosse@hhi.fraunhofer.de · Fraunhofer Heinrich-Hertz-Institut (HHI), Berlin, Germany

---

## Acknowledgment

This work was carried out within the projects **CritSupPort** and
**AgriFoodLoop**, funded by the German Federal Ministry of Research,
Technology and Space ([BMFTR](https://www.bmftr.bund.de/)) under grant
numbers 13N17742 and 01MN26010A, respectively. CritSupPort is funded
under the security research programme *Research for Civil Security*
([sifo.de](https://www.sifo.de/)), administered by the project
management agency VDI Technologiezentrum GmbH
([VDI TZ](https://vditz.de/)). AgriFoodLoop is funded within the
GreenTech Innovation Competition, administered by
[DLR Projektträger](https://www.dlr.de/pt/). The application domains
and use cases of both projects served as the basis for the validation
of the presented framework. The authors thank the consortium partners
as well as the project management agencies for their valuable
collaboration and support. We also thank the annotators of the
inter-rater-reliability study.

<p>
  <a href="https://www.bmftr.bund.de/">
    <img src="https://www.bmftr.bund.de/SiteGlobals/Frontend/Images/images/logo.svg?__blob=normal&v=7"
         alt="BMFTR" height="60">
  </a>
  &nbsp;&nbsp;
  <a href="https://www.critsupport.de/">
    <img src="https://www.critsupport.de/wp-content/uploads/2026/03/Logo-CritSupPort-1-scaled.png"
         alt="CritSupPort" height="60">
  </a>
  &nbsp;&nbsp;
  <img src="docs/logos/agrifoodloop.svg" alt="AgriFoodLoop" height="60">
</p>
