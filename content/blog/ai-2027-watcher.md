+++
date = "2027-01-01T07:00:00+01:00"
title = "Prediction for 2027: every agent gets a watcher"
description = "Running an agent without a second system checking its actions will look careless."
type = "post"
categories = ["AI"]
tags = ["ai", "forecast", "agents"]
+++

My forecast: by the end of 2027, running an agent with real permissions and no second system watching it will look careless.

```text
                             ###################
                        ###########       ###########
                     #######                     #######
                  ######                             ######
                ####                                     ####
              ####             ---\\\\|||||///             ####
            ###              -----\\\\|||||/////              ###
          ###              ///-----\\\||||////----              ###
        ###               //////----\\|||///-------               ###
      ###                ||||/////-()@@@@/------\\\\                ###
     ###                 |||||||||@@@@@@@@@\\\\\\\\\                 ###
    ##                   |||||||||@@@@@@@@@|||||||||                   ##
     ###                 \\\\\\\\\@@@@@@@@@|||||||||                 ###
      ###                \\\\------/@@@@@--/////||||                ###
        ###               -------///|||\\----//////               ###
          ###              ----////||||\\\-----///              ###
            ###              /////|||||\\\\-----              ###
              ####             ///|||||\\\\---             ####
                ####                                     ####
                  ######                             ######
                     #######                     #######
                        ###########       ###########
                             ###################
           ^               ^                    ^               ^
        [agent]         [agent]              [agent]         [agent]

          |               |                    |               |
          +---------------+--------- log --------+---------------+
```

## The evidence

Google DeepMind [shared an early assessment](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/security-oversight-ai-agents) of a built-in oversight agent that inspects actions before they run. In testing by Gray Swan AI on Gemini 3.8 Flash, it cut successful prompt injections by nearly three times alongside existing safeguards, and let nearly 99% of actions in Google's internal workflows pass.

METR put two researchers inside Anthropic to [assess its monitoring](https://metr.org/blog/2026-12-22-anthropic-control-assessment). They found relatively simple ways for internal agents, if they tried, to get around it. A watcher helps, and it is not enough on its own.

## What to do

- Give agents the smallest set of permissions that does the job.
- Log every action somewhere the agent cannot edit.
- Check risky actions before they run, not after.
- Keep a way to stop it.

I am wrong if the major agent products end 2027 without any such check built in.
