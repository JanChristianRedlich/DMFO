# DMFO agricultural profile (`akr:`)

Agricultural profile of DMFO with an executable case: one field-year of an arable holding, assessed
under five frame families (CAP conditionality, fertiliser law, plant-protection law, an
agri-environmental contract and greenhouse-gas accounting). `evaluate.py` runs the competency
questions, boundary cases, SHACL validation, baselines, dependency analysis and derivation runs on
the files in this folder.

Namespace: `https://w3id.org/dmfo/profiles/agri#` (prefix `akr:`; German local names with English
labels). Ontology IRI `https://w3id.org/dmfo/profiles/agri`, version IRI
`https://w3id.org/dmfo/profiles/agri/1.3.0`. Every term is declared; years and dates use `xsd:gYear`
and `xsd:date`, which lie outside the OWL 2 datatype map, so a DL reasoner has to ignore them
(HermiT: `--ignoreUnsupportedDatatypes`); with that option, DMFO, its imports, profile, case,
fixtures and derived assessments are consistent.

## Files

| File | Content | Triples |
|---|---|---|
| `agri-tbox.ttl` | Profile: modelling decisions D1–D6 over DMFO (core axioms as in 1.0.0) and the domain vocabulary of the case; every term declared, with the English label used in the paper | 412 |
| `agri-abox.ttl` | Case: holding A, fields 04/12/13, five operations 2026, ten frame versions in six families, 16 criteria, 18 asserted assessments | 640 |
| `agri-shapes.ttl` | SHACL shapes for the joint use of the profile terms, plus the check-set shape (silent pairs, severity Info) | 122 |
| `agri-tests.ttl` | Fixtures for the boundary cases T3 (10-ha exemption) and T4 (missing crop state) | 47 |
| `expected-results.json` | Expected result sets of the 22 competency questions and of T1, T3, T4, E4, written from the case description | — |
| `evaluate.py` | E1, tests T1–T6, SHACL validation, baselines B1/B2, dependency analysis, E4 derivation runs | — |
| `results.json`, `derived.ttl` | Output of the last run; `derived.ttl` holds the 34 assessments created by runs R0–R4 | — |

## Run

From the repository root:

    pip install rdflib pyshacl     # or: conda env create -f environment.yml
    python profiles/agri/evaluate.py
    python validation/scripts/conformance_validator.py profiles/agri

Expected output of `evaluate.py`: 22/22 competency questions match, 6/6 tests pass, 0 SHACL
violations, 11 silent pairs (Info); the exit code is 1 if a check fails. The conformance check
passes (A1)–(A6), the DMFO import and the core and profile shapes.

## Modelling decisions

| | Terms | Kind |
|---|---|---|
| D1 frames | `Regelwerk ⊑ dul:Norm`, `Auswertungsrahmen ⊑ dul:Method`, `Rahmenfamilie`, `familie`, `Pruefkriterium`, `kriterium`, `teilVon` | subclasses, relations; new use of (A4) |
| D2 time and derivation | `regiertAntragsjahr`, `giltFuerBerechnungenAb`, `supersedes`, `periodeVon`/`periodeBis`, `modus`; `Pruefverfahren ⊑ prov:Plan` | properties, vocabulary; new use of PROV |
| D3 status | `anwendbarkeit`, `bearbeitungsstand`, `unterliegt` | properties, vocabulary |
| D4 result semantics | result types, `polaritaet`, `wert`/`einheit`; `tensionWith`, `zielkonfliktMit`, `normkonfliktMit` | classes, properties |
| D5 conditions | `Anwendbarkeitsbedingung`, `Erfuellungsbedingung`, `conditionOn`, `conditionBasis` | classes, relations |
| D6 evidence and data | `stuetztSich`, `evidenzstaerke`, `widersprichtObs`, `erfasstMerkmal`, `benoetigtMerkmal`, `blockiertDurch` | properties |

Four time references are kept apart: event time of the operation, assessment period, scope of a
frame version (by campaign year or by computation date) and computation time of the run.

## Scope of the case

The case is constructed. Seven of the 16 criteria are model assumptions (`akr:annahme true`), the
designated area under § 13a DüV is assumed, and the asserted results follow the authors' reading of
the legal sources; they have not been checked by an expert outside the author group. Catalogue,
expected results and baselines stem from the same authors, so the evaluation shows consistency with
the case description, not legal correctness.

## License

Profile, case, shapes and result files under CC BY 4.0 (`LICENSE-DATA.txt`), `evaluate.py` under
Apache 2.0 (`LICENSE.txt`), as for the rest of the repository.
