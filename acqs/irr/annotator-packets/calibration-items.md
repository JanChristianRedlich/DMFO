# Calibration items

Four practice items. Work them **before** you start on the annotation sheet.

Code all four first, using the codebook, on a scrap sheet. Only then read the
worked codings in Part B. Comparing before you have committed to an answer
defeats the purpose.

These four are not part of the twenty you will be scored on, and they are drawn
from standards that none of the twenty uses. They resemble the real items in
*structure* — that is what makes them useful practice — but not in content.

> **Note on the clause field.** For these practice items the requirement is given
> as a short paraphrase rather than verbatim, because they are training material
> and not data. The twenty scored items carry the clause verbatim.

Expect about fifteen minutes for Part A.

---

## Part A — the items

### C-01

**Question.** For a given vessel call, what is the call reference number, and when
was the vessel's berthing status last updated?

**Source standard.** IMO FAL Convention, port-call reporting requirements

**Requirement (paraphrase).** Each port call must be identifiable by a single
reference, and changes to the vessel's status during the call must be recorded
with a timestamp.

---

### C-02

**Question.** For a security incident recorded at a facility, which designated
security area did it occur in, and which security management requirement applies
to incidents in that area?

**Source standard.** ISO 28000, supply chain security management

**Requirement (paraphrase).** Facilities must define security areas, and
management requirements applicable within each area must be documented so that
incidents can be assessed against the requirement in force where they occurred.

---

### C-03

**Question.** Which recorded shipment conditions have no corresponding transaction
statement on file?

**Source standard.** US DSCSA, transaction record requirements

**Requirement (paraphrase).** Each transfer of ownership must be accompanied by a
transaction statement; trading partners must be able to identify transfers for
which the statement is absent.

---

### C-04

**Question.** For each recorded shipment condition, are the transaction statement,
the transaction history, and the transaction information all present?

**Source standard.** US DSCSA, transaction record requirements

**Requirement (paraphrase).** Three record types must accompany each transfer.
Trading partners must be able to establish, per transfer, which of the three are
on file.

---

Stop here. Code all four, then continue.

---

## Part B — worked codings

### C-01

| Field | Value |
|---|---|
| Signature | **A2** |
| Dimensions | Identity, State |
| Polarity | existence |
| Class | **I** |

**Why.** The question follows the link from the call to its recorded status, so A2
is marked in the signature. But it asks for a reference number and a date — it
never asks *which* status the vessel was in. Nothing at the far end of the link is
named, so by §5.2 the link does not raise the class. Identity-only lookup.

This is the pair the codebook asks you to internalise. Had the question read
"which berthing statuses has the vessel been recorded in during this call?", the
signature would be unchanged and the class would be **II**.

### C-02

| Field | Value |
|---|---|
| Signature | **A6, A4** |
| Dimensions | Location, Context |
| Polarity | existence |
| Class | **III** |

**Why.** Two separate links from the same occurrence: one to the area it sits in
(A6), one to the requirement governing it (A4). Two bridges, so multi-bridge
traversal.

This item exists because A4 versus A6 is the boundary most likely to divide
annotators. Apply decision rule 5 mechanically: *where does it sit* → A6, *under
which rules does it count as something* → A4. A question asking both gets both,
and marking only one of them is the error to avoid here.

### C-03

| Field | Value |
|---|---|
| Signature | **A3** |
| Dimensions | State, Evidence |
| Polarity | **absence** |
| Class | **IV** |

**Why.** The question asks for the cases where the supporting record is *not
there*. Polarity is absence, so the precedence rule of §5.4 applies and the class
is IV regardless of how many bridges are involved. The signature still records A3,
because the link to the supporting record is the link whose absence is being
detected.

### C-04

| Field | Value |
|---|---|
| Signature | **A3** |
| Dimensions | State, Evidence |
| Polarity | existence |
| Class | **II** |

**Why.** This looks like C-03 and is not. It asks which of three record types are
on file — a completeness check. It reports what *is* present, compared against a
requirement. It does not ask for the cases where something is missing.

Completeness checking often feels like the harder question of the two, and the
temptation is to code it IV for that reason. Class IV is about polarity, not
difficulty (§5.4). One bridge, existence polarity, therefore **II**.

C-03 and C-04 are the pair to get right. If you coded both the same way, re-read
§5.4 before starting the scored items.

---

## After the calibration round

If any of the four surprised you, that is what they are for — no action needed. If
you disagree with a worked coding, say so in writing to the study lead **before**
starting the scored items. Disagreements about the codebook are legitimate and
useful; the answer will be sent to every annotator at the same time so that nobody
works from information the others lack.

Do not discuss the calibration items with the other annotators.
