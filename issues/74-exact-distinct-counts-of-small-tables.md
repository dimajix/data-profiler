# 74 — Exact distinct counts of small tables

**Status:** open
**Type:** feature
**Priority:** medium
**Area:** Scan
**Summary:** The distinct values of every column are an estimate, also of a table small enough to count them exactly, and neither the profile nor the report tells how accurate the estimate is.

## The problem

The statistics count the distinct values of a column by `approx_distinct`, of the least standard
error Trino offers, 0.40625 percent; since [73](73-more-distinct-values-than-rows.md) the count is
kept to the rows the column is filled in, and the report marks every count as an estimate, `≈`. Of
a table of few rows, counting exactly costs little, and an exact count needs no mark. Where a count
is an estimate, the report does not say how far it may be off.

## What is wanted

- The distinct values of a table up to a size are counted exactly, and the profile says of each
  count whether it is exact, so that the report marks the estimates alone.
- The report says once, as a legend of the mark, what an estimate is and its standard error.

## Considerations

**The pattern.** `keys` verifies its keys by exact distinct counts, `Dialect.exactly_distinct`, in
queries of `PER_QUERY` counts at most. The exact counts of the statistics follow it: the query of
the statistics stays as it is, one per table, and where the table has at most a number of rows, its
columns are counted again, exactly, their values without nulls and sentinels, as the estimate
counts them, in queries of `PER_QUERY` columns each, and their counts take the place of the
estimates. Counting all columns exactly in the one query of the statistics would hold the values of
every column in memory at once, and plan a stage of each: of a wide table, more than the memory of
the database and the stages Starburst allows. The items of a column of lists are counted by the
same code, on a source `unnested`, and are counted exactly alike, by the rows of their values.

**The cost.** One query more of each ten columns of a table counted exactly.

**What the profile holds.** Whether a count is exact, of each column, beside the count. To be
decided:

- a field `distinct_exact`, a boolean, False by default, so that a profile of an older minor version
  is read as of estimates (recommended);
- an enumeration `counted: exact | estimated`, which names the two, but has no third today;
- `distinct: {count: …, exact: …}`, which is a new major version: older profiles could no longer be
  read.

**Up to which size.** To be decided: a constant of the module `statistics`, of a million rows -
ten columns of a million values each in one query is what Trino holds well, and no project sets
another today (recommended) -, or a setting of `project.yml`.

**The legend.** The standard error is that of the dialect, `Dialect.distinct_error`, the same of
every column; the report, which renders the profile alone, needs it in the profile, once, in its
head - not at each column. The legend explains the mark at the header of the column of distinct
values, `≈ estimated, standard error 0.4 %`; an interval at each count, `1,000,000 ± 4,000`, was
rejected: it is the same share of every count, and would show an uncertainty of a few distinct
values that Trino counts as good as exactly.

## Done when

- The distinct values of a table up to the size decided are counted exactly, and the profile says
  of each count whether it is.
- The report marks the estimates alone, and explains the mark by a legend with the standard error.
- `docs/PROFILE.md`, `docs/ARCHITECTURE.md` and the module docs say so; the tests show it.

## History

- **2026-12-08** — Opened, from the work on [73](73-more-distinct-values-than-rows.md): the
  maintainer proposed exact counts of small tables, kept in the profile, and a legend of the
  accuracy of the estimates, as an issue of its own.
