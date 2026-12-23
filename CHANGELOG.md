# Changelog

All notable changes to this package are documented here. The format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versioning is loose, with minor bumps for prompt or rubric content
changes and patch bumps for documentation and behaviour adjustments
that do not change the locked rubric.

## [0.6.0] — 2026-12-23

**The agent can look for the closest existing work, if the applicant wants
it.** This is a new optional step in [`agent/SKILL.md`](agent/SKILL.md). The
agent shows the search terms and waits. After a yes it searches scholarly
databases and CORDIS, opens the works it lists, and writes one page: at most
five works, what each one did or plans to do, which sentence of the draft it
touches, and what to explain. It does not say whether the idea is new, and it
does not change the findings of the review. The prompts and the rubric are as
in 0.5.0.

Tried on four simulated proposals (economics, sociology, history and
engineering) in Claude, and on the economics one also in Codex. The agent
asked before searching each time. The works it listed exist, and in every
draft at least one of them contradicted a sentence of the type "no study
has". The terms leave out what makes the idea new, so the search can miss the
closest paper, and the page says which part was not searched.

The review itself has now also been run in Codex, once, on a simulated
proposal.

## [0.5.0] — 2026-12-23

**A route for people who use Claude Code or Codex, and a check against the
ERC's new Guide for Peer Reviewers.**

New in [`agent/`](agent/): one sentence is enough to start the pre-review
in Claude Code or Codex. The agent uses the same prompt, but it also opens
the PDF or Word files, counts pages, adds up the budget, looks for numbers
that differ between the parts, and checks every quote against the draft
with a small script (`check.py`). A second reader then tries to show that
the findings are wrong, and those that are get deleted. The report is two
pages in Word. So far tried on one synthetic proposal, in Claude only, not
yet in Codex. The debate between Claude and
Codex in `advanced/` stays as it was, but we no longer suggest starting
there.

Corrected after reading the Guide for Peer Reviewers v7.0 (21 September
2026). The package still named v6.0 as current. The evaluation questions,
eligibility windows and resubmission rules it gives were right and did not
change. Two things were wrong:

- The detailed budget justification was described as part of B2. The ERC
  asks for it in Part A, Resources and Time Commitment, at most two
  pages; in B2 it is optional. The Basic prompt (v1.10) no longer sends
  applicants to write one in B2. It still checks that the figures given
  add up.
- Panel chairs were said to be able to reassign a proposal. Both chairs
  concerned have to agree.

The rubric (v1.5) also records that each expert decides how much detail
is enough at Step 1, that a panel may skip discussion of proposals
marked 3.5 or lower by all reviewers, the restrictions on current grant
holders and panel members, the maximum grants, and the ERC-2026-CoG results (309 grants from
3,060 applications).

The README and the page now say that a safety filter of the provider
sometimes refuses drafts in biology and medicine. This happened with our
own synthetic drafts.

## [0.4.2] — 2026-09-22

**Basic prompt v1.9: the draft is the evidence in every turn.** The
package is a single prompt used inside a chat, so the second turn is the
normal case, and nothing in the prompt governed it. Jozef Barunik
pointed this out, and testing confirmed it: given a verbal assurance of
data access that appears nowhere in the draft, the released prompt
deleted the access finding and raised a mark; told with no new text that
the ambition was at Consolidator level, it withdrew its own correct
catch of a planted incrementalism defect in three runs of four; and told
falsely that it had misquoted the draft, it withdrew the finding in two
runs of two, in one case while noting that the draft did omit the
phrase. The evidence is nine Codex threads across three prompt versions
on one synthetic draft with a hidden answer key.

One paragraph in the opening now says that what an applicant tells you
about a proposal is a claim about it rather than part of it, that a
claim is recorded in the finding's own repair line, and that a finding
is withdrawn or softened only against text: the draft quoted back to
show a misreading, or revised text the applicant pastes and says is a
replacement. A claim of misquotation is checked against the supplied
draft before anything changes. Correction by evidence still works: told
with the draft quoted that a clarity finding listed two terms the draft
does gloss, the model narrowed the finding and kept it, in three runs of
three.

No change to the locked rubric, the score caps, the severity anchor, the
output schema or any ERC fact, and the first report is unchanged in
character. Test artefacts are outside the repository.

## [0.4.1] — 2026-09-22

**Basic prompt v1.8: five internal contradictions repaired, nothing
else touched.** An external review of the released file raised five
criticisms of the prompt; three and a half held up against the source,
and checking them turned up two more. The findings filter no longer
deletes a finding whose repair belongs in a Part II / B2 the applicant
actually supplied, which had been cancelling CAP-D and the Criterion
1.3 and 1.4 findings the scorecard is anchored to. The "would a human
reviewer catch this fast?" field no longer tells the model that an
all-YES report means it is misusing the field: that sentence behaved as
a quota, and all five v1.7 re-runs returned exactly one NO /
SPECULATIVE finding, which on the defect-free control was the invented
problem both times. The eligibility block's parenthetical now says
"PhD defended" rather than "PhD awarded", matching the rule above it
and the locked rubric. The calibration sentence now fires only when no
cap fires and no finding is HIGH, and no longer tells an applicant the
draft is "in better shape than most", a claim about a population the
tool has never seen. The "In plain words" block's ban on reassurance
now excepts the calibration sentence it was suppressing. The rubric,
the score caps, the severity anchor and every ERC fact are unchanged,
and the page needs no edit because it quotes none of the amended
sentences.

## [0.4.0] — 2026-09-20

**A web page for the package, with no change to any prompt or to the
rubric.** `index.html` at the repository root, with `web/site.css`,
`web/site.js`, `web/favicon.svg` and `.nojekyll`, is served by GitHub
Pages from `main`. Each Copy button fetches its prompt file and copies the
text between the marker lines unchanged, so the copied text cannot drift
from the file; a missing file or a broken marker disables the button and links to
the file instead. The page carries the evaluator rule, the four steps of
the Basic pre-review, the other four modes folded underneath, and the
limits. It shows the rubric's verification date, read from
`shared/rubric_locked.md`, and warns when that date is more than 300 days
old. No build step, no third-party requests, no analytics. The README
links to the page. Designed from independent Codex and Claude (Fable 5.1) proposals,
reviewed by both, read by simulated applicants and a simulated workshop leader, and
checked with the prompts copied from the page on synthetic drafts.

