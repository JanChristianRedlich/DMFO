# Codebook — ACQ Annotation Scheme

For the inter-rater reliability study on the DMFO ACQ catalogue. Read this fully
before touching the recording sheet. Expect 60–90 minutes for twenty items.

---

## 1. What you are annotating, and what you are not

Each item is a **question** about a persisting entity whose condition changes over
time — a shipping container, a food batch, a consignment. Each was derived, in an
earlier step this study does not re-examine, from a clause in an international
standard.

**Two judgements per question:**

1. **Bridge signature** — which typed links the question requires you to follow
   (§3). This is the primary judgement.
2. **Inferential class** — I, II, III or IV (§5).

Plus one secondary judgement (§4) and three bookkeeping fields (§6).

**Not your task:**

- re-deriving the question from the standard, or judging whether the derivation was
  sound;
- judging whether the question is a good, useful, or well-phrased question;
- judging whether any system, ontology, or database could answer it;
- writing a query, or thinking about retrieval mechanics.

You are applying a classification scheme. The study asks whether the scheme can be
applied consistently by people who did not build it.

---

## 2. What you see per item

| Element | Purpose |
|---|---|
| **Item ID** (`Q-01`…) | Reference only. Carries no information about the answer. |
| **Question text** | The object of your annotation. |
| **Source clause**, verbatim, with standard reference | Terminology aid only |

The clause is there so that domain terms are unambiguous — so you know what
*consignment*, *critical tracking event* or *bonded zone* means in that standard's
usage. It is not there to widen the question. Annotate the question as written.

---

## 3. Bridge signature — the primary judgement

A **bridge** is a typed link from one kind of information to another. There are
six, plus two additional markers. For each item, mark every bridge the question
requires you to follow.

The worked examples are deliberately drawn from rail maintenance and
pharmaceutical manufacturing — domains outside the two the catalogue covers — so
that no example can be matched to a scored item by its content.

### 3.1 The six bridges

**A2 — item to condition.** Links a persisting item to one of its recorded
conditions at a time. Mark A2 when the question moves from *which thing* to *what
state it was in*.
*Example:* "Which maintenance conditions has wagon 31-80-4712 been recorded in?"

**A3 — condition to evidence.** Links a recorded condition to the measurement,
reading, certificate or record that grounds it. Mark A3 when the question asks
what substantiates a stated condition.
*Example:* "Which calibration record supports the recorded sterility state of
filling line F-3?"

**A5 — condition to operation.** Links a recorded condition to the operation that
brought it about. Mark A5 when the question asks what produced or caused a
condition, or who carried that operation out.
*Example:* "Which repair operation produced the current serviceable state of this
bogie?"

**A4 — occurrence to governing rule.** Links a regulated occurrence to the
regulation or description under which it counts as what it counts as. Mark A4 when
the answer depends on *under which rules* the situation is interpreted.
*Example:* "Which pharmacovigilance regulation governs this batch-release
occurrence?"

**A6 — occurrence to area.** Links a regulated occurrence to the designated area
it is located in, including administratively constituted areas. Mark A6 when the
answer depends on *where* the occurrence sits.
*Example:* "Which licensed manufacturing site does this batch-release occurrence
take place in?"

**identity-derivation — successor to source.** Links an item to the item or items
it was produced from, through an operation that splits one into several or merges
several into one. Mark this when identity is not preserved across a processing
step.
*Example:* "Which parent reel was this cut-down blister strip produced from, and in
which cutting operation?"

### 3.2 Two additional markers

**identity-only.** Mark this, and nothing else, when the question needs none of the
six bridges — everything it asks for is a property of the item itself.
*Example:* "Which serial number identifies this wagon, and what class of wagon is
it?"

**extra-chain.** Mark this *in addition to* a bridge when the question requires
further steps **inside** one kind of information, beyond the single bridge that got
you there. Following a chain of successive operations, or tracing a derivation back
through an unspecified number of steps, is an extra chain.
*Example:* "Which earlier repair operation produced the part that this repair
operation consumed, and in what capacity was that part used?" — you follow A5 to
reach the operation, then continue *within* the operations to reach an earlier one.
Mark A5 **and** extra-chain.

### 3.3 Decision rules

1. **Necessity, not usefulness.** Mark a bridge only if the question cannot be
   answered without following it. If the information would merely be nice to have,
   leave it unmarked.
2. **Annotate the question, not the standard.** The clause disambiguates
   terminology; it does not extend the question.
3. **Responsibility travels with A5.** A question asking *who* was responsible is
   asking about the agent of an operation. Mark A5, not a separate bridge.
4. **Observation timing travels with A3.** The distinction between when a
   measurement was taken and when it was recorded belongs to evidence.
5. **A6 versus A4** is the boundary most likely to divide annotators, so apply it
   mechanically. *Where does it sit* → A6, including administrative areas. *Under
   which rules does it count as something* → A4. A question about both gets both.
6. **A2 is marked whenever the question moves from an item to its condition**, even
   if only a timestamp is read from that condition. Whether that also raises
   the class is a separate matter, handled in §5.2.
