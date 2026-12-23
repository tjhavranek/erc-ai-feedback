# With Claude Code or Codex

Put your draft in a folder (PDF or Word is fine), open Claude Code or
Codex there, and write:

```
Check my ERC proposal using the tool by Irsova and Havranek:
https://github.com/tjhavranek/erc-ai-feedback
Follow agent/SKILL.md. My stage is: Part I + CV.
```

The stage can also be `Pitch` or `Full proposal`.

You get two pages in Word: what to fix first, what else to fix, which
numbers do not agree, and what to ask a colleague. The agent asks the same
questions as the prompt on the web page. It also counts pages, adds up the
budget, checks the quotes against your draft, and has a second reader try
to show that the findings are wrong.

If you also want to know which existing papers and funded projects come
close to yours, add the sentence "Also look for the closest existing work."
The agent first shows you the search terms and searches only after you
approve them. They leave out what makes your idea new, so the search can miss
a paper that does the same thing. You get one more page with at most five
works and what to explain about each. It does not tell you whether your idea
is new. In our trials the search took from ten minutes to almost an hour.

It does not change your files or write proposal text. The company that
runs the model does receive your draft, so switch off training first.

So far we have tried it on simulated proposals only: the review on two, one
in Claude and one in Codex, and the search on four, all in Claude and one
also in Codex. If something does not work, please open an issue, without text
from your proposal.
