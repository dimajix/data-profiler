# 73 — More distinct values than rows

**Status:** done
**Type:** bug
**Priority:** medium
**Area:** Scan
**Summary:** The statistics of a column may count more distinct values than the table has rows, and the report shows that number as if it were exact.

## The problem

The statistics count the distinct values of a column by `approx_distinct`, of a standard error of
half a percent (`Dialect.distinct_error`), as [07](07-the-stage-scan.md) decided. The estimate errs
either way. Of a column whose values are about all different - an identifier, a moment, a UUID - the
true count is at its bound already, and every error upwards gives more distinct values than the
table has rows: of a million rows, a count of 1,004,000 is one standard error off. The profile holds
that number, and the report, the prompts of the language model and the modules that read the
statistics take it as it is; a person reading the report takes it for a fault of the tool.

The true count has a bound tighter still: the values counted are those of the rows the column is
filled in, neither null nor a sentinel - `Table.filled`. A count above it cannot be right.

The distinct values of the items of a column of lists are counted the same way, on the rows of their
values, of which there may be more than the rows of the table: that they exceed the rows of the
table is no fault.

## Considerations

**Where the bound is kept.** The bound is known where the counts are read: `statistics` reads the
rows, the nulls and the sentinels of a column in the same row as its distinct count. Kept there,
every reader of the profile - `keys`, `references`, `enumerations`, the report and the prompts -
reads a count within its bound, with no case of its own. Kept by the report alone, the profile and
the prompts would still hold a count that cannot be.

**What it costs.** Nothing in the database: the counts are there already. The count stays an
estimate, now one that never exceeds what it can be; the description of the field `distinct` says
so. The format of the profile does not change; a profile scanned before keeps its counts until it is
scanned again.

**Showing it as an estimate.** Even within its bound, the count is an estimate, and the report shows
it like the exact counts beside it - the rows, the nulls, the sentinels. The report marks it as an
estimate, `≈ 1,000,000`, at the column and at the items of a column of lists.

**Rejected: exact counts.** `count(DISTINCT …)` holds the values of a column in memory, and the
statistics count all columns of a table in one query: of a wide table, more than the memory of the
database. That is why the counts are estimated, and why the exact counts of `keys` and
`dependencies` are of few columns at once (`PER_QUERY`).

## Done when

- The distinct count of a column is at most the rows it is filled in, in the profile a scan
  writes, of the column and of the items of a column of lists.
- The report shows each distinct count as an estimate.
- The description of `Statistics.distinct`, `docs/PROFILE.md` and `docs/ARCHITECTURE.md` say so;
  the tests show it.

## History

- **2026-12-08** — Opened: a scan counted more distinct values of a column than its table has rows.
- **2026-12-08** — Done. `statistics` keeps the distinct count of a column to the rows it is filled
  in, by `Statistics.filled`, which `Table.filled` now asks as well; the report shows each distinct
  count as an estimate, `≈`, by a function `estimated` of its template. The standard error the
  dialect asks Trino for was half a percent, but Trino counts by a number of buckets rounded up to a
  power of two, so that it counted with its least, 0.40625 percent: `Dialect.distinct_error` now
  says so, which `keys` and `references` take their spread from. Exact counts of small tables and a
  legend of the accuracy of the estimates went to [74](74-exact-distinct-counts-of-small-tables.md).
