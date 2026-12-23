# Locked synthesis rubric — ERC StG / CoG audit

**This file is locked.** It is a six-dimension synthesis frame
that re-projects the same ERC Annex 1 Criterion 1 and Criterion 2
sub-questions (verbatim in [`../shared/rubric_locked.md`](../shared/rubric_locked.md))
into the audit-dimension format mad-research's synthesis expects.
Sub-question wording is identical to `shared/rubric_locked.md`;
the six dimensions are how mad-research scores, not a different
rubric.

When dropped into mad-research at
`~/.claude/skills/mad-research/rubric.md`, synthesis scores against
this rubric exactly as written. Do not edit during a MAD run. If
the ERC rule set changes, update the version, the last-verified
stamp, and re-sync with `shared/rubric_locked.md` in the same
commit.

Version: 1.1 (ERC StG/CoG audit rubric, for mad-research)
Source: `tjhavranek/erc-ai-feedback` v0.5.0, `shared/rubric_locked.md`
(v1.5)
Last verified: 2026-12-23 against ERC Work Programme 2027
(20 July 2026), the *Guide for Peer Reviewers* v7.0 (21 September
2026) and *Information for Applicants to the Starting and
Consolidator Grant Calls* v11.0 (22 July 2026). Sub-question 1.2
gained a third clause for the 2027 calls — *"and is the proposed
approach scientifically convincing?"* — applying at Step 1 as well as
Step 2; dimension 1 below reflects it.

## Six audit dimensions

Synthesis writes a two-to-three sentence prose verdict for each.
No numeric scores; no letter grades. Calibrated prose verdicts.

### 1. Scientific question and ambition

Does the proposal state an identifiable, falsifiable scientific
question within the first page of Part I? Are the objectives
ambitious in a way that, if achieved, would advance the frontier
of knowledge — as opposed to advancing applied practice, which is
not an ERC criterion? When the proposal claims frontier advance,
does it name the mechanism that would deliver it, and does it
identify what would still be learned if the mechanism fails? And
would a generalist reading Part I alone find the proposed approach
scientifically convincing — not in methodological detail, which is
Step 2, but enough to believe the objectives are reachable?

This dimension maps to ERC Criterion 1 sub-questions 1.1 and 1.2.
Note that for the 2027 calls 1.2 asks whether the approach is
scientifically convincing, and asks it at Step 1.
CAP-A (no falsifiable question on page 1) and CAP-B (ambition
without contingency) live here.

### 2. Approach and methodology

Is the outlined approach feasible at the stage the draft is at?
At Step 1 the approach is read in support of the ambition claim;
at Step 2 the methodology and working arrangements (Criterion 1.3)
and the timescales and resources (Criterion 1.4) are formally
assessed. Are methodological choices defended, or asserted? Where
the design depends on data, software, collaborators, or
infrastructure, are the dependencies named or hidden?

This dimension maps to Criterion 1.3 and 1.4. CAP-D (no risk
assessment in B2 methodology) lives here.

### 3. Principal Investigator fit

Does the CV demonstrate the ability to conduct ground-breaking
research, evidence of creative and original thinking, and the
specific scientific expertise the proposed project requires? A
publication list is necessary but not sufficient; the panel looks
for methodological independence, peer recognition beyond venue
prestige, and a clear PI-attributable contribution. Does the
track record explain why *this* PI can execute *this* project, or
is the link generic?

This dimension maps to ERC Criterion 2 sub-questions 2.1, 2.2,
2.3. CAP-C (CV is publication list only, all three originality
signals absent) and CAP-F (PI-project fit gap) live here.

### 4. Panel-fit and cross-panel logic

Has the proposal been submitted to a panel where the work fits?
If a secondary panel is declared, does the cross-panel
explanation name specific debates and readers in the secondary
panel who would change their position if the project succeeds, or
is the justification generic? (A proposal can be moved to another
panel at the start of evaluation only when the expertise it needs
requires it, and with the agreement of both panel chairs.)

This dimension maps to Criterion 1.1 (panel choice affects the
relevance of "scientific questions"). CAP-E lives here.

### 5. Evidence discipline of the critique itself

Are the findings produced by the three role streams grounded in
verbatim quotes from the draft? Are omissions correctly labelled
as omissions (with the expectation-creating quote) rather than
asserted as misstatements? Are speculative findings labelled as
speculative? The synthesis must reject ungrounded findings; the
"points rejected" section retains them with the reason.

This is the audit-quality dimension, not an ERC criterion. It
ensures the audit itself stands up to scrutiny.

### 6. Adherence to the ERC's evaluation register

Does the critique avoid evaluating societal or economic impact as
if it were a positive score axis? Scientific excellence is the
ERC's sole evaluation criterion; impact-on-policy or
impact-on-industry is not part of the rubric and must not be used
to lift a score. Does the critique avoid using journal impact
factors, venue prestige, or host-institution prestige as proxies
for scientific judgment, per the ERC's DORA commitments? Does it
avoid treating "high risk / high gain" as a formal Annex 1
sub-question (it is ERC framing language, not on the form)?

