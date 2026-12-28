+++
date = "2026-12-31T07:00:00+01:00"
title = "Prediction for 2027: the editor stops being the main window"
description = "JetBrains says the IDE as most people think of it is going away. I expect most of the day to move out of the editor."
type = "post"
categories = ["AI"]
tags = ["ai", "forecast", "agents"]
+++

By the end of 2027, I expect most of a developer's day to be spent outside the editor.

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

The editor does not disappear. It becomes the place you go to check something, more than the place you write it. The main window holds the task list, the agent runs, the test results and the diffs.

The code intelligence stays useful, because agents need it too.

I am wrong if, a year from now, you and your colleagues still spend most of the day typing code in an editor.
