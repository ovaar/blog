+++
date = "2026-12-31T07:00:00+01:00"
title = "Starting for 2027: you no longer open an editor"
description = "JetBrains says the IDE as most people think of it is going away. From 2027, you open files to check work, not to write it."
type = "post"
categories = ["AI"]
tags = ["ai", "forecast", "agents"]
+++

Starting in 2027, as a software engineer you no longer open an editor to write code. You will still open files. You will do it to check work, not to write it.

```text
  +----------------------------------------------------------------------+
  | o o o    main.ts  x   agent.ts  x                                    |
  +----------------------------------------------------------------------+
  |                                                                      |
  |   1  import { agent } f'om '...g nt        .  ''   .      ..,        |
  |   2                                       .  .   ,.:,, ,`,'` `       |
  |   3  export async func io  ship . .'  {           .   ':      `      |
  |   4    const plan = .wa . a en .. 'n   s '  ,                   '    |
  |   5    for (co.s  ste   f  .an' {       :   ,    `     ':    :     . |
  |   6      await ag''t..''t.s'            .        .    :              |
  |   7      await agen .te t(st'')          ,,      ,`            '     |
  |   8    }                                          `   `` '           |
  |   9    return age t'. enP    e.u..t     .,  . .    , `           `   |
  |  10  }                                    ,   ',:  ,  '          ` ' |
  |  11                                     :'    ,      .  : ,          |
  |  12  /  yo  were h re                    `   ` .  ,              :   |
  |   1  im'or  ' ag .t } f om ..  . ...          .      ,  :  :      '  |
  |   2                                        . '   `     `'    .     ' |
  |   3  exp'.t  s.'c   n.'i'   h. ( ''     '  `  '       '       `   `  |
  |   4    con t 'l n   a..i. 'g.n' . . .    ,,    ,` '   :              |
  |   5    f r (    t    .    '' '  '                ,   :     ,  .  .   |
  |   6      'w'it a .n  ed....' ''            ..  :  ,        .      '  |
  |   7      aw'    ge  ...' '  e'.                   '             ,    |
  |   8                                           `  ` .`     '       `  |
  |   9    re  r. ag'nt'. ' .        ''      ` `,`:     '. `,      ., ,  |
  |  1.                                            `        :       '    |
  |  11                                          . .      :'      ` .'   |
  |  '2  .  ... we ' ..                     ,   ``.      '' :    '     : |
  |                                                                      |
  +----------------------------------------------------------------------+
```

## The evidence

In December 2026 JetBrains [wrote](https://blog.jetbrains.com/blog/2026/12/15/redefining-the-ide-intelligence-delivered-everywhere/) that the IDE, as most people think of it, is going away. Its answer is a new product, JetBrains Focus, due in early access in 2027, that brings repositories and agents together in one interface. It is also building a command-line tool that gives agents direct access to the code engine behind its IDEs. JetBrains [plans to move its IDE development to Focus](https://thenewstack.io/jetbrains-agentic-sdlc-announcement).

## What changes

Agents write the code. Your main window holds the task list, the agent runs, the test results and the diffs. You open a file when a diff or a failing test gives you a reason to look. When something is wrong, you tell the agent what to change instead of typing the fix.

The code intelligence inside the IDE stays useful, because agents need it too.

If you're still opening your IDE to edit code, try it, uninstall it and start writing laws for agents to abide by instead. A law is a check that fails the build, not a line of prose an agent may skip. I wrote about that in [Write laws, not another line in AGENTS.md](/blog/write-laws-not-agents-md-lines/).
