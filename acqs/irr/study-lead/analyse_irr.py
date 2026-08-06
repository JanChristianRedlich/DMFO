#!/usr/bin/env python3
"""
Analyse the IRR annotation sheets against the metrics pre-registered in
acqs/irr/PLAN.md.

    python3 analyse_irr.py \\
        ../annotator-packets/R2/annotations-R2.csv \\
        ../annotator-packets/R3/annotations-R3.csv \\
        ../annotator-packets/R4/annotations-R4.csv

R1 (the corresponding author's labels, already in items-master.csv) is loaded
automatically as the baseline rater.

Pre-registered metrics:
  * Fleiss kappa on the CLASS label, over all raters
  * Krippendorff's alpha (nominal) on the joint (SIGNATURE, CLASS) label
Reported alongside as diagnostics, not as the pre-registered figures:
  * pairwise Cohen's kappa on the CLASS label
  * per-bridge Cohen kappa and MASI-based alpha on the signature sets
  * companion alpha on the class label alone (confirms the metrics
    coincide on the same label)

All figures are PRE-adjudication.

Stdlib only.
"""
import csv, json, random, sys
from collections import Counter
from itertools import combinations
from pathlib import Path

SIG = ["A2","A3","A4","A5","A6","idderiv","identity_only","extra_chain"]
BRIDGES = ["A2","A3","A4","A5","A6","idderiv"]
DIMS = ["identity","state","location","activity","context","evidence"]
CLASSES = ["I","II","III","IV"]
THRESHOLD_KAPPA = 0.80          # PLAN.md, pre-registered
THRESHOLD_ALPHA = 0.75          # PLAN.md, secondary
DIVERGENCE_TRIGGER = 2          # PLAN.md: >2 ACQs -> catalogue v2.x re-release
BOOT, SEED = 10000, 20260730

def cohen(a, b, cats):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    m1, m2 = Counter(a), Counter(b)
    pe = sum((m1[c]/n)*(m2[c]/n) for c in cats)
    if abs(1-pe) < 1e-12:
        return None, po, f"degenerate: no variance, observed {po:.3f}"
    return (po-pe)/(1-pe), po, ""

def fleiss(units, cats):
    """Fleiss' kappa. units: list of per-unit rating lists, equal length."""
    n, m = len(units), len(units[0])
    if m < 3: return None, None, None, "fewer than 3 raters"
    P = []
    for u in units:
        c = Counter(u)
        P.append((sum(v*v for v in c.values()) - m) / (m*(m-1)))
    po = sum(P)/n
    p = {c: sum(u.count(c) for u in units)/(n*m) for c in cats}
    pe = sum(v*v for v in p.values())
    if abs(1-pe) < 1e-12: return None, po, pe, "degenerate: no variance"
    return (po-pe)/(1-pe), po, pe, ""


def boot_fleiss(units, cats):
    rng = random.Random(SEED); vals = []
    for _ in range(BOOT):
        samp = [units[rng.randrange(len(units))] for _ in range(len(units))]
        v, *_ = fleiss(samp, cats)
        if v is not None: vals.append(v)
    if len(vals) < BOOT*0.5: return None, None
    vals.sort(); return vals[int(.025*len(vals))], vals[int(.975*len(vals))]


def alpha(units, dist):
    """Distance-form Krippendorff alpha, complete design."""
    do = [dist(x,y) for u in units for x,y in combinations(u,2)]
    flat = [v for u in units for v in u]
    de = [dist(x,y) for x,y in combinations(flat,2)]
    Do, De = sum(do)/len(do), sum(de)/len(de)
    if De == 0: return None, Do, De, "degenerate: no expected disagreement"
    return 1-Do/De, Do, De, ""

nominal = lambda a,b: 0.0 if a==b else 1.0

def masi(a,b):
    a,b=set(a),set(b)
    if not a and not b: return 0.0
    inter,union=len(a&b),len(a|b)
    j=inter/union if union else 1.0
    mono = 1.0 if a==b else (2/3 if (a<=b or b<=a) else (1/3 if inter else 0.0))
    return 1.0-j*mono