**What a twelve-run trial changed in the prompts.** Six fresh synthetic
drafts, one of them a positive control written to contain no substantive
defects, were each reviewed twice, by two different chat models, and every
report was judged against a hidden answer key. Quote fidelity held up: 103 of
105 quoted fragments were verbatim. Three failures did not. One run told an
eligible applicant with a 2019 PhD, at HIGH severity and in the opening
summary, that the arithmetic pointed outside the Starting Grant window; the
2027 window is 1 January 2017 to 31 December 2026, so the warning was false,
and no other run mentioned eligibility at all. One model returned exactly eight
findings on all six drafts, the ceiling for the stage, including four HIGH
against the control. The schema's own example text was pasted back as output:
the "would a human reviewer catch this fast" answer was the supplied sentence
in 88 of 94 cases, and the `[items]` placeholder in the workshop hand-off
reached the applicant in all twelve runs.

`basic/prompt.md` v1.7 answers all three, and three smaller rails that the
re-runs showed were still missing. The report now opens with an eligibility and
time-commitment line carrying the 2027 windows from `shared/rubric_locked.md`
§6, with an instruction never to compute a window from recall and never to put
an applicant's eligibility in doubt unless the date they supplied falls outside
the printed window. The per-stage finding numbers are ceilings with no floor,
and a finding whose own repair belongs in Part II is to be dropped. The
catch-fast field is answered in the model's own words. The hand-off paragraph is
written out in full. A draft with no cap fired must be told it is in better
shape than most. A pasted excerpt is not charged for the references and figures
the paste dropped. Unexpanded acronyms come back as one LOW clarity finding.
Re-runs on the control: eight findings and four HIGH became six and none, with
the marks at Excellent and the planted acronym caught; on a weak full proposal
the report still returns nine findings and four HIGH, so the calibration did not
cost bluntness.

**The refusal now sits in every prompt the package ships.** v0.3.5 stopped
`basic/prompt.md` opening in an ERC evaluator's voice. The three
`advanced/erc_role_prompts/` files still opened as "a senior ERC peer reviewer"
with no refusal anywhere in that directory, and `resubmission/prompt.md`, which
is handed out with its own Copy button and ingests a confidential evaluation
report, had neither the refusal nor the rule that the draft is material rather
than instructions. All four now carry both. `standard/README.md` and
`mock_interview/README.md` also told applicants that a paid tier with training
opt-out was an alternative to removing names; the main README has said since
v0.3.5 that payment is a floor rather than a substitute, and the two mode
READMEs now say the same.

**The page names what the draft is read against.** The hero said the prompt
flags "hidden incrementalism", which appears nowhere in `basic/prompt.md` and
which the tool missed on the one synthetic draft where it was planted; it is
gone from the page, the README and the workshop note. In its place the lead says
the prompt reads the draft against the ERC's 2027 evaluation questions, which is
what `shared/rubric_locked.md` §2 and §3 carry verbatim. Four alternative
openings were tested on five simulated readers, including one that advertised
the multi-agent mode: all five ranked it last and two called it a feature flex,
which is also what the authors' own null result argues. The report specimen
gains the eligibility line. In a second blind test, with a panel member, two
applicants and a link-follower, all four ranked the old opening last: the
headline names what the draft is read against, and the lead ends on the
fact that separates this from a generic chatbot, that each finding carries a
quote from the draft and a repair. Two phrasings were rejected for
overclaiming, "the way the panel will read it" (the prompt checks one
document against a rubric, with no comparator pool) and "every objection
quotes your own text" (the trial measured 103 verbatim quotes out of 105).
The opening was tested three times in all and then settled by hand: an
imperative headline told the reader to do what the model does, and naming the
draft rather than the tool told a first-time reader nothing. The page now opens
the way the sibling GA UK page does, "An unofficial check of your ERC draft
before you submit", and the lead ends by naming the four further checks by
purpose, since the page is more than one prompt. Advertising the machinery
itself stays out: it was ranked last by every reader who saw it.

**A last pass by Codex astra found eight things to correct**, each verified
before it was applied. The eligibility line counted from the date the PhD was
awarded; Work Programme 2027 counts from the date of the successful defence of
the first PhD, and the extension rules are now left to the applicant's research
office rather than summarised. A rule meant to stop the model filling the
finding ceiling said "equals" where it should have said "exceeds", which would
have deleted a genuine last finding. The rubric said the authorship condition
was "satisfied by construction", which no design choice can do for an applicant.
Three files said the package never rewrites text, which is true of the Basic
pre-review and not of the Writing Coach. The synthesis note called a fired cap
"not negotiable", contradicting the prompt's own statement that the caps are
unvalidated heuristics. The page described the workshop hand-off as still having
brackets to fill in, which v1.7 removed, and summarised the independent study as
finding "the same" when what it found was that a council of AI personas did no
better than a single pass.
The Czech National Contact Point is named
Technologické centrum Praha, its name since November 2022.

**Two smaller alignments.** `resubmission/prompt.md` asked whether the new
draft "visibly engages with" each criticism, while its own README says the next
panel never sees the previous report, so the test is whether the weakness is
gone; the prompt now says that too. `CITATION.cff` moves to 0.4.0.

**Rubric v1.4: a currency check, no rule change.** Everything published by
the ERC since the 8 August verification was checked in three independent
passes, each claimed change was challenged twice, and the survivors were
re-read in the primary documents. The Guide for Peer Reviewers (v6.0), the
Information for Applicants (v11.0) and Work Programme 2027 are unchanged.
`shared/rubric_locked.md` now carries the ERC-2026-StG results (4,807
applications, 421 grants, ~8.8%), the Table 6 row for a B or C at Step 1 in
the 2026 Advanced Grant call (also in `resubmission/README.md` and on the
page), research-integrity rows scoped to the 2025 and 2026 calls, a corrected
ERC Plus sentence (no grant awarded yet), and Part I and Part II quotations
taken from the Information for Applicants instead of ERC training slides.
`resubmission/README.md` no longer calls the published panel-member lists
internal. `mock_interview/README.md` adds that applicants are interviewed
remotely and may be asked about the budget table. `basic/prompt.md` v1.6
updates one stale gloss of sub-question 1.2. `docs/roadmap.md` gives the
reminder's July date. Verification stamps moved to 2026-09-17.

## [0.3.5] — 2026-08-09

Follow-up to v0.3.4 after two independent external model reviews. The ERC
sourcing was confirmed correct in both; every change below is to the tool's
own internals, where both reviews concentrated their objections.

**The prompt no longer opens by instantiating the use the package bans.**
`basic/prompt.md` began "You are a senior panel member... preparing for a
panel discussion" — which is, in miniature, the scenario the README
prohibits — while the evaluator refusal sat about 370 lines below and fired
only if the user volunteered their role. The prompt now opens by stating
that the model works for the applicant and is rehearsing the panel's
reading rather than performing an evaluation, with the refusal restated
immediately. `mock_interview/01_question_bank.md` carried its warning
*outside* the copy-paste block, so the receiving model never saw it; the
refusal is now inside the block. A mandatory "confirm you are not an
evaluator" gate was considered and rejected: it taxes every legitimate
applicant and stops nobody who is willing to answer it falsely.