This is the register-fidelity dimension.

## Why no numeric scores

The ERC panel produces ranked scores (A invited, A not invited, B,
C at Step 1; A and B at Step 2). Those scores are panel-meeting
output that depends on the comparative ranking against other
proposals in the panel — a single-reviewer or AI critique cannot
produce them honestly. The synthesis instead produces, in this order:

- A short **"In plain words (read this first)"** opener — 4-6
  sentences a busy non-specialist can act on without a glossary or
  a second tool, with no codes, no cross-references, and no
  metaphors. State, in plain words: (a) one neutral sentence on the
  proposal's core claim (orient the reader, do NOT praise it); (b)
  the 2-3 issues most likely to lower the score, and why; (c) the
  single highest-value fix. Plain does not mean soft: no hedges, no
  "however / that said", no reassurance, and keep every severity
  word. Keep any named theory or technical term you must use and add
  a short gloss rather than a vaguer substitute. Say what to change
  and why; do not write the applicant's replacement sentence. This
  is the block a workshop leader forwards to a non-specialist.
- A two-to-three sentence prose verdict for each of the six
  dimensions above.
- A summary "Step-1 risk if submitted unchanged" of *low / medium
  / high / critical*, justified against the dimensional verdicts.

## Readability of the synthesised memo

The synthesised memo is read by busy, cross-disciplinary panel
members who may not be specialists in the proposal's field and may
not be native English speakers. Write so that reader can act on
every finding without a glossary or a second tool. Both rules below
cost no substance:

- Self-glossing codes. Whenever the memo prints a score-cap code —
  in a verdict, a finding, or the hand-off — print its plain
  meaning in the same breath, every time, even at the cost of
  repetition. Never emit a bare "CAP-A". Write, e.g., "CAP-B
  (ambition asserted with no mechanism or fallback)". A reader who
  never saw the cap definitions must be able to decode it on the
  spot. (The cap glosses in the six dimensions above are the source
  wording.)
- Banned phrasings (closed list; no technical content, a
  non-specialist cannot decode them — write the literal point
  instead). This does NOT license dropping or softening any named
  theory or technical term — keep those verbatim and add a short
  gloss; never swap a precise term for a vaguer one. Replace the
  term on the left with the plain meaning on the right:
    - "lane" / "pick the lane": name the actual option or framing
    - "spine": the central claim or argument
    - "knife" / "sharpest knife": the strongest argument
    - "moat": what rivals cannot easily replicate
    - "hinge": the connecting mechanism
    - "altitude" (of a claim): the level of the claim
    - "delta" (as contribution): what you add beyond prior work
    - "wire" / "circuit" / "parallel monologues": connect one
      point to another so they speak to each other
    - "surface-polish pass": a light copy-edit
    - "evidence legs": the supporting evidence
    - "leverage" / "per sentence spent" (as a vague impact
      metaphor): the changes that help most for the least
      rewriting
    - "score-killing" (in prose): would materially lower the score
    - "fundable-shaped": a strong idea with a presentation problem
    - "staged against a weak opponent" / "straw man": compared to
      a literature that is easy to beat
  Do not use software-ticket words in prose — write "would sink the
  proposal" / "would not sink it on its own" rather than "blocking"
  / "non-blocking". Severity stays HIGH / MEDIUM / LOW (see the
  severity ladder below), each printed with its one-line meaning.
  Do not use symbol shorthand ("A -> B", "X <-> Y") — write the
  relationship as a sentence. Do not compress a finding into a
  two-noun stack ("method-claim mismatch") — write the sentence.

## Severity ladder for individual findings

Within the rubric, findings are HIGH / MEDIUM / LOW:

- **HIGH:** would on its own cause a B or C score at Step 1, or
  would be the focus of a panel meeting at Step 2. Triggers a
  named score cap.
- **MEDIUM:** would drop a 5 to a 3 or 4 in the affected
  sub-question; would not on its own kill the proposal.
- **LOW:** worth fixing; not decisive.

Severity is a property of the draft, not a quota. Do not invent
HIGH findings.

## Disagreement rule for the cross-critique

In Round 2, when one role stream disagrees with another role
stream's finding, the disagreement is logged. In Round 3 (if
triggered) or in synthesis, the disagreement is resolved by
re-reading the relevant draft passage. The synthesis cannot
"merge" a disagreement by averaging it; either the disagreement
is reconciled by re-grounding in the draft, or the finding is
moved to the "points rejected" section.

## Anti-invention discipline

The synthesis cannot introduce findings that are not present in
the Round 1 or Round 2 packets. It can promote, demote, or
reject findings. It can flag a "gap I notice but no role stream
named" only by writing it in the "points to consider" section
with a label that it was not present in the audit packets.

## When this rubric does not apply

This rubric is for ERC Starting and Consolidator Grants only. It
is not calibrated for ERC Advanced, Synergy, Proof of Concept, or
ERC Plus grants. It is not calibrated for non-ERC funding
agencies. For empirical-paper audits, use the default mad-research
rubric (restored from
`rubric.md.empirical-paper.bak` after backing up before
overwriting).
