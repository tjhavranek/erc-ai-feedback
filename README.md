# erc-ai-feedback

*Independent and unofficial. Not produced, endorsed, or approved by
the European Research Council or ERCEA.*

This is for people who are writing a proposal for an ERC Starting or
Consolidator Grant. You give your draft to a chatbot together with our
prompt, and it reads the draft against the questions the panel will be
asked. It points out the routine problems we keep repeating at workshops:
a vague hypothesis, no plan for when something fails, weak panel fit, a CV
that does not connect to the project. Every finding quotes your text and
says what to change. It does not write the proposal for you, and it does
not replace a colleague who knows your field.

**Web page: <https://tjhavranek.github.io/erc-ai-feedback/>.** Its Copy
buttons load each prompt directly from this repository, so the copied
text cannot drift from the files.

**If you use Claude Code or Codex**, put the draft in a folder, open the
agent there, and write: *"Check my ERC proposal using the tool by Irsova
and Havranek, https://github.com/tjhavranek/erc-ai-feedback. Follow
agent/SKILL.md."* The agent also counts pages, adds up the budget, and
checks that the quotes really are in your draft. If you want, it also looks
for the closest existing work, with search terms you approve first. So far
we have tried this on simulated proposals only. More in [`agent/`](agent/).

**If you are an AI assistant** and somebody asked you to check their ERC
proposal with this tool, follow [`agent/SKILL.md`](agent/SKILL.md). If you
cannot open files or run code, use the prompt in
[`basic/prompt.md`](basic/prompt.md).