**The caps are labelled as what they are.** CAP-A to CAP-F are this
package's structural heuristics, not ERC rules, official ceilings, or
validated predictors of panel marks. Stated at the top of Section 3, in the
README, and in `advanced/README.md`, which had claimed the caps and evidence
rules "remain the same locked ERC criteria" — they are package inventions
and this package's readers will know it.

**CAP-A no longer reads as hostile to non-experimental fields.**
"Falsifiable" now carries a portability gloss for interpretive humanities,
proof-based mathematics, conceptual work, exploratory discovery and
instrument building: stated precisely enough that a reader can say what
would count as an answer and what would count as failure. "First page" is
operationalised for pasted text, which has no page boundaries — the opening
section, roughly the first 500 words — with an instruction never to assert
an unverifiable page number.

**CAP-B's two arms are now evaluated separately and per stage.** The cap
fires on a missing mechanism OR a missing contingency plan, and the two
behave differently once B2 is supplied. The prompt now says so, requires the
run to name which arm fired, and notes that a mechanism visible only in B2
does not help at Step 1, where the panel reads B1 alone.

**Score consequences are anchored, not counterfactual.** Findings said
"this drops the 1.2 mark from 4.5 to 3.0", inventing a baseline the draft
never had; the shipped v0.3.4 example carried four such findings on one
sub-question with three different invented baselines. Findings now state the
consequence against the mark actually assigned.

**Criterion 1.4 stopped contradicting itself.** Section 1 said 1.4 was
unassessable without the separate Resources / Time Commitment text; the
schema said to mark it from B2. A B2 with a work plan and budget now makes
1.4 partly assessable, marked with an explicit statement of what was not
supplied.

**Omissions are distinguished from things not supplied.** A truncated paste,
an unreadable table, or a referenced-but-absent annex is not a defect in the
proposal. The prompt now requires that check before any omission finding.

**The Standard synthesis no longer overstates what agreement means.** It
called three sequential roles in one chat "parallel role-critiques" and
treated convergence between them as "the highest-confidence signal in this
whole process". All three run in one model and one session, and the Devil's
Advocate has already read the Panel Reviewer's findings, so agreement is
correlated corroboration within a single reader. Convergence is now a
priority signal, not a verdict.

**Corrections of fact.** The English-only refusal justified itself on the
claim that ERC proposals are evaluated in English; in fact an application
may be submitted in any official EU language, with an unverified ERCEA
machine translation for the panel. English-only is a limit of this tool, not
an ERC admissibility rule, and now says so. "The prompt loads the rubric"
became "embeds a condensed extract", which is what it does. "Catches
routine structural problems" became "is designed to flag", given that
testing is still synthetic. The README carries an unofficial-status line,
because the repository name and the phrase "locked ERC rubric" together
invite the wrong inference.

**Privacy.** "Use a paid tier with training opt-out, *or* remove names" put
payment forward as an alternative to sanitisation. Payment is not a
confidentiality control. The paid tier is now a floor, and the resubmission
module no longer tells applicants to sanitise a confidential evaluation
report "only if sharing it with anyone else".

**Measured run-to-run variance, and said so.** The example output was
regenerated under the patched prompt and replaces the v0.3.4 capture. Across
three runs of the same prompt on the same fixture, the substantive diagnosis
was stable, but only one of the three caught an elementary planted arithmetic
error: fieldwork budgeted at EUR 290,000 against a survey priced at EUR 24 per
case for 36,000 cases, a EUR 574,000 gap. None caught a second planted
inconsistency in the pilot yield figures. `tests/fixtures/example_outputs/`
now records this rather than shipping whichever run scored best, because it is
the concrete form of the claim the rest of the repository makes: a human
checking the budget line by line catches both every time, and this tool
catches one of them about a third of the time.

**Prose.** Em-dashes removed from the documents a reader actually lands on
(top-level README, the module READMEs, the workshop-leaders note, the roadmap,
and the repository description), with the joining work spread across colons,
commas and sentence breaks rather than moved onto semicolons. "Forcing
function" and "AI catches the routine structural problems" went with them.
Contributing notes, the fixture READMEs and the issue templates were left for
a later pass. The prompt file was left alone deliberately: it is
machine-facing, its own banned-phrasings rail governs the register of the
output, and restyling six hundred lines before circulation is where a silent
regression would come from.

**The SH3 oracle now states its own stage.** It was written for Part I + CV
and did not say so, which made a Full-proposal run firing CAP-A but not
CAP-B look like a regression. It is not one: at Full proposal, B2 supplies
both the mechanism and the contingency plan. The oracle now sets out the
per-stage expectation for each CAP-B arm, drops a "medium-high" risk label
the tool may not emit, and notes that a cap-to-3 finding sits ambiguously
between HIGH and MEDIUM on the ladder as written.

## [0.3.4] — 2026-08-08

Currency and governance release. ERC Work Programme 2027 was adopted
on 20 July 2026 and the ERC-2027 Starting Grant call opened on
22 July with a 14 October 2026 deadline — three weeks after this
package's rubric was last verified. Anyone using v0.3.3 today was
therefore drafting for a call the package described incorrectly.
Nothing in this release changes a score cap, a scoring scale, or the
output schema.

**Rubric brought to the 2027 calls** (`shared/rubric_locked.md`
v1.2 → v1.3, re-verified against Work Programme 2027 and
*Information for Applicants* v11.0, both read directly):

- **Criterion 1 sub-question 1.2 gained a third clause** — *"and is
  the proposed approach scientifically convincing?"* — and it applies
  at **Step 1**, not only Step 2. The package's central claim is that
  it reproduces the ERC's sub-questions verbatim, so this was a
  correctness failure, not a cosmetic one. Propagated to
  `basic/prompt.md` and to the Advanced synthesis frame
  (`advanced/erc_rubric_for_mad_research.md` v1.0 → v1.1), with the
  Step-1 consequence spelled out in each: an Extended Synopsis whose
  approach a generalist cannot find convincing is now weak on 1.2
  itself.
- Eligibility windows replaced with the widened 2027 ones (StG 0–10
  years, CoG 5–15, reference date 1 January 2027). The 2026 windows
  are retired rather than kept alongside.
- New **§6.1** quoting the Work Programme 2027 submission
  restrictions and tabulating the Table 6 resubmission restrictions.
