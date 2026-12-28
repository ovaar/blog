+++
date = "2027-01-02T07:00:00+01:00"
title = "Prediction for 2027: nobody stays on one model"
description = "Prices for a fixed level of performance keep falling, and cheap models keep arriving. Routing becomes normal."
type = "post"
categories = ["AI"]
tags = ["ai", "forecast", "agents"]
+++

In 2027, building on a single model from a single vendor will look like a risk you chose to take.

```text
                                                        +----------------+
                                                        | frontier       |
                                                     //>|                |
                                                    /   | $$$$           |
                                                   /    +----------------+
                                                  /
                                                 /

                                                /       +----------------+
                                               /        | flash          |
                             +------------+   /     --->|                |
  +--------------+           |::::::::::::|  /   ---    | $              |
  |              |           |::::::::::::| /----       +----------------+
  |   your task  |---------->|::ROUTER::::|\-
  |              |           |::::::::::::| \\\
  +--------------+           |::::::::::::|    \
                             +------------+  \  \\\     +----------------+
                                              \    \    | open wt.       |
                                               \    \\\>|                |
                                                        | $$             |
                                                \       +----------------+
    $0.30 in / $1.20 out                         \
    per million tokens                            \
                                                   \
                                                        +----------------+
                                                    \   | local          |
                                                     \\>|                |
                                                        | 0              |
                                                        +----------------+
```

## The evidence

[Epoch AI estimates](https://epochai.substack.com/p/how-fast-is-ai-getting-cheaper) that the price of reaching a given benchmark score has fallen about 13 times per year over the past five years. Cheap models keep arriving. Moonshot [lists Kimi K3.2 Flash](https://kimi.ai/blog/kimi-k3-2-flash) at $0.30 per million input tokens and $1.20 per million output tokens, while saying its larger K3.1 Pro remains stronger on demanding tasks.

## What I expect

Teams will route. Extraction, classification and codebase exploration go to a cheap model. Hard changes go to the best one. A second provider stays ready for when a price, a policy or an outage changes things.

The price per token is not the whole bill. A cheap model that uses many more tokens can cost more than it looks, so measure the cost per finished task.

I am wrong if most teams using agents still send everything to one model at the end of 2027.
