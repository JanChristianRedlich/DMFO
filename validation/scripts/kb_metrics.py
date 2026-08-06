#!/usr/bin/env python3
"""
DMFO Knowledge Base Metrics
===========================

Computes the KB metrics cited in the paper (§4.2 numerical statement,
Table 2 closure sizes) per framework and profile. Output is written to
``validation/results/kb_metrics.json`` so reviewers can reproduce every
number in the paper by grepping this single file.

Framework coverage:

* **DMFO core** (``ontology/dmfo-*.ttl``, excluding the aggregated
  ``dmfo-full.ttl`` and the runtime-stripped ``dmfo-runtime.ttl``)
* **DMFO + profile** for each of {maritime, food}
* **B2-CCO/sosa** and **B2-CCO/native** for each of {maritime, food}
  (loaded from ``validation/b2-cco/``)

Property counting distinguishes:

* **bridge_obj_props** — the five alignment-axiom object properties
  (A2 ``manifestationOf``, A3 ``evidencedBy``, A4 ``governedBy``,
  A5 ``stateWasGeneratedBy``, A6 ``situatedAt``).
* **hook_obj_props** — technical hooks that are `owl:ObjectProperty`
  but not alignment axioms: currently only ``hasManifestationTime``
  (the OWL-Time bridge on Manifestation).
* **all_obj_props** — bridge + hook + everything else. This is what
  ``kb_metrics.json`` reports as ``obj_props`` for transparent
  arithmetic (bridge + hook = all).

ABox counting is broken out explicitly for the accounting-transparency
question raised during Table 2 reconciliation:

* **tbox_raw** — raw triple count of the TBox file alone.
* **abox_raw** — raw triple count of the ABox file alone.
* **abox_example_scoped** — subset of ``abox_raw`` whose subject IRI
  is in the profile's example namespace. The delta ``abox_raw -
  abox_example_scoped`` is bnode-rooted RDF list triples that are not
  reachable through a named individual.
* **profile_total** — triples in the combined TBox+ABox graph after
  rdflib de-duplication. ``profile_total = tbox_raw + abox_raw`` is
  an equality up to any triple that literally appears in both files
  (e.g., shared ontology-header noise).

Usage:
    python3 validation/scripts/kb_metrics.py
    python3 validation/scripts/kb_metrics.py --json     # stdout only, no file write
    python3 validation/scripts/kb_metrics.py --no-closure   # skip owlrl step
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from rdflib import Graph, OWL, RDF, URIRef
    from rdflib.term import BNode
except ImportError:  # pragma: no cover
    sys.stderr.write("ERROR: rdflib not installed. Run `pip install rdflib`.\n")
    sys.exit(2)

REPO_ROOT = Path(__file__).resolve().parents[2]
DMFO_MODULES = sorted(
    p for p in (REPO_ROOT / "ontology").glob("dmfo-*.ttl")
    if p.name not in {"dmfo-full.ttl", "dmfo-runtime.ttl"}
)

DMFO_PROFILES = {
    "maritime": {
        "tbox": REPO_ROOT / "profiles" / "maritime" / "mar-tbox.ttl",
        "abox": REPO_ROOT / "profiles" / "maritime" / "mar-abox.ttl",
        "example_ns": "https://w3id.org/dmfo/profiles/maritime/example",
    },
    "food": {
        "tbox": REPO_ROOT / "profiles" / "food" / "food-tbox.ttl",
        "abox": REPO_ROOT / "profiles" / "food" / "food-abox.ttl",
        "example_ns": "https://w3id.org/dmfo/profiles/food/example",
    },
}

B2_ROOT = REPO_ROOT / "validation" / "b2-cco"
B2_PROFILES = {
    ("sosa", "maritime"): [
        B2_ROOT / "ontology" / "b2-cco-base.ttl",
        B2_ROOT / "ontology" / "b2-cco-base-sosa.ttl",
        B2_ROOT / "ontology" / "b2-cco-maritime.ttl",
        B2_ROOT / "abox" / "maritime-abox.ttl",
    ],
    ("sosa", "food"): [
        B2_ROOT / "ontology" / "b2-cco-base.ttl",
        B2_ROOT / "ontology" / "b2-cco-base-sosa.ttl",
        B2_ROOT / "ontology" / "b2-cco-food.ttl",
        B2_ROOT / "abox" / "food-abox.ttl",
    ],
    ("native", "maritime"): [
        B2_ROOT / "ontology" / "b2-cco-base.ttl",
        B2_ROOT / "ontology" / "b2-cco-maritime.ttl",
        B2_ROOT / "abox" / "maritime-abox.ttl",
    ],
    ("native", "food"): [
        B2_ROOT / "ontology" / "b2-cco-base.ttl",
        B2_ROOT / "ontology" / "b2-cco-food.ttl",
        B2_ROOT / "abox" / "food-abox.ttl",
    ],
}

BRIDGE_PROPERTIES = {
    URIRef("https://w3id.org/dmfo#manifestationOf"),
    URIRef("https://w3id.org/dmfo#evidencedBy"),
    URIRef("https://w3id.org/dmfo#governedBy"),
    URIRef("https://w3id.org/dmfo#stateWasGeneratedBy"),
    URIRef("https://w3id.org/dmfo#situatedAt"),
}


def load_graph(files) -> Graph:
    g = Graph()
    for f in files:
        g.parse(str(f), format="turtle")
    return g


def count_named(g: Graph, type_iri: URIRef) -> int:
    return sum(
        1 for s in g.subjects(RDF.type, type_iri)
        if isinstance(s, URIRef) and not isinstance(s, BNode)
    )


def bridge_props(g: Graph) -> tuple[int, int, int]:
    """Return (bridge_count, hook_count, total_obj_props). A property is
    a bridge iff it is one of the five A2–A6 alignment axiom
    properties; anything else typed ``owl:ObjectProperty`` in the DMFO
    namespace counts as a hook."""
    all_obj = {
        s for s in g.subjects(RDF.type, OWL.ObjectProperty)
        if isinstance(s, URIRef) and not isinstance(s, BNode)
    }
    bridges = all_obj & BRIDGE_PROPERTIES
    dmfo_ns = "https://w3id.org/dmfo#"
    hooks = {s for s in all_obj if str(s).startswith(dmfo_ns)} - bridges
    return len(bridges), len(hooks), len(all_obj)


def raw_triples(files) -> int:
    return len(load_graph(files))


def abox_example_scoped(abox_file: Path, example_ns: str) -> int:
    """Count triples in ``abox_file`` whose subject IRI is in
    ``example_ns``. Excludes bnode-rooted RDF list triples and any
    triple whose subject is authored under a different prefix."""
    g = load_graph([abox_file])
    return sum(
        1 for s, _, _ in g
        if isinstance(s, URIRef) and str(s).startswith(example_ns)
    )


def owlrl_closure_size(files) -> int | None:
    try:
        import owlrl
    except ImportError:
        return None
    g = load_graph(files)
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
    return len(g)


def rdfs_closure_size(files) -> int | None:
    try:
        import owlrl
    except ImportError:
        return None
    g = load_graph(files)
    owlrl.DeductiveClosure(owlrl.RDFS_Semantics).expand(g)
    return len(g)


def dmfo_core_metrics() -> dict:
    g = load_graph(DMFO_MODULES)
    bridges, hooks, all_obj = bridge_props(g)
    return {
        "modules": [str(m.relative_to(REPO_ROOT)) for m in DMFO_MODULES],
        "raw_triples": len(g),
        "classes": count_named(g, OWL.Class),
        "bridge_obj_props": bridges,
        "hook_obj_props": hooks,
        "obj_props_total": all_obj,
        "obj_props_note":
            "5 bridges (A2 manifestationOf, A3 evidencedBy, A4 governedBy, "
            "A5 stateWasGeneratedBy, A6 situatedAt) + 1 hook "
            "(hasManifestationTime — the OWL-Time bridge on Manifestation).",
        "datatype_props": count_named(g, OWL.DatatypeProperty),
    }


def dmfo_profile_metrics(spec, with_closure) -> dict:
    tbox_raw = raw_triples([spec["tbox"]])
    abox_raw = raw_triples([spec["abox"]])
    combined = raw_triples([spec["tbox"], spec["abox"]])
    core_plus = list(DMFO_MODULES) + [spec["tbox"], spec["abox"]]
    return {
        "tbox_raw": tbox_raw,
        "abox_raw": abox_raw,
        "abox_example_scoped": abox_example_scoped(spec["abox"], spec["example_ns"]),
        "abox_raw_minus_scoped_note":
            "delta = bnode-rooted RDF-list triples reachable only from "
            "inside example-scoped subjects; load-bearing under reasoning; "
            "counted toward closure. Paper §4.2 / Table 2 caption cites "
            "'abox_raw asserted triples, abox_example_scoped of them "
            "example-scoped' for the affected profile.",
        "profile_total": combined,
        "profile_plus_core_raw": raw_triples(core_plus),
        "profile_plus_core_owlrl_closure":
            owlrl_closure_size(core_plus) if with_closure else None,
        "profile_plus_core_rdfs_closure":
            rdfs_closure_size(core_plus) if with_closure else None,
    }


def b2cco_profile_metrics(files, with_closure) -> dict:
    return {
        "raw_triples": raw_triples(files),
        "owlrl_closure": owlrl_closure_size(files) if with_closure else None,
        "rdfs_closure": rdfs_closure_size(files) if with_closure else None,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true", help="stdout only, no file write")
    ap.add_argument("--no-closure", action="store_true",
                    help="skip owlrl closure step (much faster)")
    args = ap.parse_args(argv)
    with_closure = not args.no_closure

    report: dict = {
        "dmfo_core": dmfo_core_metrics(),
        "dmfo_profiles": {},
        "b2_cco_profiles": {},
    }

    for name, spec in DMFO_PROFILES.items():
        report["dmfo_profiles"][name] = dmfo_profile_metrics(spec, with_closure)

    for (variant, profile), files in B2_PROFILES.items():
        report["b2_cco_profiles"].setdefault(variant, {})[profile] = \
            b2cco_profile_metrics(files, with_closure)

    # Aggregate: DMFO core + both DMFO profiles, one graph
    aggregate_files = list(DMFO_MODULES)
    for spec in DMFO_PROFILES.values():
        aggregate_files.extend([spec["tbox"], spec["abox"]])
    agg_graph = load_graph(aggregate_files)
    agg_bridges, agg_hooks, agg_all_obj = bridge_props(agg_graph)
    report["aggregate"] = {
        "raw_triples": len(agg_graph),
        "classes": count_named(agg_graph, OWL.Class),
        "obj_props_total": agg_all_obj,
        "obj_props_bridges": agg_bridges,
        "obj_props_hooks": agg_hooks,
        "datatype_props": count_named(agg_graph, OWL.DatatypeProperty),
        "obj_props_note":
            "Aggregate = DMFO core (8 modules) + maritime TBox+ABox + food "
            "TBox+ABox. Class / property counts are over named IRIs only "
            "(bnode-declared anonymous classes excluded). Paper §4.2 cites "
            "these aggregate counts.",
        "owlrl_closure": owlrl_closure_size(aggregate_files) if with_closure else None,
        "rdfs_closure": rdfs_closure_size(aggregate_files) if with_closure else None,
    }

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    out_dir = REPO_ROOT / "validation" / "results"
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "kb_metrics.json"
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    core = report["dmfo_core"]
    print("\nDMFO KB metrics")
    print("─" * 60)
    print(f"  DMFO core (8 modules):")
    print(f"    classes:              {core['classes']:>5d}")
    print(f"    obj props (bridges):  {core['bridge_obj_props']:>5d}  (A2–A6)")
    print(f"    obj props (hooks):    {core['hook_obj_props']:>5d}  (hasManifestationTime)")
    print(f"    obj props (total):    {core['obj_props_total']:>5d}")
    print(f"    datatype props:       {core['datatype_props']:>5d}")
    print(f"    raw triples:          {core['raw_triples']:>5d}")

    print("\n  DMFO + profile:")
    print(f"    {'profile':<10s} {'tbox':>6s} {'abox':>6s} {'abox_ex':>8s} "
          f"{'total':>6s} {'+core':>6s} {'OWL-RL':>7s} {'RDFS':>7s}")
    for name, p in report["dmfo_profiles"].items():
        print(f"    {name:<10s} {p['tbox_raw']:>6d} {p['abox_raw']:>6d} "
              f"{p['abox_example_scoped']:>8d} {p['profile_total']:>6d} "
              f"{p['profile_plus_core_raw']:>6d} "
              f"{(p['profile_plus_core_owlrl_closure'] or 0):>7d} "
              f"{(p['profile_plus_core_rdfs_closure'] or 0):>7d}")

    print("\n  B2-CCO variants (raw + OWL-RL + RDFS closure per profile):")
    print(f"    {'variant':<8s} {'profile':<10s} {'raw':>6s} {'OWL-RL':>7s} {'RDFS':>7s}")
    for variant, prof_dict in report["b2_cco_profiles"].items():
        for prof, m in prof_dict.items():
            print(f"    {variant:<8s} {prof:<10s} {m['raw_triples']:>6d} "
                  f"{(m['owlrl_closure'] or 0):>7d} "
                  f"{(m['rdfs_closure'] or 0):>7d}")

    agg = report["aggregate"]
    print("\n  Aggregate (DMFO core + both DMFO profiles):")
    print(f"    classes (named):      {agg['classes']:>5d}")
    print(f"    obj props (total):    {agg['obj_props_total']:>5d}  "
          f"(bridges {agg['obj_props_bridges']} + hooks {agg['obj_props_hooks']})")
    print(f"    datatype props:       {agg['datatype_props']:>5d}")
    print(f"    raw triples:          {agg['raw_triples']:>5d}")
    if agg.get("owlrl_closure") is not None:
        print(f"    OWL-RL closure:       {agg['owlrl_closure']:>5d}")
    if agg.get("rdfs_closure") is not None:
        print(f"    RDFS closure:         {agg['rdfs_closure']:>5d}")

    print(f"\nSaved: {out_path.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