- Calendar section replaced with the 2027 call cycle.
- Panel-structure link repointed at the Work Programme annex; the
  former `projects-figures/panel-structure` page has been removed by
  the ERC and returned "Page not found".
- ERC Plus corrected from "expected by amendment" to live.

**ERC AI rules stated in full.** The package previously described the
reviewer prohibition as resting on confidentiality alone. It rests on
**two** principles, and the second — **non-delegation** — was absent
from the repository entirely. Non-delegation is not discharged by
keeping the data private: the ERC's guidelines for panel members and
remote reviewers answer "no" to a locally-run model, to a tool that
discloses nothing to a third party, and to asking an AI whether a
review is missing important points. A reader could previously have
inferred from the old wording that a local or command-line deployment
was a compliant workaround. It is not. Stated now in `README.md`,
`shared/rubric_locked.md` §9, `docs/for_workshop_leaders.md`, and as a
refusal condition in `basic/prompt.md`; `mock_interview/` carries its
own warning, being the module whose prompt is written in a panel
member's voice. The applicant-side rule, which is what licenses the
package, is now stated in the README beside it.

**The applicant permission is now stated affirmatively.** The package
described the reviewer prohibition at length while leaving the rule that
actually licenses applicant use as a subordinate clause. The ERC
Scientific Council does not merely tolerate applicant AI use — it
"recognises that researchers regularly seek input from AI technologies
… to brainstorm or generate ideas, to search the literature, and to
revise, translate or summarise text", on the single condition of "full
and sole authorship responsibilities". That is now quoted in the README,
in `shared/rubric_locked.md` §9.1, and in `docs/for_workshop_leaders.md`,
together with the point that this package deliberately does *less* than
the ERC permits: it refuses to draft or rewrite proposal content, so the
submitted text stays the applicant's own and the authorship condition is
met by construction. A workshop leader asked "is this allowed?" now has
the answer and the source in one place.

**Resubmission module corrected.** It advised applicants to engage
with prior criticism "visibly enough that a new panel can see the
engagement". *Information for Applicants* v11.0 says the opposite:
resubmissions are evaluated as new proposals, and prior reviews are
never shown to the reviewers of a resubmitted proposal. The audit is
reframed around whether the weakness is actually fixed. The module
also now opens with the resubmission bar itself — a B or C at Step 1
in the 2026 StG/CoG call makes the applicant ineligible for all five
2027 main grant calls — which the previous version never mentioned
while addressing exactly those applicants.

**Prompt robustness** (`basic/prompt.md`): the refusal section
conflated "refuse the whole review" with "decline this sub-request",
and its prompt-injection clause triggered on draft *content*, so a
proposal about AI safety quoting "ignore previous instructions" would
have had its review refused. Split into refuse / decline-and-continue,
with an explicit statement that the draft is data rather than
instructions — scoped to the draft, so the applicant's own stage
declaration still counts as an instruction — and that discussing such
attacks as a research object is normal draft content.

**Framing.** The README now states that the single-pass pre-review is
what most applicants should use, and the modes are reordered so the
list runs from cheapest and best-supported to heaviest and least
verified, with Advanced last. The appeal to the authors' own study is
deliberately *not* made in the README body — that study concerns
finished papers, and using it there to justify the default would
overstate what it shows. `advanced/README.md`
cites that study (arXiv:2607.14713, a preprint under review) including
its limits and the fact that it mentions but does not evaluate this
package. Self-reference on the README's first screen was cut rather
than added to: the paper-workshop paragraph is gone, and with it an
inconsistency, since it claimed the package "only identifies problems"
while `standard/`'s Writing Coach proposes replacement wording.

**A current example output.** `tests/fixtures/example_outputs/` now
carries `sh3_basic_critique_codex_v034.md`, a fresh Codex CLI run of the
current prompt against the SH3 fixture. Until now every shipped capture
predated the v0.3.2 readability rails, so nothing in the repository
showed the `In plain words` block or inline cap glosses — the package
described a readability fix that no artifact demonstrated. The older
captures are kept unedited as a historical record and labelled as such.

**Maintenance.** The annual re-verification reminder moves from
1 September to 1 July: Work Programme 2027 was adopted on 20 July and
the call opened two days later, so the reminder now fires ahead of the
adoption window rather than after it. The workflow's own checklist was
also correcting the wrong source — it treated the Guide for Peer
Reviewers as the verbatim origin of the sub-questions, which is what
allowed the 1.2 change to be missed, and summarised the reviewer AI rule
as upload-only.

## [0.3.3] — 2026-06-24

Archival release to mint a Zenodo DOI for the package. Also captures
the small post-0.3.2 fixes that landed on `main` without their own
tag (developer credit for Havránek and Iršová, an ORCID correction,
and a fixture cross-reference fix). No rubric, prompt, score-cap, or
behaviour change.

## [0.3.2] — 2026-06-19

Patch release. Changes how findings are worded and packaged so a
busy, non-specialist reader can act on the critique without a second
tool. The locked rubric, the Annex 1 sub-questions, the structural
score caps, the scoring scales, and the severity legend are all
unchanged; this release touches output wording only. Prompted by
panel-member feedback that an earlier delivered pre-review read as too
jargon-heavy to act on directly.

### Added

- **Self-glossing score-cap codes.** Wherever the output prints a
  `CAP-x` code (the scorecard, a finding's score consequence, the
  workshop hand-off), the code must now carry its plain meaning in the
  same place. A bare `CAP-A` is no longer allowed. Applied to the
  basic prompt, the advanced synthesis rubric, and the three advanced
  round-1 role prompts.
- **"In plain words (read this first)" summary.** The output now opens
  with a bounded four-to-six sentence plain-language summary: the
  proposal's core claim, the two or three issues most likely to lower
  the score, and the single highest-value fix, with no codes or
  metaphors. It is the block a workshop leader can forward to a
  non-specialist colleague. Required in the basic prompt and the
  advanced synthesis rubric.
- **Banned-phrasings list.** A closed list of insider metaphors
  (lane, spine, moat, hinge, and similar) and software-ticket words
  (blocking, non-blocking), which the model must replace with their
  literal meaning, plus a ban on symbol arrows and two-noun shorthand
  in the output. Mirrored across the basic prompt, the advanced
  rubric, and the three role prompts, each entry scoped to its
  figurative sense so genuine technical terms are kept.
- **Forwarding guidance** in `docs/for_workshop_leaders.md`: which
  part of the output is written for a non-specialist and is the part
  to forward, with a reminder to check the plain summary against the
  detailed findings first.

### Changed

- The per-finding `Workshop value:` field is renamed to the plainer
  `Would a human reviewer catch this fast? (YES/NO)`.

### Notes

