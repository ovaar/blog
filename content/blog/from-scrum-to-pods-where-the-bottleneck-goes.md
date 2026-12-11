+++
date = "2027-02-09T07:00:00+01:00"
title = "From Scrum to pods: where the bottleneck goes next"
description = "We stopped running Scrum and moved to pods with value pipelines. Each fix moved the bottleneck: bugs, review, preparation, attention, then validation."
type = "post"
categories = ["Development"]
tags = ["ai", "agents", "workflow"]
visual = "sprint"
+++

At Elfsquad we stopped running Scrum. Small teams, which we call pods, now own a value pipeline from idea to customer, and coding agents do most of the building. This post is about what happened next: every time we fixed the slowest step, the bottleneck moved to another one.

In short:

* Scrum batches work into sprints. With agents, work is finished in hours and then waits for the sprint to end.
* A pod owns an outcome end to end and ships each change on its own.
* The bottleneck moves in a fixed order: fixing bugs, then review, then preparing new work, then the attention of the people in the pod, then validating that what shipped was worth it.
* More output without checks and balances is more risk, not more value. Every stage needs a gate that does not depend on the author's opinion of their own work.

## Why Scrum stopped fitting

Scrum was built around a constraint: writing code is slow and expensive, so plan it carefully, timebox it and inspect it every two weeks. Estimation, sprint planning, the review and the retrospective all exist to protect that slow, expensive step.

With coding agents that step is no longer slow. A change that took three days takes an afternoon. In a sprint it is then done on Tuesday and waits for the release on the second Friday.

{{< ascii kind="sprint" caption="Above: a sprint finishes items one by one, but they all wait for the release. Below: a pod's pipeline ships each item when it is ready. The counter shows work that is done but not with a customer." >}}