7. **Multiple bridges per item are normal.** There is no maximum.

---

## 4. The six dimensions — secondary judgement

Also mark which of six kinds of information the question requires: **Identity**
(the persisting item and its unchanging properties), **State** (its condition at or
over a time), **Location** (where it or the occurrence sits, including designated
areas), **Activity** (the operation that took place and who carried it out),
**Context** (the rule regime under which the situation is interpreted),
**Evidence** (what grounds the assertion, and when it was observed versus
recorded).

This is a coarser judgement than the signature, recorded as a fallback. Do it after
the signature, and do not revise the signature to match it.

---

## 5. Inferential class

| Class | Definition |
|---|---|
| **I** | Identity-only lookup |
| **II** | Single-bridge traversal |
| **III** | Multi-bridge traversal |
| **IV** | Absence detection |

### 5.1 Base rule

Count the bridges you marked in §3.1 — A2, A3, A4, A5, A6 and
identity-derivation. `identity-only` and `extra-chain` are markers, not bridges,
and are not counted here.

| Bridges counted | Class |
|---|---|
| none | I |
| exactly one | II |
| two or more | III |

Then check the two tie-breakers below, and finally the precedence rule in §5.4.

### 5.2 Tie-breaker: A2 alone, when the condition is not part of the answer

An item whose only bridge is A2 can be either class, and the base rule cannot
separate the two cases. Decide by whether the question asks you to **name the
condition** at the far end:

- *"Which maintenance states has this wagon been recorded in?"* — the states
  themselves are the answer. **Class II.**
- *"What is this wagon's running number, and when was its maintenance state last
  recorded?"* — the question wants a number and a date. It never asks which state.
  Nothing at the far end is named. **Class I.**

Mark A2 in the signature in both cases. The signature records that the link was
followed; the class records whether it was traversed for its own sake.

### 5.3 Tie-breaker: one bridge plus an extra chain

If you marked `extra-chain` (§3.2), the traversal is multi-bridge in effect even
though a single bridge got you there, because further links have to be followed
inside the kind of information you arrived in. **Class III.**

### 5.4 Precedence rule

If the question asks for the cases where something expected is *missing*, the
class is **IV**, regardless of how many bridges are involved — including none.

**Class IV is about polarity, not about difficulty.** A question does not become
Class IV because answering it feels like it needs clever reasoning — because it
follows a chain of derivations, checks that a required set of records is complete,
or applies a rule. Those are Class II or III by bridge count. The only thing that
makes a question Class IV is that it asks for the cases where something expected
is not there.

- *"Were all the mandatory interval inspections documented for this wagon?"* — a
  completeness check. It asks what is on record and compares against a
  requirement. Class by bridge count, **not** IV.
- *"Which recorded maintenance states have no inspection record supporting them?"*
  — asks for the cases where the link is missing. **Class IV.**

### 5.5 Assign exactly one class

Even when an item feels borderline. If you truly cannot, use the unassignable flag
(§7) rather than picking arbitrarily.

---

## 6. Bookkeeping fields

**Time in minutes**, per item. Required by the pre-registered protocol. Record it
honestly; it is not a performance measure.

**Confidence**, 1 (guessing) to 5 (certain). Use the low end where it applies. A
low-confidence annotation that turns out to disagree is informative; a falsely
confident one is not.

**Rationale**, one or two sentences: what made you choose this signature and this
class. This is the most valuable thing you produce. Where you and the other
annotator disagree, the rationales turn a coefficient into a diagnosis.

---

## 7. When you cannot decide

Set `flagged_unassignable = 1`, leave the class blank, explain in `notes` what is
missing — an ambiguous question, a clause that does not support it, a case this
codebook does not cover.

Use it sparingly. If you flag more than two of twenty items, stop and tell the
study lead: that indicates a gap in this codebook, which is a finding in itself and
better addressed before you spend effort on the rest.

---

## 8. Rules that protect the result

Not formalities. If any is broken, the study cannot be reported as an independence
check and the work is wasted.

1. **Do not confer with the other annotator** about the codebook, any item, or your
   reasoning — not before, not during, not until both sheets are submitted. Casual
   conversation counts. If you discuss it, one opinion is recorded twice and the
   agreement coefficient becomes meaningless.
2. **Do not consult** the DMFO ontology, its axioms, its documentation, the
   repository, the Zenodo record, the paper, or any published results. If you have
   already seen any of them, disclose that to the study lead *before* annotating.
   Prior exposure does not disqualify you; undisclosed prior exposure does.
3. **Do not seek out the published ACQ catalogue.** If you encounter it
   accidentally, stop and tell the study lead.
4. **One pass per item.** Do not revise earlier items after annotating later ones.
   Use the confidence field to record doubt instead.
5. **Questions about the codebook only**, in writing, to the study lead. Answers go
   to both annotators simultaneously. No questions about specific items — if you are
   unsure about an item, that uncertainty is data.

---

## 9. Submitting

1. Save as `annotations-<your-code>.csv`.
2. Send the file.