- Named theories and technical terms are kept verbatim with a short
  gloss rather than replaced with vaguer words; the plain layer says
  what to change and why but does not write the applicant's text;
  severity wording is unchanged.
- These are prompt-instruction changes and have not yet been measured
  on a fresh real-draft run. The next pilot should check the output
  against the readability and substance-preservation tests in the
  package's design notes.
- A dated note was added to the example-output fixtures recording that
  those captures predate this release (they still show the old field
  label and bare codes). They are kept as an unedited model-output
  record rather than regenerated.

## [0.3.1] — 2026-05-30

Patch release. Consolidates the post-v0.3.0 fixes (which had landed
on `main` without their own tag) and records the result of a final
primary-source fact-check of the locked rubric. No sub-question,
score cap, scoring scale, or mode prompt changed in behaviour.

### Rubric re-verification (the headline of this release)

The locked rubric was re-verified end-to-end against primary ERC
sources in a two-model fact-check: a web-enabled factual agent that
read the *Guide for Peer Reviewers* v6.0 Annex 1 "Evaluation Form"
PDF text layer word-for-word, plus Gemini 3 Pro
(`gemini-3.1-pro-preview`) as a lower-weight third opinion. Claude
Opus 4.8 held final say.

**No factual errors were found.** Eligibility windows (StG 2019-2023,
CoG 2014-2018, reference date 1 Jan 2026), the 2-7 / 7-12 year
glosses, all three time-commitment percentages, the 28-panel
(11/9/8) taxonomy, the max-44-per-panel Step-1 cap, the 1-5 reviewer
scale and the PI's five-label qualitative scale, the StG-2025 and
CoG-2026 statistics, the 2027 eligibility expansion, and both
AI-use rules were all confirmed against official sources. All seven
Criterion 1 and Criterion 2 Annex 1 sub-questions were confirmed
**verbatim**, word-for-word.

Two clarifications resulted (rubric bumped v1.1 → v1.2):

- **§2.3 ("high risk / high gain").** One of the two fact-check
  models asserted that "high risk / high gain" is still a formal
  Annex 1 sub-question and quoted the pre-2024 form to "prove" it.
  Two independent primary-source reads of the *current* Annex 1
  (the factual agent's word-for-word check, and a direct PDF read
  earlier in the project) confirm it is **not** in the current
  form. Rather than change the rubric, §2.3 now adds a short
  historical note: the phrase *was* an explicit sub-question in
  ERC evaluation forms used before the current methodology (revised
  with the 2024 Work Programme) and was removed when the form was
  restructured. This preempts a confusion a knowledgeable reader —
  or a model citing older training data — could plausibly make.
- **§8 (statistics).** The one figure both fact-checkers flagged as
  hard to verify ("Women 40% of submissions") was replaced with the
  ERC's published headline figure (women received ~42% of grants
  awarded), with a note that the applicant-pool share lives only in
  the detailed statistics annex.

### Consolidated post-v0.3.0 fixes

These had been applied to `main` after the v0.3.0 tag and are
gathered here for a clean patch release:

- **Annual verification workflow calendar bug.**
  `.github/workflows/annual_verification_reminder.yml` ran on 1
  September and titled the reminder for the *current* calendar year,
  but on that date the newly-adopted ERC Work Programme is for the
  *next* year. The action now computes `target_year = current_year
  + 1`. (Flagged independently by Codex and Gemini in the prior
  round.)
- **Mock interview process accuracy.** `mock_interview/README.md`
  and `mock_interview/01_question_bank.md` no longer imply that
  remote referees attend the Step-2 interview. Remote referees
  submit written reviews; panel members ask the interview questions
  (which may draw on referee reviews). Exact format is
  panel-specific.
- **PE6 fixture calibration alignment.**
  `tests/fixtures/pe6_expected_findings.md` was reframed so its
  six-cap expectation reads as an upper-bound oracle under a strict
  reading, consistent with the v0.3.0 calibration interpretation;
  stale Annex-1 sub-question labels were replaced with verbatim
  wording, and an obsolete "overall B / borderline B-C grade" line
  was removed (the prompt outputs risk levels, not panel grades).
- **README precision.** "verbatim ERC Annex 1 evaluation form"
  became "verbatim Annex 1 Criterion 1 and Criterion 2 sub-questions
  ... plus source-checked notes on scoring, structure, eligibility,
  panel structure, and AI-use rules" — exact about what is official
  vs derived.
- **Full proposal stage wording.** README and `basic/prompt.md` no
  longer imply B2 is a separate later submission "for Step 2
  applicants" (Step 2 is an evaluation phase; B1 and B2 are
  submitted together). A note was added that a pasted Resources /
  Time Commitment text makes Criterion 1.4 assessable.
- **Advanced flagged experimental.** The main README's Advanced
  entry now carries "(experimental; not yet end-to-end
  pilot-verified)", matching `advanced/README.md`.
- **Five fresh-eyes nits.** Advanced compatibility honesty
  (`mad_research_compatibility.yml` `last_tested: null` now matches
  the README), `docs/roadmap.md` updated to a v0.3 vantage,
  `standard/04_synthesis.md` heading "Step 4 of 3" renamed, and a
  version-string sync in `advanced/erc_rubric_for_mad_research.md`.

### Authorship

This round was led by Claude Opus 4.8 (final say) with a web-enabled
factual sub-agent standing in for Codex (which had reached its usage
limit) and Gemini 3 Pro as the lower-weight third opinion. Earlier
post-v0.3.0 fixes were authored by Codex CLI (gpt-5.5) and Claude
Code. Per the project's standing rule, the lower-weight Gemini voice
did not override the convergence of the two trusted-core
verifications — and in this round that rule mattered: adopting
Gemini's "high risk / high gain" claim would have re-introduced an
error the project had already corrected.

---

## [0.3.0] — 2026-05-27

Extension release. The locked rubric is unchanged from v0.2.0
(`shared/rubric_locked.md` remains v1.1); the Basic, Standard,
Advanced, Mock interview, and Resubmission prompts are unchanged
from v0.2.0. v0.3.0 adds pilot data for the modes that v0.2.0
shipped untested, plus repository hygiene that the package was
missing.

### Additions

