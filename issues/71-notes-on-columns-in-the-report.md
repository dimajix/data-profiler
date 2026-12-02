# 71 — Notes on columns in the report

**Status:** done
**Type:** feature
**Priority:** medium
**Area:** Export
**Summary:** Nothing can be given by hand to note of a column a finding or a question to be cleared with the team of the system examined, so that the points to be discussed are kept apart from the report, and a person reading it cannot see at a column what is still open about it, what is important and what was cleared.

## The problem

Working through the report of a database, the person examining it finds things to be cleared with
the team of the system: a column whose values contradict its name, a reference that seems to be
missing, a sentinel nobody explained. These findings and questions are kept somewhere else today -
in a spreadsheet, in mails, in the head -, apart from the column they are about. The overrides can
give a column a name, a description, a sensitivity, its sentinels and whether it is excluded
([69](69-columns-excluded-from-the-target-model.md)), but no note.

## What is wanted

- In the overrides, optional notes of a column: free text, written by the person examining the
  database.
- In the report, the notes of a column in the cell of its description, as a paragraph of their own
  below the description, in a striking colour, so that the points to be discussed are seen at a
  glance.
- A note can be marked by its first characters as of a kind, which changes its colour and puts a
  coloured icon of its kind before it:
  - `(!)` - an important remark;
  - `(?)` - an open question;
  - `(/)` - cleared.

## Considerations

**The pattern.** A mark laid over the profile by the stages that read it, as the description given
of a column and its exclusion are: laid over by `TableOverride.described_laid_over` and never
written to the profile, so that `scan`, `relate` and `describe` stay as they are.

**The interface proposed.**

- `ColumnOverride.notes: tuple[Note, ...] = ()` - the notes of the column, in their order.
- `Note` - a note given of a column: its `kind` and its `text`, the prefix of its kind taken off.
- `NoteKind` - the kind of a note: `REMARK` (no prefix), `IMPORTANT` (`(!)`), `QUESTION` (`(?)`),
  `CLEARED` (`(/)`); each knows its prefix, so that the prefixes are written once.
- `Column.notes: tuple[Note, ...] = ()` - the same of the column of the profile, laid over by
  `TableOverride.described_laid_over`; empty in a profile written.
- `overrides.yml` of the format 7.10, a minor version, as a field is added with its default.

**A note or notes.** One text of a column would do for one point; a column often has several - a
question asked, another one cleared -, each of its own kind. Recommended: a list of texts, each a
note of its own kind. A single text is still written as a list of one.

**The kind: a prefix or a field.** The kind can be the first characters of the text, as asked, or a
field of its own (`{kind: question, text: …}`). Recommended: the prefix, as asked - a note is
written in one line, and the kind changes as it is cleared by editing three characters. It is read
once, by the overrides, into `Note.kind`, so that the report never looks at the prefix, and a
prefix that is none of the three - `(x)` - is part of the text of a remark. A note of no prefix is a
remark, in a colour of its own, as striking as the others but neutral.

**The colours and icons.** Each kind its colour, a variable of the stylesheet as the marks of the
columns have theirs (`--excluded`, …): a remark blue, important red, a question orange, cleared
green, and the text of a cleared note muted, as it is no longer to be discussed. The icon is a
character in a coloured circle drawn by the stylesheet - `!`, `?`, `✓`, `i` -, so that the report
stays one file without images or fonts. A cleared note stays in the report, as the answer is
worth keeping beside the column.

**Columns only, or tables and the database as well.** Questions may be about a table as a whole.
Recommended: columns only, as only they are asked for; notes of a table follow the same way, once
asked for.

**The data contract.** The notes are working notes of the examination, not a description of the
source. Recommended: the contract does not write them. Alternatively, a custom property `notes`,
as the exclusion is named in the custom property `excluded`.

**An overview of the points open.** Finding every open question means reading every table.
Recommended: not in this issue; a list of the notes of the report by kind, or their count at each
table, is an issue of its own once the notes are used.

**To be decided.**

- A list of notes or a single one (recommended: a list).
- The kind as a prefix of the text or a field of its own (recommended: the prefix).
- Notes in the data contract or not (recommended: not).

## Done when

- The overrides take notes of a column, each of a kind read from its prefix, refusing nothing but
  what is no text.
- The report shows the notes of a column below its description, each in the colour and with the
  icon of its kind, the prefix not shown.
- `docs/PROJECT.md` has a recipe of it and the reference of the field; the module docs of `report`,
  `docs/ARCHITECTURE.md` and the example project say what changed; the tests show it.

## History

- **2026-12-02** — Opened at the request of the maintainer.
- **2026-12-02** — Decided as recommended: a list of notes, the kind as the prefix of the text, and
  the notes not in the data contract. Done so: `ColumnOverride.notes` and `Column.notes`, of the
  form `WrittenNote`, read into a `Note` of a `NoteKind`, whose value is its prefix, spaces before
  the prefix aside; laid over by `TableOverride.described_laid_over` and never written to the
  profile, of the format 14.9, the overrides of the format 7.10. The report shows them below the
  description and the reference of the column, each a paragraph in the colour of its kind after a
  round icon drawn by the stylesheet, a cleared one muted. The module docs of `report` and
  `contract`, `docs/ARCHITECTURE.md`, `docs/PROFILE.md`, `docs/PROJECT.md` with a recipe, and the
  example project say so.
