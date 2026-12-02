# 72 — The open points at the top of the report

**Status:** done
**Type:** feature
**Priority:** medium
**Area:** Export
**Summary:** The notes of the columns that are still to be discussed - the important remarks and the open questions - are shown only at their columns, so that a person preparing a meeting with the team of the system examined has to read every table of the report to find them.

## The problem

Since [71](71-notes-on-columns-in-the-report.md) the overrides give notes of a column, each of a
kind, and the report shows them below the description of the column. To prepare the discussion with
the team of the system examined, the points still open are wanted together, not scattered over the
tables of a report that may run to hundreds of columns.

## What is wanted

At the top of the report, before the tables, a list of all the open points: the notes of the kinds
`(!)`, an important remark, and `(?)`, an open question, each with the table and the column it is
about. Remarks and notes cleared are not listed there.

## Considerations

**The pattern.** The report already says at its top what holds of the whole database - the counts
of tables, columns and sensitive columns, the navigation to the tables. The list follows them, in
the header, before the first table.

**Which notes are open: a concept of its own.** That the important remarks and the questions are
the ones still to be discussed is a property of their kinds, not a filter of the template. Proposed:
`NoteKind.open` - whether a note of the kind is still to be discussed: True of `IMPORTANT` and
`QUESTION`, False of `REMARK` and `CLEARED`. The template lists the notes whose kind is open, so
that a kind added later says itself whether it is listed.

**What a line of the list shows.** The table and the column by their original names, as the
reference of a column and the column dependencies name them, then the note in the colour and after
the icon of its kind, as at its column - the same classes, so that the stylesheet holds one style
of them. The original names are what the team of the system knows; the harmonized names are a
proposal of the tool.

**A link to the column.** Each line links to the column it is about, so that its statistics and its
values are a click away. The body of each column gets an id, `column-<table>-<column>`, as each
table has `table-<table>`.

**The order.** Proposed: the order of the report - by table, then by column, the notes of a column
in their order -, so that the list reads as the report does, and the kind is told by its colour and
icon. Alternatively, the important remarks first, then the questions, each by table and column.

**A report of no open points** shows no list, as a table of no references shows no table of them;
the navigation gets a link to the list where there is one.

## Done when

- The report lists at its top, before the tables, every note of an open kind, with the table and
  the column it is about, linking to the column, in the colour and after the icon of its kind;
  remarks and notes cleared are not listed, and a report of none shows no list.
- The module docs of `report`, `docs/ARCHITECTURE.md` and the recipe of the notes in
  `docs/PROJECT.md` say so; the tests show it.

## History

- **2026-12-02** — Opened at the request of the maintainer.
- **2026-12-02** — Decided as recommended: the order of the report, the original names, a link to
  the column. Done so: `NoteKind.open` names the open points, the important remarks and the
  questions; the report lists them in a section of their own at the top of its main part, linked
  from the navigation where there are any, each line in the classes of its kind, as at its column,
  and linking to the first row of the column, `column-<table>-<column>`. The kind `(?)` is called a
  question in the documents, no longer an open question, as the open points are of both kinds. The
  module docs of `report`, the reference of `notes`, `docs/ARCHITECTURE.md` and `docs/PROJECT.md`
  say so.
