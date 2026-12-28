+++
date = "2026-12-30T07:00:00+01:00"
title = "Prediction for 2027: humans stop reading every diff"
description = "Agents write more code, review takes longer and finished work barely moves. Something in the process has to change."
type = "post"
categories = ["AI"]
tags = ["ai", "forecast", "agents"]
+++

In 2027, serious teams will merge low-risk changes that no human has read.

```text
  PR // // PR <> // () // {} ++ // <> ++ // PR  ++ ++()     // ()<> ++  PR
  //  ++ //   ++ <>  () ++ <>   PR  {} PR   PR  {}       ++ {}{} <> ++ PR
   {}PR              PR <>PR  //// ++ {} ()  //<>        ++()  PR   {}
  () // ()    ++     (){}    {}  ()++ ()  PR    ++{}  {}PR    ()  ()   PR
      PR() <>  () ()   <> // PR    <>  // ++<>     () ////  {}{} //  <>
  ++ // <> ()  //    //    {} PRPR  <>    {}PR PR    {}  ++ ++ <> PR ++ //
     <>  <>   PR     PR () <>   ++     <><> PR  ++// {} {}    ++ ++ ++ ()
  //  <> () //{} PR           PR()        // <>++  ++      <>     {} <>{}
  <> {} PR  ()()        ()   <>     ()//    () <> () PR    () PR  <>()  ++
        {}  PR    <><>  ++ //PR  ()()  PR// PR  <>       PR<> ()  {} <>PR

  \   # * * = * + +   = + # # * # #   = + + + *     = #   = + = * + + =  /
     \ * = * *     = = + + +   # * = + * + = = * +     # *   # *   #  /
        \ = #     * # = # +   * # + = =   +   + = = #   + = * = +  /
           \ #     * +   = = = = + * = #   * #   #   *          /
              \   =   * *     # + *   = +   #   * +   * * #  /
                 \ # #   + # +   # = *   +     * +        /
                    \ + # *   #   + *     # * * = =    /
                       \     + + + = = = * = =   *  /
                          \   *   *   + # =   =  /
                             \   # + + # + =  /
                                |          |
                                |    PR    |
                                |          |
                                |          |
                          +----------------------+
                          |                      |
                          |   REVIEW  [ o_o ]    |
                          |                      |
                          +----------------------+

                                    v
```

## The evidence

A Harvard working paper by Fiona Chen and James Stratton looked at 718 companies. [As summarised by ComplexDiscovery](https://complexdiscovery.com/harvard-researchers-find-ai-coding-agents-shifted-the-bottleneck-to-code-review), firms that adopted coding agents added about 30% more code, finished work did not measurably rise, and getting code through review took 49% longer. It is a working paper with no sign of completed peer review, so treat the numbers with care.

## What I expect

Teams will not solve this by reviewing faster. I expect them to sort changes by risk:

- A dependency bump or a copy change merges on green checks.
- A change to payments, permissions or data needs a person.
- An agent reviews everything, and a person reads what it flags.

The hard part is writing down which change belongs where, and building checks you trust enough to act on.

I am wrong if, at the end of 2027, a human approval on every pull request is still the normal rule at teams that use agents heavily.
