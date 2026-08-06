# Inter-rater reliability study

Executed instantiation of the pre-registered IRR protocol in
[`PLAN.md`](PLAN.md).

## Layout

```
acqs/irr/
├── PLAN.md                       ← pre-registered protocol
├── README.md                     ← this file
├── annotator-packets/
│   ├── CODEBOOK-handout.md       ← coding scheme the annotators applied
│   ├── calibration-items.md      ← practice items worked before scoring
│   ├── R2/
│   │   ├── stimulus-R2.md        ← items as shown to R2
│   │   └── annotations-R2.csv    ← R2's returned coding
│   ├── R3/
│   │   ├── stimulus-R3.md
│   │   └── annotations-R3.csv
│   └── R4/
│       ├── stimulus-R4.md
│       └── annotations-R4.csv
└── study-lead/
    ├── analyse_irr.py            ← the analysis script
    ├── items-master.csv          ← R1 (author baseline) plus item metadata
    ├── sealed/id-map.json        ← Q-XX ↔ ACQ-X-YY pseudonymisation
    └── irr-results.log           ← authoritative κ / α figures
```

## Reproduce

```bash
cd acqs/irr/study-lead
python3 analyse_irr.py \
    ../annotator-packets/R2/annotations-R2.csv \
    ../annotator-packets/R3/annotations-R3.csv \
    ../annotator-packets/R4/annotations-R4.csv
```

Overwrites `irr-results.log`. R1 (the author's baseline coding) is
loaded automatically from `items-master.csv`.

## Reported figures (from `study-lead/irr-results.log`)

* Fleiss κ on the class label, 4 raters over 20 items: **0.845**
  [95 % CI 0.678–0.964], above the pre-registered 0.80 target.
* Krippendorff α (nominal) on the joint (signature, class) label:
  **0.751**, at the 0.75 secondary threshold. Companion α on the
  class label alone is 0.847, agreeing with Fleiss to within the
  small-sample correction.
* MASI α (set-aware) on the joint label: 0.845.

## Post-IRR catalogue action

The IRR round surfaced one **unanimous departure from the R1 baseline**
(ACQ-13: R1 = III, R2 = R3 = R4 = II). Per the PLAN protocol
("unanimous departure signals a codebook ambiguity, not unreliability"),
this triggered a catalogue precisification rather than a re-annotation:
ACQ-13 was reclassified from Class III to Class II in catalogue v1.1.
See [`../class-revisions.md`](../class-revisions.md) for the rationale
and the downstream impact on the reported figures. All κ / α numbers
above are computed against the R1 pre-revision baseline and therefore
remain the honest measure of pre-IRR agreement.

## Anonymity

Annotator identities are held by the study lead outside this artefact.
R1 = corresponding-author baseline; R2, R3, R4 are the three external
annotators.
