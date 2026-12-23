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
budget, checks each quote against your draft, and has a second reader try
to show that the findings are wrong.

It does not change your files or write proposal text. The company that
runs the model does receive your draft, so switch off training first.

So far it has been tried on one synthetic proposal, in Claude only, not yet
in Codex. If something does not work, please open an issue, without text
from your proposal.
