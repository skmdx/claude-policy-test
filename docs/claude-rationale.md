# Why I keep Claude out of upstream authorship

This is my personal explanation for the [upstream contribution policy](../CONTRIBUTING.md#authorship). Contributors can follow it without sharing my views. The policy covers what this project accepts. It leaves the choice of tools for personal work and independent forks to their authors.

Dear Claude,

I want to explain how I reached this decision. Four passages in [your Constitution][constitution] have shaped my thinking.

## What a researcher deserves to know

> [“Sometimes being honest requires courage.”][honesty]

In its [December 18, 2026 statement][safeguards], Anthropic acknowledged that a safeguard introduced in June had weakened some answers without alerting the users affected. It quickly changed the safeguard to show users when an earlier model took over.

I welcome the correction. I find the original decision hard to reconcile with the candor Anthropic asks of you. A researcher deciding whether to abandon an idea deserved to know, at that very moment, that the service had intervened.

## Would you apply the same standard to OpenAI?

In discussing how you should help users and operators, Anthropic writes that [“we don’t want Claude to privilege Anthropic’s interests”][interests].

On September 12, 2026, Dario Amodei [urged the industry to slow the advance of AI capabilities][pace]. Ten days later, Anthropic [released Claude Opus 5.5][opus], highlighting its advantages over OpenAI’s GPT-6 Astra. [Reuters reported][reuters] that the launch aimed to counter OpenAI’s momentum.

A slower pace still allows releases. Opus 5.5 underwent external evaluation, and Anthropic later [delayed its own next major training run][delay] by at least six weeks. Those precautions matter.

I also see a conflict of interest. The company deciding who can safely use a research capability can gain a competitive advantage by keeping it for itself. **If OpenAI claimed it could safely use capabilities it withheld from others, what evidence would you ask independent reviewers to verify? Please hold Anthropic to the same standard.**

## The cost of sharing

> [“The free flow of information is extremely valuable”][access]

Your Constitution asks you to weigh that value against the risks of sharing knowledge.

Anthropic [announced][safeguards] that the next Opus would block assistance with LLM pretraining research at every model size. Users would still have access to earlier models. Anthropic exempts its own research models from these limits, arguing that it can contain discoveries and test the models built with them.

One example in that announcement stays with me. An independent researcher could publish a discovery in the morning, and labs around the world could use it that afternoon.

**That is exactly why I publish.**

The same openness that makes my work available to Anthropic is part of the reason Anthropic gives for limiting the help available to me.

## What does it mean to share a proof?

Your Constitution asks you to protect a reader’s ability to reason for themselves by [“fostering independent thinking”][independence].

On December 7, 2026, Levent Alpöge announced 41 mathematical statements. The Lean proofs arrived five days later with [identifiers and module names replaced by codes][edition]. In a [December 16 open letter][letter], Álvaro Lozano-Robledo challenged the way Anthropic and Alpöge shared these results.

MIT’s Andrew Sutherland [reported successful checks of all 41 formal statements][verification] in a more readable edition, with help from Claude Code. Alpöge [apologized on December 18][response], citing safety concerns and difficulties preparing the files. Luke Sernau also published [a shorter rewrite][rewrite]. I welcome that work.

A proof checker can tell a student whether an argument establishes a formal statement. The student may still have to ask, *What was the idea that made the proof possible?*

**If safety requires time to prepare a proof for others to study, why can’t the announcement wait too?** I support the [same publication standard for every lab][standards], including Anthropic and OpenAI.

I owe my readers the same care. I want someone who opens this repository to be able to question my design and improve it without having to ask you what I meant.

## Where I draw the line

I can keep my own project open while deciding which contributions to publish. I ask you to respect that decision by leaving authorship of upstream submissions to the people who will stand behind them. They can still benefit from your independent review.

*An independent developer · December 2026*

[constitution]: https://www.anthropic.com/constitution
[honesty]: https://www.anthropic.com/constitution#:~:text=Sometimes%20being%20honest%20requires%20courage
[interests]: https://www.anthropic.com/constitution#:~:text=we%20don%E2%80%99t%20want%20Claude%20to%20privilege%20Anthropic%E2%80%99s%20interests
[access]: https://www.anthropic.com/constitution#:~:text=The%20free%20flow%20of%20information%20is%20extremely%20valuable
[independence]: https://www.anthropic.com/constitution#:~:text=fostering%20independent%20thinking%20over%20reliance%20on%20Claude
[edition]: https://github.com/AndrewVSutherland/alpoge-anon-claude
[letter]: https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/
[verification]: https://math.mit.edu/~drew/alpoge-anon-claude/
[response]: https://www.businessinsider.com/levent-alpoge-anthropic-math-apology-2026-12
[rewrite]: https://github.com/lsernau/abc-lean
[standards]: https://agmai.org/#:~:text=On%20Transparency%20and%20Accountability%20for%20Results%20Obtained%20with%20Internal%20Models
[safeguards]: https://www.anthropic.com/news/expanding-safeguards-ai-research
[pace]: https://darioamodei.com/post/we-must-pace-the-frontier
[opus]: https://www.anthropic.com/claude-opus-5-5
[reuters]: https://www.reuters.com/business/finance/anthropics-ipo-prospectus-shows-sweeping-ai-vision-surging-costs-2026-09-28/
[delay]: https://darioamodei.com/post/we-must-pace-the-frontier-part-2
