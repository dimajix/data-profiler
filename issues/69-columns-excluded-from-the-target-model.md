# 69 — Columns excluded from the target model

**Status:** done
**Type:** feature
**Priority:** medium
**Area:** Export
**Summary:** Nothing can be given by hand to mark a column as one that is not to appear in the target data model - one redundant in the source system -, so that the report and the data contract show it like any other column, and a person reading them cannot tell the columns deliberately left out from those to be taken over.

## The problem

Some columns of the source system are redundant: they hold what another column holds already, in
another form or a second time. They are not to appear in the target data model, but to be left out
of it deliberately. The overrides can give a column a name, a description, a sensitivity, its
sentinels, but not that it is to be left out; the report and the contract show it as a column to be
taken over like any other.

The column is still to be profiled as it is today - counted, sampled, matched, related - and to be
listed in the exports, as the decision to leave it out is to be seen there, with what was found of
it: only marked as a column to be excluded.

## Why it matters

The report and the contract are what the experts derive the target model from. A column left out
by a decision that is written nowhere is a decision made again by everyone who reads them, or
forgotten: the redundant column is taken over after all, or its removal is asked about again. A
column dropped from the exports instead would hide the evidence the decision rests on, and leave
the reader wondering whether it was overlooked.

## Considerations

**The pattern.** A mark laid over the profile by the stages that read it, as the name and the
description of a column given by an override are: `name_given` and `description`, laid over by
`TableOverride.described_laid_over` and never written to the profile. So `scan` and `relate` stay as
they are, and the column is profiled as before.

**The interface proposed.**

- `ColumnOverride.excluded: bool = False` - True where the column is to be left out of the target
  data model, though profiled and exported as any other.
- `Column.excluded: bool = False` - the same of the column of the profile, laid over by
  `TableOverride.described_laid_over`; False in a profile written.
- `overrides.yml` of the format 7.9, a minor version, as a field is added with its default.

**The report.** The body of the column gets the class `excluded`, of a background of its own,
`--excluded`, as the columns of a sensitivity, of no information and of one value have theirs, and
its harmonized name is followed by "(excluded)". The harmonized names of the columns excluded are
left out of `Glossary.collisions`: a redundant column is often read as the column it repeats, and
the collision of the two names is none, as one of them is not to be in the model.

**The contract.** The property of the column stays, with all its rules, as the contract describes
the source. It is named as excluded in a custom property `excluded`, of the value true and a
description for the experts, as the sentinels found are named in the custom property `sentinels`
([67](67-the-sentinels-of-the-tool-in-the-contract.md)); ODCS has no field of its own for it.

**The target model.** Leaving a column out is an override of the target model of
[38](38-a-data-model-derived-from-the-profile-epic.md), whose overrides are yet to be decided - "an
entity renamed, joined, rejected". As there is no model yet, the mark is on the column of the
profile, where the model can take it from once there is one.

**To be decided.**

- **Which mark of the report prevails.** A body has one background. Recommended: `excluded` over
  the marks of a sensitivity, of no information and of one value, as it is a decision rather than a
  finding - the sensitivity still written in the cell of the range, and no information or one value
  often the reason of the decision. Alternatively, a sensitivity keeps its background, which warns
  of its values withheld.
- **Columns only, or tables as well.** Recommended: columns only, as only they are asked for; a
  table left out of the model is a question of the model of 38.

## Done when

- A column given as excluded by the overrides is profiled as before, and shown in the report on a
  background of its own, its harmonized name marked "(excluded)" and taking part in no collision.
- The contract names it as excluded in its custom property `excluded`, its property and rules
  otherwise as before.
- `docs/PROJECT.md` has a recipe of it and the reference of the field; the module docs of
  `contract`, `docs/ARCHITECTURE.md` and the example project say what changed; the tests show it.

## History

- **2026-12-01** — Opened on the maintainer's request: columns redundant in the source system are
  to be marked in the overrides as excluded from the target data model, still profiled as before
  and listed in the exports, marked there - in the report by the background of the column.
- **2026-12-01** — Done, as the maintainer decided both points as recommended: the background of a
  column excluded prevails over the marks of a sensitivity, of no information and of one value, its
  sensitivity, no information or one value still said in words in the cell of the range; and
  columns only. `ColumnOverride.excluded` is laid over as `Column.excluded` by
  `TableOverride.described_laid_over`, never written to the profile; the overrides are of the format
  7.9, the profile of 14.8. The report marks the column by the class `excluded` and "(excluded)"
  after its harmonized name, which `Glossary.collisions` leaves out; the contract names it in the
  custom property `excluded`, after the custom property `sentinels`, its property and rules as
  before. The example project excludes `ord.cust_nm`, which `cust_id` determines.