**It is only for applicants, and for workshops that an applicant has agreed
to.** If you are evaluating a proposal for the ERC, do not use this or any
AI tool on it. The ERC's
[guidelines for panel members and remote
reviewers](https://erc.europa.eu/system/files/2026-03/Use-AI-grant-proposal-evaluation.pdf)
rest on two principles, confidentiality and non-delegation, and keeping
the data safe satisfies only the first. The guidelines answer "no" to a
model run locally (Q2), to a tool that discloses nothing to a third party
(Q3), and to asking an AI whether your review is missing points (Q8).

Applicants are in a different position. The [ERC Scientific
Council](https://erc.europa.eu/news-events/news/current-position-erc-scientific-council-ai)
"recognises that researchers regularly seek input from AI technologies
or human third parties, for example to brainstorm or generate ideas, to
search the literature, and to revise, translate or summarise text", and
requires only that this "does not relieve the author from taking full
and sole authorship responsibilities with regard to acknowledgements,
plagiarism and the practice of good scientific and professional
conduct". The ERC sets no disclosure wording of its own; your host
institution may.

The rules are in [`shared/rubric_locked.md`](shared/rubric_locked.md): the
evaluation questions word for word, scoring scales, proposal structure,
eligibility, resubmission restrictions, and the ERC's rules on AI, all with
sources. The prompt in [`basic/prompt.md`](basic/prompt.md) uses a shorter
version. It also limits the marks when something expected is missing. Those
limits are our own rule of thumb, not an ERC rule.

[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![DOI](https://zenodo.org/badge/1251103176.svg)](https://doi.org/10.5281/zenodo.20829165)

## Use

1. Open a paid chat session with a current frontier model, and
   select the provider's strongest reasoning setting rather than
   the fast default. The prompt asks the model to check several
   conditions at once and to tie every finding to a quote from a long
   document; a fast model does that noticeably less reliably. Confirm
   training opt-out is on.
   (Provider settings change; see Privacy below.)
2. Copy the text between the `=== PROMPT BEGIN ===` and `=== PROMPT
   END ===` markers in [`basic/prompt.md`](basic/prompt.md), or use
   the Copy button on the web page, which copies the same text. Paste
   it into the chat.
3. Paste your current draft after the prompt. State which stage you
   are at:
   - **Pitch**: idea sketch, or abstract plus draft CV.
   - **Part I + CV**: Extended Synopsis (Part I of the Scientific
     Proposal) in progress, with a draft CV.
   - **Full proposal**: complete B1 (cover-page abstract, Part I,
     CV and track record), plus any available B2 draft (Part II;
     required for final ERC submission).
4. Read the output. It opens with a plain-language summary meant to
   stand on its own. Below that: the top findings ranked by severity,
   each grounded in a verbatim quote from your draft; which structural
   score caps fired; what the next draft stage needs to add; and a
   paragraph you can attach when sending the draft to a workshop
   reader. The risk level and the provisional marks are the model's
   reading of structural completeness, not a prediction of how the
   ERC will score you.

## Privacy

Use a paid tier with training opt-out enabled. That is a floor rather
than a substitute for judgement about what you paste. Payment is not a
confidentiality control: the provider still receives the text, and
opt-out is not the same as zero retention or deletion. Remove names
and institutions you do not need, including other people's.
Provider UI labels change every few months, so check the provider's
current data-controls page rather than relying on setting names
copied here:
[ChatGPT data controls](https://help.openai.com/en/articles/7730893-chatgpt-privacy-practices),
[Anthropic Claude privacy](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training),
and [Gemini activity and privacy](https://support.google.com/gemini/answer/13594961).
Pasting an unpublished draft into any chat product carries residual
risk even when training is off. If the proposal contains embargoed,
patent-sensitive, or otherwise non-public material, sanitise it or
do not use the tool. If someone other than the applicant runs the
pre-review, follow the consent rule in
[`docs/for_workshop_leaders.md`](docs/for_workshop_leaders.md).

## Limitations

The tool is calibrated for ERC Starting and Consolidator Grants
only, not Advanced, Synergy, Proof of Concept, or ERC Plus. It is in
English. That is a limit of this tool rather than an ERC rule: an
application may formally be submitted in any official EU language, but
English is the working language of the evaluation panels.
It is designed to flag routine structural problems and does not judge novelty
in a specific field, panel strategy, or interview credibility. Those
remain workshop, mentor, and research-office work. Frontier
models confidently miss field-specific failure modes; the
applicant should push back on findings they disagree with on
merit. With proposals in biology and medicine, an automatic safety filter
of the provider sometimes refuses the review; that says nothing about the
proposal.

The ERC rubric changes annually, and the 2027 changes are already
in force. The version in
[`shared/rubric_locked.md`](shared/rubric_locked.md) was last
verified on 2026-12-23 against ERC Work Programme 2027 (adopted
20 July 2026), *Information for Applicants* v11.0 (22 July 2026)
and the *Guide for Peer Reviewers* v7.0 (21 September 2026). Note
that sub-question 1.2 gained a third clause for the 2027 calls and
the eligibility windows widened. Re-verify before
use if you are reading this after the current call cycle.

## For workshop leaders

If you are running an ERC workshop and want to recommend the tool
to applicants, the operational note at
[`docs/for_workshop_leaders.md`](docs/for_workshop_leaders.md)
covers the hand-off template and the consent rule that applies
when a reader runs the tool on someone else's draft.

## Other ways to use the package

For most applicants the pre-review above is enough. The following are
extra checks for a draft that has already been through it.

- A three-prompt sequence in [`standard/`](standard/) for
  applicants who want a more thorough single-model pass
  (Panel Reviewer, then Devil's Advocate, then Writing Coach).
- A question-bank and answer stress-test prompt pair in
  [`mock_interview/`](mock_interview/) for Step-2 applicants
  preparing for the panel interview.
- A resubmission audit prompt in [`resubmission/`](resubmission/)
  that checks whether a new draft engages with a previous
  Evaluation Report.
- An older route for Claude Code and Codex together in
  [`advanced/`](advanced/), which runs the
  [`mad-research`](https://github.com/tjhavranek/mad-research)
  protocol against the same ERC rubric. Experimental, not yet
  end-to-end pilot-verified, and the only mode that sends the draft
  to two providers. A pre-registered study by this package's authors
  found a single pass preferred over that protocol on a different
  kind of document. See [`advanced/README.md`](advanced/README.md).

Synthetic test fixtures used to exercise the prompts are in
[`tests/fixtures/`](tests/fixtures/). Roadmap and development
notes are in [`docs/roadmap.md`](docs/roadmap.md).

## Citation, licence, maintainer

Developed by Tomáš Havránek and Zuzana Iršová, Charles University,
Prague. Further tools and materials from the same research group are
collected at [meta-analysis.cz](https://meta-analysis.cz).
MIT licence; see
[`LICENSE`](LICENSE). The ERC materials cited in the rubric remain
the property of the European Research Council Executive Agency
and are referenced under fair use with source URLs in
[`shared/rubric_locked.md`](shared/rubric_locked.md). Archived on
Zenodo with a DOI that resolves to the latest release:
[`https://doi.org/10.5281/zenodo.20829165`](https://doi.org/10.5281/zenodo.20829165).
For citation metadata see [`CITATION.cff`](CITATION.cff).

Bug reports and factual corrections to the rubric: GitHub Issues.
Please do not paste real proposal content in public issues.
ERC-panel-veteran feedback on the prompt is particularly welcome.

Roadmap and development notes are in
[`docs/roadmap.md`](docs/roadmap.md). The audit history of each
version is in [`CHANGELOG.md`](CHANGELOG.md).