We were not the only ones to see this. A team in the London insurance market replaced estimation and sprint planning with "continuous, pull-based flow and outcome tracking." Their report has a sentence that stayed with me: "much Agile ceremony is a proxy for low-bandwidth human communication" ([arXiv 2612.15607](https://arxiv.org/abs/2612.15607)). When an agent can read the whole backlog, the codebase and the incident log in a minute, a lot of that ceremony has nothing left to protect.

## What a pod is

A pod is a small team that owns one outcome, not one component. It has the people to take an idea all the way to a customer, and it uses agents for most of the typing.

| | Scrum team | Pod |
| --- | --- | --- |
| Owns | A backlog and a sprint goal | An outcome, for example "configurations load in under a second" |
| Rhythm | Two-week sprints | Continuous flow, one change at a time |
| Planning | Estimates in story points | Small, written specs that an agent can build from |
| Done means | Merged and demoed | Shipped, and the outcome checked with data or a customer |
| Builders | Developers | Developers who direct agents |
| Ceremonies | Planning, daily, review, retrospective | A short daily sync and a weekly look at the outcome |

The pipeline inside a pod has the same stages for every change:

```text
idea ──▶ spec ──▶ build ──▶ review ──▶ ship ──▶ validate
 ▲                                                  │
 └───────────────── what we learned ◀───────────────┘
```

Agents can do the build step and parts of every other step. People decide what goes in, what is good enough and whether it worked.

## The bottleneck moves

A pipeline is as fast as its slowest stage. Make that stage faster and the next slowest one becomes the limit. With agents this happens quickly, so a pod spends a lot of time finding out where the limit is now.

{{< ascii kind="bottleneck" caption="The slow stage lights up and work piles up below it while the stages after it wait. Each phase is the next constraint we hit." >}}

This is the order in which we met them.

### 1. Fixing bugs

At first the slow step was the same as before agents: building the change and fixing what broke. Agents produced code quickly, but the code failed in ways a person on the team would have seen coming.

What helped:

* Rules the agent reads at the start of every session, and later checks that fail the build. I wrote about that in [Write laws, not another line in AGENTS.md](/blog/write-laws-not-agents-md-lines/).
* Proof from the running application instead of "tests pass": a screenshot, a recorded flow, a measured number.
* Agents that test like a user. Ramp's browser QA agent caught 425 bugs in 30 days, "bugs better caught by us than our customers" ([Geoff Charles, Ramp](https://youtube.com/watch?v=ZG8Mf3P9xzI)).

### 2. Review

Once the bugs were under control, pull requests started to wait for a reviewer. Agents write faster than people read.

A Harvard working paper on 725,938 engineers at 718 firms found the same thing at scale. With AI coding tools, the amount of code went up by about 30%, but finished work did not change in a measurable way. The time from pull request to merge went up by 49% ([Chen and Stratton, via ComplexDiscovery](https://complexdiscovery.com/harvard-researchers-find-ai-coding-agents-shifted-the-bottleneck-to-code-review)).

What helped:

* Small pull requests, one concern each.
* An automated reviewer on every pull request, with written lenses for what we care about.
* Review effort by risk, not by author. The Claude Code team puts it as "the change sets the tier, not the author": a change gets zero, one or two human approvals depending on what it touches ([Claude blog](https://claude.dev/blog/solving-code-review-at-anthropic)).
* A limit on rework rounds. The same team caps automated re-review at three rounds after one pull request went through more than 50.

### 3. Preparing new work

With review flowing, agents started to wait for work. They wait for work that is clear and small enough to build without a person checking in every ten minutes.

This surprised me most. The team writing about their own software factory on the Stack Overflow blog said the same: "I keep automating mine, and the bottleneck stubbornly stays at planning" ([Stack Overflow blog](https://stackoverflow.blog/2026/11/20/dispatches-from-o-reilly-inside-a-software-factory)). At AWS, a senior engineer spent three weeks writing "very detailed, small, well-scoped tasks" before the team built a service in a fraction of the planned time ([Clare Liguori, AWS](https://youtube.com/watch?v=pqlWNihgdjI)).

What helped:

* A written spec for every change: the outcome, the constraints, what is out of scope and how we will know it worked.
* Letting the agent draft the spec and the product owner review it. One playbook chains files: `intent.md`, then `spec.md`, then `plan.md`, then the pull request ([AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)).
* Throwaway prototypes as the input for a spec. Showing what you mean is faster than describing it.

### 4. Your attention

Then the limit was us. A pod with five people and a few agents each can produce more decisions per day than five people can make well. Every agent asks a question, every pull request wants a look, every spec needs a yes or a no.

{{< ascii kind="attention" caption="One person and one, two, four, then eight agents. Each agent works and then waits for a decision. Past a few agents the person is always busy and the waiting grows, not the output." >}}

This is not only my experience. In a survey of more than 4,000 developers, 71% felt they must produce more because AI makes it possible, and 52% kept prompting past the time they meant to stop. One answer: "I feel like I'm more productive, but I've never felt so tired" ([Scott Tolinski, Syntax](https://youtube.com/watch?v=6zJIyE-Wy_8)). Liguori names burnout as a risk of running many agents in parallel.

What helped:

* A limit on work in progress per person, not per agent. More agents than you can answer only adds waiting.
* Batching decisions. Two fixed moments a day to answer agent questions instead of a constant stream.
* Agents that ask fewer, better questions: a spec answers most of them before the work starts.
* Treating tiredness as a signal about the system, not about the person.

### 5. Validating the value

The last limit is the one I find hardest. We now ship more changes than we can confirm were worth shipping. Merged is not done. Done is when a customer has the outcome and we can see it.

Rustam Lalkaka of Cursor said it well: "The cost of creating changes has dropped to near zero. The cost and risk of deploying them has stayed largely the same" ([The New Stack](https://thenewstack.io/cursor-rollouts-firetiger-production)).

What helped:

* Write down how you will measure a change before you build it. It goes in the spec.
* Release behind a flag to a few customers first, and watch the numbers you wrote down.
* Let an agent watch the rollout. OpenAI gives each approved change an agent with one task: "Handhold this change until it is safely and fully rolled out into production" ([The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/openai-software-factory)).
* Remove what did not work. A feature that moved nothing still costs support, documentation and attention.

### And after that: adoption

There is one more limit after validation: how much change customers and colleagues can absorb. Release notes, training, support questions and documentation all grow with every shipped change. A pod that ships twice as much needs to explain twice as much, or ship less and pick better.

## Why checks and balances matter

Each stage above got faster by giving agents more of the work. That only works when the result is checked by something other than the one who made it. An agent that builds a feature and then reviews it will tell you it looks good. The model that wrote the code is "way too nice grading its own homework," as Addy Osmani is quoted in the Stack Overflow piece.

There is also a cost you do not see in the numbers. In the METR study, developers expected AI to save about 24% of their time, took 19% longer, and afterwards still felt about 20% faster ([James O'Sullivan, Noema](https://noemamag.com/intellectual-debt-after-generative-ai)). How fast it feels is not evidence.

So we put gates in series. Each gate is cheap compared with the one after it, and each one catches a different kind of mistake.

{{< ascii kind="gates" caption="Changes pass seven gates in a row. A caught change goes back to rework. Most are caught by the cheap gates on the left; the last two check the change in production." >}}

| Gate | Catches | Who or what checks |
| --- | --- | --- |
| Spec | Building the wrong thing | Product owner reviews the agent's draft |
| Types and lint | Known mistakes, house rules | The build, without exceptions |
| Tests | Broken behaviour | CI, and proof from the running application |
| Critic | Blind spots of the builder | A separate agent that has not seen the builder's reasoning |
| Human review | Risk, design, things no rule covers | A person, with effort set by the risk tier |
| Canary | Problems that only show in production | A small rollout with a rehearsed rollback |
| Metric | Changes that worked but did not matter | The number written in the spec |

The rules we keep around the gates:

* **The builder is never the only grader.** Separate the roles, and separate their context.
* **An agent's approval never counts as a person's.** This is a rule from the Claude Code team, and we follow it.
* **Someone is on the hook.** The person who asked for the change owns it in production. Work that nobody owns builds up as debt nobody can pay off.
* **Rollback is the most rehearsed path.** If undoing a change is slow, every gate before it has to be perfect.
* **Gates are code.** A check that lives in someone's head is skipped on a busy day. A check in CI is not.

## How to start

If your team runs Scrum and uses agents, this is the order I would try:

1. Pick one outcome and give it to a small group of three to five people. Let them ship without waiting for a sprint boundary.
2. Draw their pipeline from idea to customer and write down where work waits longest. That is your bottleneck today.
3. Add the cheap gates first: types, lint, tests and a separate reviewer on every pull request.
4. Make a written spec the entry ticket for any agent work, with the measure of success in it.
5. Set a limit on work in progress per person.
6. Release behind flags and check the measure after every release.
7. Every two weeks, look at where work waits now. It will have moved.

## Conclusion

Leaving Scrum was not the hard part. The hard part is that a faster pipeline keeps showing you the next slow stage, and most of those stages are human: deciding what to build, reviewing it, paying attention to it and checking it was worth it.

Agents make the building cheap. Checks and balances make sure the cheap building turns into value, and that the people in the pod are still able to think when it does.

## Sources

* [Rebuilding an enterprise software lifecycle around coding agents](https://arxiv.org/abs/2612.15607), arXiv, December 2026
* [Harvard researchers find AI coding agents shifted the bottleneck to code review](https://complexdiscovery.com/harvard-researchers-find-ai-coding-agents-shifted-the-bottleneck-to-code-review), November 2026
* [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic), October 2026
* [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook), August 2026
* [Inside a software factory](https://stackoverflow.blog/2026/11/20/dispatches-from-o-reilly-inside-a-software-factory), Stack Overflow blog, November 2026
* [Inside OpenAI's agentic software factory](https://newsletter.pragmaticengineer.com/p/openai-software-factory), The Pragmatic Engineer, September 2026
* [From AI-assisted to AI-native](https://youtube.com/watch?v=pqlWNihgdjI), Clare Liguori, AI Engineer, August 2026
* [The true cost of AI coding](https://youtube.com/watch?v=6zJIyE-Wy_8), Scott Tolinski, AI Engineer, November 2026
* [What product looks like when coding is solved](https://youtube.com/watch?v=ZG8Mf3P9xzI), Geoff Charles, September 2026
* [Cursor Rollouts](https://thenewstack.io/cursor-rollouts-firetiger-production), The New Stack, September 2026
* [Intellectual debt after generative AI](https://noemamag.com/intellectual-debt-after-generative-ai), Noema, December 2026
