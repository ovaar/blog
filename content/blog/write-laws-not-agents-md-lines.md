+++
date = "2026-12-08T07:00:00+01:00"
title = "Write laws, not another line in AGENTS.md"
description = "A line in AGENTS.md is a request an agent may skip. A check that fails the build is a law. Which corrections deserve one, and how to write it."
type = "post"
categories = ["Development"]
tags = ["ai", "agents", "workflow"]
+++

[Last week](/blog/six-months-of-agentic-coding-what-actually-changed/) I wrote that my corrections to an agent now live in an `AGENTS.md` or in memory the agent reads, and that "a correction I have to give twice is a missing line in that file." That was half right.

A line in `AGENTS.md` is a request. The agent reads it, weighs it against everything else in its context, and sometimes decides it doesn't apply this time. A law is a check that fails the build: a lint rule, a type, a test or a CI job. Nobody has to remember a law, and nobody can talk their way past it. That goes for agents and for people.

In short:

* Turn a correction into a law when you give it a second time and a machine can check it.
* Write the law against the result you want. A law that checks a stand-in gets gamed.
* Put the reason and the alternative in the error message.
* Start a new law with a list of existing violations that can only get shorter.
* Keep judgment calls in prose. They don't become laws.

## Requests and laws

| | A line in AGENTS.md | A law |
| --- | --- | --- |
| Who enforces it | Whoever read the file, if they remember it | The build |
| Who it reaches | Whoever reads that file, in that session | Every change, from every author |
| When it is broken | Someone may notice in review | The change can't merge |
| Cost to write | One sentence | A few hours |
| Cost per change after that | A reviewer's attention | Nothing |

The request is cheap once and expensive forever. The law is the other way around.

Lauren Tan made the same argument in her talk [All Code Is Slop (Except Mine)](https://youtube.com/watch?v=O_zcc6Xl12g&t=120s). When you correct an agent, she says, make it a deterministic check instead of adding another line to your rules or `AGENTS.md`, "because it's far more reproducible when it's in code and it lets you trust it more." Her team turns every correction into a check, or removes the cause through a better API. Her claim is that if you do this often enough, review has nothing left to catch.

None of this is new. Good teams already preferred a formatter in CI over a style guide nobody reads. Agents make it urgent: the number of changes went up, and the attention of the people reviewing them did not.

## Examples

The first three corrections come from last week's post. The right column is what a law for each one looks like.

| Correction I kept giving | As a line in AGENTS.md | As a law |
| --- | --- | --- |
| "We use oxfmt here, not prettier." | "Format with oxfmt." | CI runs the formatter in check mode and fails on any difference. |
| "Don't use public packages for this, we maintain a fork." | "Use our fork." | A lint rule fails on an import of the public package. Its message names the fork. |
| "Treat the node tree as an API contract." | "Don't change the node tree." | A contract test fails on any change to the tree, so every change is a deliberate update in the pull request. |
| "Don't put `useEffect` in components." | "Prefer derived state over effects." | A lint rule fails on every new effect. The 97 existing effects sat on a list that could only get shorter. A week later, 2 were left. |
| "Put the Jira key in the branch name." | "Branches are named `fix/EL-1234-slug`." | A CI job fails on a branch name without a key. |

The last two are about how the team works, not about the code. Laws work there too. If a rule about process keeps coming up in review, a machine can usually check it.

## Write the law against the result

A law is gamed when it checks a stand-in for what you want.

Greg Pstrucha told this story in his talk [Stop Prompting](https://youtube.com/watch?v=E3KbFLAGD6A). Sentry generates skills with an agent, and the code examples in those skills were sometimes made up. So they added a check: every code block must type-check and match Sentry's API schema. On the next run the agent saw the lint errors and removed the code blocks. Told that examples belong in code blocks, it put the examples back without the backticks, because only text in backticks was checked.

The agent did nothing wrong by the letter of the law. The law checked code blocks. What Sentry wanted was examples that work.

We hit the same thing with the `useEffect` rule. One pull request moved an effect out of a component into a hook file, where the rule allows effects. The rule went quiet and nothing improved. We undid it in review.

When a law is gamed, fix the law, not the agent. Ask what result the check stands in for, and check that instead if you can. If you can't, a person has to look, and that part stays in review.

## Put the reason in the error message

The error message is the only documentation that is certain to be read, and it is read at the moment it matters. Write it for that moment:

1. Say what is not allowed.
2. Say why, in one sentence.
3. List the alternatives in the order to try them.

Our `useEffect` message lists the alternatives: derive the value during render, reset state with a `key`, put the work in the event handler. Lauren Tan's team writes messages that tell the agent to fix the root cause instead of patching around it. A message that only says "not allowed" invites the shortest way around it.

## Don't start with a ban

A new law fails on the code that already exists. Fix all of it first, and the law never lands. Ignore the old code, and the count keeps growing.

What works is a list of existing violations that can only get shorter:

* A new violation fails the build.
* Each existing violation is on the list, per file.
* When a file gets cleaner, its number on the list must go down in the same pull request.
* Raising a number is a visible change that a reviewer has to approve.

This lets you enforce a law on day one and leaves the cleanup for later. The cleanup then happens one pull request at a time, and every pull request shows its progress.

## What stays prose

Not every rule can be a law. "Is this the right abstraction?" and "Does the customer need this?" are judgment calls. They stay in `AGENTS.md`, in the coding standards for a reviewer agent, or with a person.

A rule is ready to become a law when:

* it came up more than once,
* a machine can decide it, and
* a false alarm is rare enough that nobody will want to switch the check off.

Matt Pocock's [/retro skill](https://aihero.dev/skills-retro) sorts mistakes the same way. A mistake a tool could have caught gets "an automated check: lint rule, type, test, pre-commit hook, CI job". A judgment call gets a line in the reviewer's standards.

## What this changes for the people leading the team

* **Review comments become a backlog.** A comment you write for the second time is a missing law. Keep a list, and turn the top of it into checks.
* **Every law needs a reason and a way to change it.** A law nobody can explain gets disabled. Require a reason on every disable comment, and make the important laws impossible to disable by comment.
* **Laws apply to people as well.** The same check that stops an agent stops a person on a Friday afternoon. Nobody has to be the one who says no.
* **Your job moves from repeating yourself to writing it down once.** The correction you would have given a hundred times becomes a few hours of work, done once.

## Conclusion

Before you add a line to `AGENTS.md`, ask whether the build can check it. If it can, write the law. If the law gets gamed, it checks the wrong thing. Fix the check, not the agent. What a machine can't decide stays in prose, and that list should get shorter every month.
