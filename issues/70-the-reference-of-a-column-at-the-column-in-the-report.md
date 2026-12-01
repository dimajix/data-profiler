# 70 — The reference of a column at the column in the report

**Status:** done
**Type:** feature
**Priority:** low
**Area:** Export
**Summary:** The report shows which table and key a column refers to only in the table of references below the columns, so that a person reading a column has to look it up there to see that it is a foreign key and what it refers to.

## The problem

The references of the columns of a table are a table of their own in the report, below the columns
([51](51-the-references-of-a-table-in-the-report.md)). A person reading the columns of a table -
their names, descriptions, types and statistics - does not see at a column that it refers to a key
of another table, nor to which: it is to be looked up in the table of references, column by column.

## What is wanted

At the description of a column that refers to a key, a line naming the table referred to and its
column of the key. The references going out alone: those coming in, of other tables to a key of
this one, stay in the table below the columns, as they are.

## Considerations

- **Where the line stands.** A line of its own in the cell of the description, below the
  description, as the reading of a name is a line of its own below the harmonized name. Proposed: it
  is at the description, as asked, and makes the row no taller than the description does. The other
  way, a row of its own below the column, spanning its cells, as the values and sentinels of a
  column are, would add a row to every column that refers, for a line of a few words.
- **What it says.** `refers to <table>.<key>`, by the original names, as the column dependencies
  already mark a determinant that is a reference; one macro writes both. Its coverage, cardinality
  and whether it is given stay in the table of references.
- **The reference candidates** are not shown at the column: none of them is a reference, and they
  have a paragraph of their own below the references.

## Done when

- A column that refers to a key shows, at its description, the table and the column of the key it
  refers to; a column of reference candidates alone, or of none, shows nothing of it.
- The module docs of `report` say so.

## History

- **2026-12-01** — Opened at the request of the maintainer.
- **2026-12-01** — Done, as proposed: a line of its own in the cell of the description,
  `refers to <table>.<key>`, styled as the reading of a name is; one macro of the template writes it
  there and in the column dependencies. The module docs of `report` and `docs/ARCHITECTURE.md` say
  so.
