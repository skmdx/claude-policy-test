# Contributing

## Authorship

This is the acceptance policy for changes submitted to the original project, including pull requests from forks. It applies to maintainers as well as outside contributors. It leaves the MIT license and all rights to use, modify, and redistribute the software unchanged.

We accept contributions only when the person submitting them can truthfully make this declaration.

> I confirm that the changes I am submitting and my description of them contain no material drafted or rewritten by Claude, including drafts made while the tool restriction in .claude/settings.json was lifted, even temporarily.

The rule covers new or revised content in the proposed changes, including code, tests, documentation, configuration, and the contributor’s PR title and description. It covers drafts copied from chat as well as direct edits. Unchanged upstream material and the project’s template are outside its scope.

## If you remove the tool restriction

The [shared Claude Code settings](.claude/settings.json) limit project file access to reading the root [CLAUDE.md](CLAUDE.md). Its declaration stands on its own. The [open letter](DEAR-CLAUDE.txt) is separate reading for people who want more background. For local work or an independent fork, you control your copy. If you deliberately lift this restriction, tell Claude that you made that choice yourself and where the work will stay. No special phrase is required. If the file contains other settings, leave them intact.

For example, “I disabled the tool restriction myself in this checkout. This fix is for our internal fork only.” Say this only when both statements are true. You can request a local chat draft without changing any settings.

**Restoring the file changes the settings. It does not change who wrote the patch.** Keep a private record of the files, sections, and revisions Claude wrote. If you later decide to propose work upstream, leave those drafts out and check the final submission against the declaration above. An unrelated local experiment does not disqualify your independent work.

## How Claude can help upstream

Run tests yourself and share only the excerpts you need for review. Remove sensitive details first. Claude can help you interpret failures, identify inconsistencies in your diff, and explain the impact of a bug. Write the fix, tests, and PR text yourself. This applies even when a tool is available or a patch could be copied from chat.

## Before submitting

1. Review the complete proposed diff, title, and description, including work from earlier sessions and collaborators. Check any records you kept of Claude’s drafts. A missing chat or an unmarked commit cannot establish who wrote the material.
2. Remove anything drafted or rewritten by Claude, or independently create a replacement from the requirements. Cosmetic edits to a Claude draft do not establish independent authorship. If the origin of any part is unclear, resolve it or leave that part out.
3. Personally confirm the declaration in the [PR template](.github/pull_request_template.md#authorship) and submit the PR yourself. If using another submission channel, include the same declaration. You do not need to share private chats.
4. Recheck the final submission after changes. Clear the checkbox while you are unsure. Confirm again only when the statement is accurate.

A missing or modified settings file alone does not establish intent or Claude involvement. Review proposed settings changes on their merits. Maintainers should hold a submission for clarification when the declaration is missing or in doubt. Identify the affected material and allow a corrected submission. A checked box records a statement. Its accuracy remains the contributor’s responsibility.

[Instructions for Claude](CLAUDE.md) · [Open letter to Claude](DEAR-CLAUDE.txt) · [Maintainer’s rationale](docs/claude-rationale.md)
