# 68 — Tables given that an environment does not have

**Status:** open
**Type:** bug
**Priority:** high
**Area:** Profile
**Summary:** An override of a table that the scan does not select, or the profile does not have, ends every stage with an error, though the overrides are the same for all environments of a project, so that a new environment cannot be scanned with the overrides written for another one as soon as they give a table it does not have.

## The problem

`Overrides.selected` refuses with an `OverridesError` every table the overrides give that the names
it is passed do not name, and every stage goes through it:

- `scan` passes the tables the source lists by the pattern of the project (`scan.py`, before it
  counts anything) and ends before the first table is counted;
- `relate` passes the tables of the profile, by `Overrides.references`;
- `describe` and `report` pass the tables of the profile, by `Overrides.laid_over`.

The overrides of a project are one set of documents for all its environments
([30](30-abbreviations-given-that-no-name-has.md)). An environment that does not have a table of
another one - a new environment, one of an older release of the application, one whose schema holds
fewer tables - is therefore no mistake of the overrides. Yet the first scan of a new environment
with the overrides written for another one ends at once, and the only way out is to take the
overrides of the tables it lacks out, and to put them back for the other environment.

[26](26-overrides-read-by-scan.md) decided that "an override naming a table that is not selected is
refused before anything is counted", and `docs/PROJECT.md` says so; that decision did not weigh
environments of different tables, as [30](30-abbreviations-given-that-no-name-has.md) later did for
the abbreviations of the glossary.

## Why it matters

The overrides are the knowledge a person builds about the tables of an application, and they are
worth most where a new environment of the same application is profiled: they should apply to the
tables it has, from its first scan on, without being edited for it.

## What is decided

As the maintainer decided: a table given that the scan does not select, or the profile does not
have, is no error, but a warning, and the stage goes on. The warning still catches a name given
wrongly - mistyped, or in another case than the table has -, by naming it.

## What is to be decided

- **Where the warning is given, and how often.** `scan` gives it once, before it counts anything;
  `describe` and `report` have `Overrides.warn_unused`, which they call once before they lay the
  overrides over, as [30](30-abbreviations-given-that-no-name-has.md) did for abbreviations.
  `relate` calls no `warn_unused` today. `Overrides.selected` would then no longer raise, and its
  callers would not have to know which tables were left aside.
- **A reference to a table the profile does not have.** `TableOverride.references` refuses a
  reference given to a table that is not profiled (`overrides.py`, "which is not profiled"); in an
  environment that lacks the table referred to, that is the same case as above. Options: warn of
  it and leave the reference aside, as the table referred to is not related; or keep refusing it.
- **Columns a table does not have.** An environment of an older release may have a table with
  fewer columns; `_refuse_missing` refuses an override naming a column the table does not have.
  Whether that is the same case, or a mistake to be refused as before, is to be decided, possibly
  in an issue of its own.

## Done when

- A table given that the scan does not select, or the profile does not have, is named in a warning,
  once a stage, and `scan`, `relate`, `describe` and `report` go on.
- What is decided of references to such a table, and of columns, is done or recorded.
- `docs/PROJECT.md` says what is warned of instead of refused.

## History

- **2026-11-26** — Opened, as the maintainer decided: scanning a new environment with the overrides
  of another one must not end because the overrides give tables it does not have; a warning is
  enough.