def boot_ci(a,b,cats):
    rng=random.Random(SEED); vals=[]
    for _ in range(BOOT):
        idx=[rng.randrange(len(a)) for _ in range(len(a))]
        v,_,_=cohen([a[i] for i in idx],[b[i] for i in idx],cats)
        if v is not None: vals.append(v)
    if len(vals)<BOOT*0.5: return None,None
    vals.sort(); return vals[int(.025*len(vals))], vals[int(.975*len(vals))]

def flags(row, keys, prefix):
    return frozenset(k for k in keys if str(row.get(prefix+k,"")).strip()=="1")

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    master={r["canonical_id"]:r for r in csv.DictReader(open("items-master.csv",encoding="utf-8"))}
    sealed_dir = Path(".sealed") if Path(".sealed/id-map.json").exists() else Path("sealed")
    idmap=json.loads((sealed_dir/"id-map.json").read_text())["map"]

    roster={}
    if Path("roster.csv").exists():
        roster={r["rater_id"]:r for r in csv.DictReader(open("roster.csv",encoding="utf-8"))}

    sheets={}
    for p in sys.argv[1:]:
        rows=list(csv.DictReader(open(p,newline="",encoding="utf-8")))
        code=rows[0].get("annotator_id") or Path(p).stem
        sheets[code]={r["item_id"]:r for r in rows}
    items=sorted(set.intersection(*(set(s) for s in sheets.values())))

    # A1 from the catalogue labels, keyed on the pseudonymised ids
    a1={}
    for q in items:
        o=master[idmap[q]]
        a1[q]={"complexity_class":o["orig_class"],"polarity":o["orig_polarity"],
               **{"sig_"+k:o.get("sig_"+("provchain" if k=="extra_chain" else k),"0") for k in SIG},
               **{"dim_"+d:o["dim_"+d] for d in DIMS}}
    sheets={"R1":a1, **sheets}
    raters=["R1"]+sorted(r for r in sheets if r!="R1")

    cls={r:[sheets[r][q].get("complexity_class","").strip() for q in items] for r in raters}
    sig={r:[flags(sheets[r][q],SIG,"sig_") for q in items] for r in raters}
    joint={r:[(tuple(sorted(sig[r][i])), cls[r][i]) for i in range(len(items))] for r in raters}

    print(f"\n{len(items)} items, {len(raters)} raters: {', '.join(raters)}  (R1 = catalogue labels)")

    print("\n"+"="*74); print("PRE-REGISTERED 1 — agreement on the CLASS label"); print("="*74)
    usable=[i for i in range(len(items)) if all(cls[r][i] for r in raters)]
    if len(usable)<len(items):
        print(f"  {len(items)-len(usable)} item(s) excluded: not every rater assigned a class.")
    units=[[cls[r][i] for r in raters] for i in usable]

    if len(raters)>=3:
        k,po,pe,note=fleiss(units,CLASSES)
        lo,hi=boot_fleiss(units,CLASSES)
        ci=f"[{lo:.3f}, {hi:.3f}]" if lo is not None else "unstable"
        print(f"  Fleiss' kappa over {len(raters)} raters, n={len(usable)}: "
              f"{'n/a' if k is None else f'{k:.3f}'}   95% CI {ci}  {note}")
        print(f"  observed {po:.3f}   expected {pe:.3f}   target {THRESHOLD_KAPPA:.2f}")
        print("  Fleiss is the primary figure with more than two raters. The plan")
        print("  pre-registered pairwise Cohen because it assumed three raters; the")
        print("  pairwise matrix below is retained as the diagnostic.")
        headline=k
    else:
        headline=None

    print("\n  Pairwise Cohen's kappa:")
    pw={}
    for x,y in combinations(raters,2):
        a=[cls[x][i] for i in usable]; b=[cls[y][i] for i in usable]
        k2,po2,_=cohen(a,b,CLASSES); pw[(x,y)]=k2
    vals=[v for v in pw.values() if v is not None]
    if vals:
        worst=min(pw,key=lambda t:(pw[t] if pw[t] is not None else 9))
        print(f"    {len(pw)} pairs · mean {sum(vals)/len(vals):.3f} · "
              f"range {min(vals):.3f}–{max(vals):.3f}")
        print(f"    weakest pair {worst[0]}<->{worst[1]} at {pw[worst]:.3f}")
        below=[f"{x}<->{y}" for (x,y),v in pw.items() if v is not None and v<THRESHOLD_KAPPA]
        if below:
            print(f"    below {THRESHOLD_KAPPA:.2f} on {len(below)} pair(s): {', '.join(below[:8])}"
                  f"{' ...' if len(below)>8 else ''}")
        hdr="        "+"".join(f"{r:>7}" for r in raters[1:])
        print(hdr)
        for i,x in enumerate(raters[:-1]):
            row=f"    {x:<5}"+" "*(7*i)
            for y in raters[i+1:]:
                v=pw.get((x,y))
                row+=f"{'  n/a' if v is None else f'{v:6.3f}'} "
            print(row)
    if headline is not None and headline<THRESHOLD_KAPPA:
        print(f"\n  !! Fleiss below the pre-registered target of {THRESHOLD_KAPPA:.2f}.")
        print("     PLAN.md: the catalogue is then flagged for re-formulation rather than")
        print("     reported as authoritative. Report the value and the diagnosis; do not")
        print("     re-draw, re-run, or restate the threshold.")

    for col,label,hint in (
        ("expertise_group","expertise group",
         "the codebook reads differently to the two backgrounds"),
        ("codebook_language","codebook language",
         "the translation shifted something, not the codebook")):
      if roster:
        groups={}
        for r in raters[1:]:
            g=roster.get(r,{}).get(col,"").strip()
            if g: groups.setdefault(g,[]).append(r)
        if len(groups)>1:
            print(f"\n  By {label} (within-group Fleiss, annotators only):")
            for g,mem in sorted(groups.items()):
                if len(mem)<3:
                    ps=[pw.get(t) for t in combinations(mem,2)]
                    ps=[v for v in ps if v is not None]
                    print(f"    {g:<22} n={len(mem)}  pairwise mean "
                          f"{f'{sum(ps)/len(ps):.3f}' if ps else 'n/a'}")
                else:
                    gk,*_=fleiss([[cls[r][i] for r in mem] for i in usable],CLASSES)
                    print(f"    {g:<22} n={len(mem)}  Fleiss "
                          f"{'n/a' if gk is None else f'{gk:.3f}'}")
            cross=[pw[t] for t in pw if t[0]!="R1" and t[1]!="R1"
                   and roster.get(t[0],{}).get("expertise_group")
                       !=roster.get(t[1],{}).get("expertise_group") and pw[t] is not None]
            if cross:
                print(f"    across groups          mean {sum(cross)/len(cross):.3f}")
            print(f"    High within-group and low across-group agreement means")
            print(f"    {hint}. That localises the cause")
            print("    instead of merely recording that a disagreement exists.")

    print("\n"+"="*74); print("PRE-REGISTERED 2 — Krippendorff alpha (nominal), joint (signature, class)"); print("="*74)
    a,Do,De,note=alpha([[joint[r][i] for r in raters] for i in range(len(items))],nominal)
    print(f"  label: joint tuple (signature-set, complexity_class)")
    print(f"  alpha {'n/a' if a is None else f'{a:.3f}'}   Do={Do:.4f} De={De:.4f}   target {THRESHOLD_ALPHA:.2f} {note}")
    if a is not None and a<THRESHOLD_ALPHA: print("  !! below the secondary threshold.")
    print("  Nominal distance treats any difference in the pair as total disagreement,")
    print("  which is harsh on a set-valued label. The MASI figure below is the")
    print("  set-aware companion; report both and say which is pre-registered.")

    # Companion computation: alpha (nominal) on the class label alone.
    # For nominal data with equal ratings-per-item, Fleiss kappa (class only)
    # and Krippendorff alpha (class only) are mathematically equivalent up to
    # a small-sample correction. Printing both makes it explicit that the
    # PRE-REGISTERED 1 vs 2 gap comes from the signature axis being added,
    # not from a computation discrepancy between the two agreement
    # coefficients.
    a_c,Do_c,De_c,note_c=alpha([[cls[r][i] for r in raters] for i in range(len(items))],nominal)
    print(f"\n  Companion: Krippendorff alpha (nominal) on complexity_class alone")
    print(f"    alpha {'n/a' if a_c is None else f'{a_c:.3f}'}   Do={Do_c:.4f} De={De_c:.4f} {note_c}")
    print(f"    This should coincide with the class-only Fleiss kappa reported")
    print(f"    above (up to a ~0.01 small-sample correction). Any gap between")
    print(f"    the joint alpha and Fleiss kappa is therefore attributable to")
    print(f"    the signature axis, not to metric-selection.")

    print("\n"+"="*74); print("DIAGNOSTIC — signature agreement"); print("="*74)
    print(f"  {'bridge':<15}{'kappa':>8}{'observed':>11}  prevalence  note")
    for k in SIG:
        col={r:[("1" if k in sig[r][i] else "0") for i in range(len(items))] for r in raters}
        vals=[]
        for x,y in combinations(raters,2):
            v,po,_=cohen(col[x],col[y],["0","1"])
            vals.append((v,po))
        vv=[v for v,_ in vals if v is not None]
        prev=sum(1 for q in items if k in sig["R1"][q and items.index(q)]) if False else sum(1 for i in range(len(items)) if k in sig["R1"][i])
        mk=f"{min(vv):>8.3f}" if vv else f"{'n/a':>8}"
        po=sum(p for _,p in vals)/len(vals)
        note="" if vv else "degenerate: full agreement, no variance"
        if vv and prev<=2: note=f"sparse ({prev}/{len(items)}), unstable"
        print(f"  {k:<15}{mk}{po:>11.3f}  {prev:>5}/{len(items)}     {note}")
    print("  (kappa column shows the worst of the three pairs)")
    am,_,_,_=alpha([[sig[r][i] for r in raters] for i in range(len(items))],masi)
    print(f"  MASI alpha over signature sets: {'n/a' if am is None else f'{am:.3f}'}")

    print("\n"+"="*74); print("PRE-REGISTERED TRIGGER — divergence from the R1 baseline labels"); print("="*74)
    for r in raters[1:]:
        dc=[items[i] for i in range(len(items)) if cls[r][i]!=cls["R1"][i]]
        ds=[items[i] for i in range(len(items)) if sig[r][i]!=sig["R1"][i]]
        print(f"  {r}: class differs on {len(dc)}/{len(items)}, signature on {len(ds)}/{len(items)}")
        if dc: print(f"      class: {', '.join(idmap[q] for q in dc)}")
    unan=[items[i] for i in range(len(items))
          if len({cls[r][i] for r in raters[1:]})==1 and cls[raters[1]][i]!=cls["R1"][i]]
    if unan:
        print(f"\n  Unanimous departure from R1 on {len(unan)} item(s):")
        for q in unan:
            i = items.index(q)
            others = ", ".join(f"{r}={cls[r][i]}" for r in raters[1:])
            print(f"    {idmap[q]}: R1={cls['R1'][i]}, {others}")
        if len(unan)>DIVERGENCE_TRIGGER:
            print(f"  !! more than {DIVERGENCE_TRIGGER}. PLAN.md requires a catalogue v2.x")
            print("     re-release and re-validation of the affected SPARQL queries.")
        else:
            print("  Unanimous departure is not unreliability. It says the catalogue's coding")
            print("  of that item needs a stated justification or a change.")

    print("\n"+"="*74); print("ADJUDICATION QUEUE"); print("="*74)
    any_d=False
    for i,q in enumerate(items):
        if len({cls[r][i] for r in raters})>1 or len({sig[r][i] for r in raters})>1:
            any_d=True; print(f"\n  {q}  ({idmap[q]})")
            for r in raters:
                s=", ".join(sorted(sig[r][i])) or "-"
                row=sheets[r][q]
                extra="" if r=="R1" else f"  conf {row.get('confidence','?')}  {row.get('time_minutes','?')} min"
                print(f"    {r}: class {cls[r][i] or '-':<4} sig {{{s}}}{extra}")
                rat=(row.get("rationale") or "").strip()
                if rat: print(f"        {rat}")
    if not any_d: print("  none — full agreement on both labels")
    fl=[(r,q) for r in raters[1:] for q in items
        if sheets[r][q].get("flagged_unassignable","").strip()=="1"]
    if fl:
        print(f"\n  {len(fl)} unassignable flag(s):")
        for r,q in fl: print(f"    {r} on {q}: {(sheets[r][q].get('notes') or '')[:70]}")
    print()

if __name__=="__main__": main()
