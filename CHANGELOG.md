# Changelog

All notable changes to this project are documented in this file.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning follows [Semantic Versioning](https://semver.org/).

---

## [1.3.0] – 2026-12-17 — Agricultural profile aligned with the GIL 2027 paper

### Changed

- `profiles/agri/evaluate.py`: baseline classification — a rewrite with an
  empty result now counts as "none" (B2: 10 same / 7 different / 5 none);
  E1 query time is printed, not stored.
- `profiles/agri/agri-tbox.ttl` (version IRI
  `https://w3id.org/dmfo/profiles/agri/1.3.0`), aligned with the GIL 2027
  paper:
  - English labels for every term the paper names (modes, result values,
    polarity, value and unit, periods, conditions, evidence and
    data-requirement properties); mode `akr:Geltend` is labelled "in
    force" instead of "applicable", which clashed with `akr:Anwendbar`;
  - comments on modes, procedures, polarity and conflict candidates match
    the paper (a conflict candidate comes from an explicit comparison
    rule, not from opposite polarity);
  - every class and property is declared; together with DMFO and its
    imports the profile passes the OWL 2 DL profile check of the OWL API,
    and HermiT finds core, profile, case, fixtures and derived
    assessments consistent when told to ignore `xsd:gYear` and
    `xsd:date`, which lie outside the OWL 2 datatype map;
  - new section "Domain vocabulary" declares the terms the case and the
    check procedures use (holding and field attributes, crop types,
    operation types as subclasses of `prov:Activity`, observation
    methods, frame parameters such as `akr:ef1`), each with domain, range
    and English label;
  - `akr:modus` may also describe a derivation run (domain
    `akr:Wertung ⊔ prov:Activity`); before, the runs in `derived.ttl`
    were implied to be assessments.

  The TBox has 412 instead of 205 triples; ABox, shapes, fixtures,
  expected results and all results are unchanged.
- `profiles/agri/agri-shapes.ttl`: messages of the scope and check-set
  shapes say "in force" for the mode.
- `profiles/agri/evaluate.py`: the GHG run is linked to the slurry
  operation by `prov:wasInformedBy` instead of `prov:used`; an operation
  is a `prov:Activity`, which PROV-O keeps disjoint from `prov:Entity`,
  so `derived.ttl` made the ontology inconsistent.
- `results.json` and `derived.ttl` regenerated; all result sets, tests
  and runs unchanged.
- Core module headers (`ontology/dmfo-*.ttl`): version IRIs 1.3.0 with
  `owl:priorVersion` 1.0.0, `owl:versionInfo` "1.3.0" in `dmfo-base.ttl`
  (release checklist, `docs/DEVELOPER_GUIDE.md`). No axiom changed.
- `w3id-submission/`: rewrite rules and README cover the `agri` profile.

### Fixed

- `ontology/dmfo-location.ttl`: `dmfo:situatedAt` is labelled "situated
  at"; the label "in zone" was left over from the rename of `inZone`.
- Core declarations required by OWL 2 DL for external vocabulary:
  `skos:scopeNote` and `dcterms:identifier` (`dmfo-identity.ttl`),
  `skos:closeMatch` (`dmfo-context.ttl`), `dcterms:modified`
  (`dmfo-base.ttl`). DMFO with its imports now passes the OWL 2 DL
  profile check of the OWL API; the remaining reports concern PROV-O
  itself.
- `w3id-submission/.htaccess`: the maritime profile resolves to
  `mar-tbox.ttl`; the generic rule pointed to `maritime-tbox.ttl`, which
  does not exist.

## [1.2.0] – 2026-10-31 — Agricultural profile

### Added

- **Agricultural profile** `profiles/agri/` (namespace
  `https://w3id.org/dmfo/profiles/agri#`, prefix `akr:`): TBox with six
  modelling decisions (D1–D6), a constructed field-year as ABox, SHACL
  shapes, boundary fixtures, expected result sets and `evaluate.py`,
  which runs the competency questions, boundary cases, SHACL
  validation, baselines, dependency analysis and derivation runs.
- CI runs the conformance check and the evaluation of the agri profile.

### Changed

- `validation/scripts/conformance_validator.py`: SHACL results of
  severity `sh:Info` no longer count as non-conformance; the agri
  check-set shape reports silent operation–frame pairs as Info.

## [1.0.0] – 2026-05-03 — Initial release

First public release of the DMFO reproduction package.

### Contents

- **Modular DMFO TBox** across eight files: `dmfo-base`,
  `dmfo-identity`, `dmfo-state`, `dmfo-evidence`, `dmfo-context`,
  `dmfo-activity`, `dmfo-location`, `dmfo-identity-deriv`, plus the
  aggregated `dmfo-full.ttl`.
- **Four classes / five object properties** under the single `dmfo:`
  namespace (`TimeVaryingEntity`, `Manifestation`,
  `SplitSourceIdentity`, `MergeSourceIdentity`; `manifestationOf`,
  `stateWasGeneratedBy`, `evidencedBy`, `governedBy`, `situatedAt`).
- **Two profiles**: `profiles/maritime/` (port-call sequence per IMO
  FAL.5/Circ.42) and `profiles/food/` (FDA FSMA-204 KDE/CTE
  traceability with split/merge identity derivation).
- **DMFO core SHACL shapes** (`shapes/dmfo-core-shapes.ttl`,
  `shapes/identity-deriv-shapes.ttl`).
- **20 Anchor Competence Questions** in `acqs/queries/dmfo/`,
  classified into Class I (identity-only), II (single-bridge),
  III (multi-bridge), IV (absence detection); ACQ catalogue at
  `acqs/catalogue.md`, saturation trace at `acqs/saturation-trace.md`,
  IRR plan at `acqs/irr/PLAN.md`.
- **B2-CCO baseline** (`validation/b2-cco/`): two-variant CCO 2.0
  implementation (`sosa-coimport`, `strict-native`) with 7 ADRs and
  the Faithful-Translation-Rule (F1–F5).
- **Validation scripts** consolidated in `validation/scripts/`:
  `validate_kb`, `conformance_validator`, `locality_check`,
  `run_all_acqs` (incl. B1 ablation), `run_hermit_reasoner`,
  `run_queries.sh`, plus the perf, scaling, and B2-CCO runners and
  the Apache Jena Docker replication under `jena-bench/`.
- **Reproduction pipeline**: `Dockerfile`, `environment.yml`,
  `.github/workflows/ci.yml`.
- **Documentation**: `README.md`, `TIMELINE.md`,
  `docs/architecture/`, `docs/specifications/`,
  `docs/appendix-{A,C,D}-*.md`, `docs/DEVELOPER_GUIDE.md`.
- **Visualization**: `visualization/visualize_abox.py` renders
  interactive vis.js graphs for both profiles.
