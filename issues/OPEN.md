# Open Issues

The issues that are `open` or `in progress`: the bugs first, then by area, those of priority
`low` last; within a section by priority, then by number. Generated from the field lines of the
issue files by `issues/generate.sh`, like [INDEX.md](INDEX.md) - never edit it by hand.

## Bugs

| No. | Status | Priority | Type | Issue |
|---|---|---|---|---|
| [68](68-tables-given-that-an-environment-does-not-have.md) | open | high | bug | An override of a table that the scan does not select, or the profile does not have, ends every stage with an error, though the overrides are the same for all environments of a project, so that a new environment cannot be scanned with the overrides written for another one as soon as they give a table it does not have. |
| [19](19-names-of-tables-that-differ-in-case-alone.md) | open | low | bug | Two tables whose names differ in case alone, `Cust` and `cust`, get two files of the profile and of the workspace that are one file on a file system that ignores case, as those of Windows and macOS do. |

## Export

| No. | Status | Priority | Type | Issue |
|---|---|---|---|---|
| [71](71-notes-on-columns-in-the-report.md) | open | medium | feature | Nothing can be given by hand to note of a column a finding or a question to be cleared with the team of the system examined, so that the points to be discussed are kept apart from the report, and a person reading it cannot see at a column what is still open about it, what is important and what was cleared. |

## Architecture

| No. | Status | Priority | Type | Issue |
|---|---|---|---|---|
| [38](38-a-data-model-derived-from-the-profile-epic.md) | open | high | epic | The profile describes the tables as they are, but nothing derives from it a data model that fits the processes of the business: the tables renamed, split into the entities they hold, with their keys and the references between them. |