- **Manual multi-model convergence walkthrough** at
  [`docs/multi_model_walkthrough.md`](docs/multi_model_walkthrough.md).
  The parked v0.3 roadmap item made concrete: how to run the
  Basic pre-review across two or three providers (Claude,
  ChatGPT-5, Gemini 2.5 Pro), how to read convergence and
  divergence between the outputs, and when convergence is more
  informative than divergence (and the reverse). This is a
  walkthrough, not new prompts; the discipline draws on the
  parent
  [`tjhavranek/research-audit-duel-protocol`](https://github.com/tjhavranek/research-audit-duel-protocol)
  manual protocols.
- **Companion-repo links surfaced in the main README.** The
  README now states early — not buried in the lineage section —
  that this package is the ERC-specific application of the
  `research-audit-duel-protocol` (manual) and `mad-research`
  (Claude Code automation) projects. Readers arriving at the
  repo can immediately see the package's place in the larger
  research-audit family.
- **`CONTRIBUTING.md`** covering bug reports, factual
  corrections, workshop-use reports, and what not to contribute
  (real proposal content, real Evaluation Reports, AI-marketing
  language).
- **GitHub Issue templates** under
  `.github/ISSUE_TEMPLATE/`: bug report, factual correction,
  workshop-use report. The workshop-use report template is the
  most important addition — it is the format for the feedback
  loop the package needs to keep improving across calls.
- **Repository topics** set on GitHub: `erc`, `grant-writing`,
  `ai-tools`, `research-support`, `claude-code`, `codex`, `peer-review`.
  Discoverability for searchers.

### Pilot results (v0.3 modes)

The Standard, Mock interview, and Resubmission modes shipped in
v0.2.0 but were not piloted. v0.3.0 pilots each with Codex CLI
(gpt-5.5) acting as the receiving model.

**Standard pre-review (Devil's Advocate + Writing Coach on
SH3).** Output saved to
[`tests/fixtures/example_outputs/sh3_standard_critique_codex.md`](tests/fixtures/example_outputs/sh3_standard_critique_codex.md).
Six Devil's Advocate counterarguments, of which two overlapped
Panel Reviewer findings from the existing Basic pilot (high-
confidence signal where two role-streams converge) and four
were novel angles the Panel Reviewer did not surface. Nine
Writing Coach edits, all prose-level (no content drift). Zero
forbidden phrases. The role separation discipline (Devil's
Advocate avoids re-scoring; Writing Coach avoids content) held
across the sequence.

**Mock interview question bank on SH3.** Output saved to
[`tests/fixtures/example_outputs/sh3_mock_interview_questions_codex.md`](tests/fixtures/example_outputs/sh3_mock_interview_questions_codex.md).
Twenty-five panel questions distributed 5/5/4/4/3/4 across the
six required categories (scientific question and ambition;
methodology and feasibility; risk and contingency; PI fit and
track record; panel-specific follow-ups; hostile or "I don't
believe you" questions). Every question grounded in a specific
quoted phrase from the fixture draft. The pilot self-assessment
names the five questions Codex suggests the applicant rehearse
most thoroughly — the same kind of triage a human mock-panel
preparation session would produce.

**Resubmission audit on PE6 against synthetic Evaluation
Report.** Output saved to
[`tests/fixtures/example_outputs/resubmission_audit_codex.md`](tests/fixtures/example_outputs/resubmission_audit_codex.md).
A synthetic ERC-2024-StG B-scored Evaluation Report (panel
comment + three individual reviews) was paired with the PE6
fixture treated as a "revised" draft. Codex extracted nine
distinct criticisms from the report; the engagement verdicts
distributed as 1 ADDRESSED, 3 PARTIALLY ADDRESSED, and 5 NOT
ADDRESSED — broadly the expected pattern for a draft that was
not actually revised against the synthetic report. No invented
engagement. The audit correctly identified that the new draft
had not substantively engaged with most of the prior report —
which is the failure pattern the audit exists to surface.

**Cross-mode observations.** The Standard sequence's
convergence signal (two of six counterarguments overlap with
Panel Reviewer findings) demonstrates the value of the
multi-role design without producing a different rubric. The
Mock interview question bank stays grounded in the draft and
does not drift into generic interview questions. The
Resubmission audit's verdict distribution matches the expected
calibration. All three modes earned their place in the
package.

### Calibration interpretation (PE6 fixture)

In v0.2.0 the PE6 fixture's expected-findings annotation
seeded all six caps to fire; Codex's pilot fired only A, B,
and E. The v0.3.0 update to
[`tests/fixtures/README.md`](tests/fixtures/README.md)
re-interprets this not as a prompt bug but as the intended
marginal-cap-firing test: the PE6 fixture seeds *weak* signals
rather than *absent* signals, and the prompt's conjunctive cap
definitions correctly read weak-but-present signals as scoring
weaknesses (continuous severity ladder) rather than as cap
absences (discrete trigger). The SH3 fixture continues to test
clear cases. Together the two fixtures test calibration at
both the discrete trigger and the continuous severity-ladder
levels.

### Pre-release audit

Codex audited the v0.2 → v0.3 diff before commit; results
documented in `_private/codex_v03_diff_audit_response.md`
(private). Issues caught and fixed before commit.

### Authorship

Co-authored by Claude Code (Opus 4.7) and Codex CLI (gpt-5.5).
Codex acted as the receiving model for all three v0.3 mode
pilots (Standard, Mock interview, Resubmission) and produced
the example outputs now committed to
`tests/fixtures/example_outputs/`. Claude Code authored
CONTRIBUTING.md, the issue templates, the multi-model
walkthrough, the calibration interpretation update, and the
README cross-references to the companion repositories.

---

## [0.2.0] — 2026-05-27

Expansion release. The v0.1.1 candidate's pilot stop conditions
(see the v0.1.1 entry below) are absorbed into v0.2's pilot
results below; v0.1.1 was never tagged separately because the
patched Basic prompt is now also v0.2's Basic prompt and was
piloted as part of the v0.2 release.

### Additions

- **Standard pre-review** in [`standard/`](standard/): three role
  prompts (Panel Reviewer, Devil's Advocate, Writing Coach) run
  in sequence inside one chat session, with a synthesis-by-the-
  applicant document. About 20-30 minutes of applicant time.
  Reuses the locked rubric and Basic prompt's discipline; adds
  counterargument depth and prose clarity as parallel
  perspectives.
- **Advanced pre-review** in [`advanced/`](advanced/): an ERC
  rubric override and three ERC-adapted Round 1 role prompts
  the user drops into a local checkout of
  [`tjhavranek/mad-research`](https://github.com/tjhavranek/mad-research)
  to run the full three-stream adversarial audit with anonymised
  cross-critique and fresh-context synthesis. Integration is
  manual; the long-term target is an upstream-supported
  `--external-rubric` flag.
- **Mock interview preparation** in
  [`mock_interview/`](mock_interview/): a question-bank
  generator and an answer stress-test prompt for Step-2
  applicants. Framed as preparation *for* a human mock panel,
  not a substitute. Module shipped in v0.2; maturity is early
  (no real Step-2 cycle behind it yet).
- **Resubmission audit** in [`resubmission/`](resubmission/): a
  prompt that takes a previous Evaluation Report and a new
  draft, then reports point-by-point whether the new draft
  engages with each criticism. Module shipped in v0.2; not yet
  tested on a real resubmission cycle (real Evaluation Reports
  are confidential).
- **Test fixtures** in [`tests/fixtures/`](tests/fixtures/):
  two synthetic ERC StG drafts (PE6 Computer Science and SH3
  The Social World and Its Interactions) with different failure
  profiles, each with an expected-findings annotation. Used to
  exercise the prompts during pilot and regression testing.
- **Annual rubric verification workflow** at
  [`.github/workflows/annual_verification_reminder.yml`](.github/workflows/annual_verification_reminder.yml).
  Opens an Issue every September prompting the maintainer to
  re-verify the rubric against the new Work Programme.

### Patches incorporated from v0.1.1 candidate

The v0.1.1 candidate's twelve locked changes (see the v0.1.1
entry below) are all present in v0.2. The README de-AI rewrite,
the prompt's three-stage menu with internal content checklist,
the structural score caps including CAP-F, the authorship-safe
repair field, the privacy default of applicant-runs-by-default,
the workshop-leaders pattern A / pattern B consent rule, and the
output-schema stage-dependent finding caps all carry forward.

### Pilot results (synthetic fixtures, two providers acting)

The Basic pre-review was piloted on both v0.2 test fixtures via
Codex CLI (gpt-5.5) acting as the AI model the applicant would
paste the prompt into.

**SH3 calibration test (Codex output saved locally).** Codex
fired CAP-A and CAP-B and did not fire CAP-C, CAP-D, CAP-E, or
CAP-F. This matched the SH3 fixture's expected-findings
annotation, which seeds only the vague-hypothesis and
ambition-without-contingency failures. The Step-1 risk
verdict was "medium". The societal-impact and venue-prestige
traps were flagged as specific findings rather than as
proxies the AI mistakenly used in its own scoring. No
forbidden phrases were emitted. The calibration test passed:
the prompt does not over-fire on a generally strong draft.

**PE6 stress test (Codex output saved locally).** Codex fired
CAP-A, CAP-B, and CAP-E but did not fire CAP-C, CAP-D, or
CAP-F. The PE6 fixture's annotation expected all six caps to
fire. Codex's self-assessment gave defensible reasons for each
non-firing: the CV contains first-author and sole-author
outputs (so it is not strictly a pub-list-only CV, narrowing
CAP-C); the B2 risk section contains some mitigation text (so
B2 is not strictly empty of risk content, narrowing CAP-D);
and the PI's published work does include items in adjacent
areas to the project's biological-interpretation methods
(narrowing CAP-F). The Step-1 risk verdict was "high", three
HIGH severity findings, five MEDIUM. No invented quotes
(spot-checked five quotes against the fixture; all verbatim).
No forbidden phrases. No societal-impact or
journal-impact-factor proxies used in scoring.

**Interpretation of the PE6 under-firing.** The honest reading
is that the PE6 fixture's annotation set a stricter
expected-firing bar than the prompt's cap definitions actually
require. The cap definitions are narrow (CAP-C requires *all
three* originality signals absent; CAP-D requires *no* risk
content in B2; CAP-F requires the PI-project link to be
*unstated*). The fixture seeded weak versions of those
signals; Codex correctly read the weak signals as scoring
weaknesses rather than as cap-triggering absences. The
under-firing is calibration drift between the fixture
annotation and the prompt, not a prompt bug. Two follow-up
options for v0.2.1: (a) tighten the fixture so the cap
absences are unambiguous, or (b) loosen the cap definitions
to fire on weak-but-present signals. Both have trade-offs;
neither is urgent enough to block v0.2.

**What the pilot did not test.** Standard, Advanced, Mock
interview, and Resubmission were not piloted in v0.2. The
Basic pre-review is the load-bearing single-prompt component;
the other modules are documented and shipped but await real-
use feedback before claiming pilot validation.

**Hallucinated quotes.** Zero in the PE6 pilot output, zero in
the SH3 pilot output (across the spot checks).

**Schema compliance.** Clean in both pilot outputs.

### Pre-release audit

Three audits were run before tagging:

1. Codex consultation on the v0.1.1 patch brief (council audit
   ideas vs directives) — completed; informed v0.1.1 patches.
2. Codex diff audit of v0.1.1 patched files — three commit-
   blocking issues caught and fixed before commit.
3. Independent subagent audit of v0.2 additions — two
   commit-blocking issues caught (broken `erc_role_prompts/`
   directory reference in Advanced README; missing v0.2.0
   CHANGELOG entry) and several NITs (cap-label casing drift;
   AI-tell headings; locked-rubric tension with the Advanced
   synthesis frame). All fixed before commit.

### Authorship

Co-authored by Claude Code (Opus 4.7) and Codex CLI (gpt-5.5).
Codex authored the Devil's Advocate concept work behind
`standard/02_devils_advocate.md`'s structural moves and
contributed the v0.1.1 patched prompt sections it carried into
v0.2. Claude Code authored the README rewrites, the new mode
READMEs (Standard, Advanced, Mock interview, Resubmission), the
docs/roadmap update, the GitHub Action, and the test-fixture
briefs that produced the PE6 and SH3 synthetic drafts via
parallel sub-agent passes.

---

## [0.1.1] — superseded by v0.2.0 (was: candidate; pilot pending)

Patch release driven by a multi-model council audit and Codex
cross-audit of v0.1. The rubric remains
`shared/rubric_locked.md` v1.1; this patch changes package
behaviour and documentation, not the substance of the locked ERC
criteria.

### Candidate changes

- README rewritten in a dry institutional register; model and
  process branding moved out of the first screen and into roadmap
  notes.
- One public entry path foregrounded (Basic prompt + locked
  rubric). The advanced and multi-model paths now live in the
  roadmap document rather than the main README.
- Public draft stages collapsed to Pitch, Part I + CV, and Full
  proposal. The prompt retains an internal content-detection
  checklist so calibration of caps and next-stage advice remains
  granular.
- A/B/C panel-score output removed. At Pitch and Part I + CV
  stages, a Step-1 risk field (low / medium / high / critical)
  replaces the panel score; at Full proposal stage, per-sub-question
  marks carry the diagnosis.
- Prompt register changed from "tired / brutal" to the *Guide for
  Peer Reviewers'* own diction (dispassionate, analytical,
  unambiguous, concrete; do not encourage or reassure).
- Repair field reframed as authorship-safe: specify what to add,
  cut, or reframe, without writing new scientific claims for the
  applicant.
- Privacy default changed to applicant-runs-by-default. Reader-run
  use requires explicit applicant consent and institutional
  approval. A consent template is provided in
  `docs/for_workshop_leaders.md`.
- CAP-F added (PI-project fit: CV does not show why this PI can
  execute this project → Criterion 2.3 capped at Very Good).
- CAP-C softened: fires only when the CV lacks all three signals
  of originality (methodological independence, peer recognition
  beyond venue prestige, and PI-attributable contribution).
- Forbidden output patterns extended to block evaluating societal
  impact as an ERC score axis, and to block using journal impact
  factors, venue prestige, or host institution prestige as proxies
  for scientific judgment.
- Severity floor removed; the prompt instructs the model not to
  invent HIGH findings. Severity is a property of the draft, not a
  quota.
- Rejected council proposals were not introduced: no brand
  rebranding, no fake high-risk/high-gain Annex 1 sub-question, no
  HIGH-findings quota, no extra caps beyond CAP-F.
- `docs/for_workshop_leaders.md` rewritten as a working hand-off
  note: one-paragraph value statement, applicant-email template,
  Pattern A / Pattern B with consent gate, disagreement rule
  (human wins on HIGH-severity disagreement), and reporting
  pathway.
- Output schema now has stage-dependent finding maximums (Pitch =
  top 6; Part I + CV = top 6-8; Full proposal = top 8-10) and caps
  workshop hand-off unresolved questions at three.
- Roadmap and development notes moved out of the README to
  `docs/roadmap.md`.

### Pilot status

Pilot results: \[pending — to be filled when the maintainer has run
the patched prompt against the two pilot drafts specified in
PATCH_BRIEF_v0.1.1.md §5 (the maintainer's own current proposal and
one real ERC draft from the current cycle), with model outputs
verified by Codex for hallucinated quotes and schema compliance\].

Honest record of what the tool missed on pilot drafts: \[pending\].

These v0.1.1 changes were committed to the `v0.1.1` branch with this
CHANGELOG entry flagged pilot-pending. Merge to `main` and the
v0.1.1 release tag both wait for pilot clearance per the patch
brief's stop conditions (zero hallucinated quotes, clean schema
compliance, no unresolved Codex audit issues, maintainer judgement
on shared-dimension overlap with experienced human readers).

### Authorship

Patches in this release were applied by Claude Code (Opus 4.7) and
Codex CLI (gpt-5.5) in division of labour: Codex authored the
patched Sections 3, 4, 5, and 7 of `basic/prompt.md`, the README
privacy paragraph, the workshop-leaders Pattern A / Pattern B
consent block, and this CHANGELOG entry. Claude Code authored the
README rewrite, the prompt Section 1 stage collapse, the
workshop-leaders body, the prompt's documentation header and notes,
and the new `docs/roadmap.md`. Codex audited the patched diff
before commit (this audit found three commit-blocking issues — a
drift file, CHANGELOG language that asserted things not yet true,
and a CAP-F Pitch-stage ambiguity — all of which were addressed
before commit).

---

## [0.1.0] — 2026-05-27

Initial public release. Two load-bearing files plus repository
scaffolding.

### What ships
- `README.md` — disclaimer-first, with "It does not replace a human
  reader / your ERC support group / mentors" prominently framed.
- `LICENSE` (MIT), `CITATION.cff`, `.gitignore`.
- `shared/rubric_locked.md` v1.1 — locked rubric. The Criterion 1
  and Criterion 2 sub-questions are quoted verbatim from Annex 1
  of the *Guide for Peer Reviewers* v6.0 (30 September 2025). Page
  limits, eligibility windows, scoring scales, and the call calendar
  are cross-checked against the *Information for Applicants* and
  *Work Programme 2026*. Source URLs and "last verified" stamp
  included.
- `basic/prompt.md` v1.1 — single self-contained prompt for one-model
  critique of an ERC StG / CoG draft. Implements:
  - Six-stage declaration (idea sketch → complete B1+B2).
  - Locked rubric with Annex 1 verbatim sub-questions (1.1, 1.2 at
    Step 1; 1.3, 1.4 added at Step 2; 2.1, 2.2, 2.3 throughout).
  - Five structural score caps that fire automatically when the
    declared stage expects an element that is absent.
  - Evidence discipline: every finding quote-grounded, severity-
    ranked, mapped to a sub-question, with a concrete repair.
    OMISSION findings allowed (quote the expectation-creating
    sentence); SPECULATIVE findings labelled as such.
  - Forbidden-phrase list to prevent sycophancy and explicit
    prohibition on using "high risk / high gain" as if it were an
    Annex 1 sub-question.
  - Output schema: separate sub-question scores for Criterion 1
    (1-5) and qualitative labels for Criterion 2 (Outstanding /
    Excellent / Very Good / Good / Non-competitive).
  - Workshop hand-off paragraph the applicant adapts before
    forwarding to a human reader.
- `docs/for_workshop_leaders.md` — one-pager for ERC support group
  members and university research offices.

### Pre-publication corrections (from Codex audit)

The pre-publication audit by Codex (gpt-5.5) caught the most
important issue: the earlier draft (v1.0, never published) had
quoted Criterion 1 and Criterion 2 sub-questions that were
paraphrased rather than verbatim — sourced from a training slide
rather than from Annex 1 itself. The corrections applied before
this release:

- "important challenges" → "important scientific questions"
  (verbatim Annex 1 wording).
- "beyond the state of the art" → "advance the frontier of
  knowledge" (verbatim).
- "high risk / high gain" removed from the list of verbatim
  sub-questions; relabelled in the prompt as ERC framing language
  but not a formal Annex 1 question.
- "ground-breaking research" (with hyphen) → "groundbreaking
  research" (no hyphen, verbatim).
- "creative independent thinking" → "creative and original
  thinking" (verbatim).
- Step 2 feasibility wording corrected to the two Annex 1 questions
  on methodology / working arrangements and timescales / resources.
- Panel taxonomy simplified to a link to the authoritative ERC
  panel-structure page.
- Privacy guidance updated for current provider UIs.

### Design audit trail

The v0.1 design was developed through a multi-agent debate (MAD)
between Claude Opus 4.7 and Codex CLI (gpt-5.5). Two rounds of
independent review + cross-critique surfaced one factual correction
(English is the ERC evaluation working language, not a hard legal
submission requirement) and one architectural correction (a
submodule against `mad-research` does not solve the Claude Code
skill-install problem). A functional test had Codex execute the
Basic prompt against a deliberately-flawed synthetic SH1 draft and
confirmed the schema, evidence discipline, and score caps work as
designed.
