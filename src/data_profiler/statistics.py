"""The statistics of a table, counted by one query built from the building blocks of the dialect.

The query asks for the rows of the table, and for each column its nulls, the rows of each of its
sentinels and the approximate number of its distinct values, for a column whose values have an order
its smallest and its largest value, and for a column of texts the lengths of its shortest and of its
longest value. The sentinels of a column are those of the tool, or those given of it by hand, of
them those its type can hold, as the dialect tells, each counted apart, so that a person sees which
a column has; what is counted of its values leaves them aside, but its nulls. A column whose values
the database writes as no text - an array, a map, a binary - can hold none. The row the query
returns is read along the same list of expressions it was built from, so that its form is known in
this module alone. The number of distinct values is an estimate, which may exceed the true one: it
is kept to the rows the column is filled in, the most the true one can be. The range of a column is
of values of the database, as the text the dialect reads them as; whether it goes into the profile,
the module `disclosure` decides.
"""

from collections.abc import Collection, Iterable, Mapping
from dataclasses import replace
from itertools import chain

from data_profiler.counts import counted
from data_profiler.detect import sentinels
from data_profiler.profile import Column, Lengths, Range, Statistics, Table, Value
from data_profiler.source import Source


def count(
    source: Source,
    table: str,
    given: Mapping[str, tuple[str, ...]],
    columns: Collection[str] | None = None,
) -> Table:
    """The table `table` of `source`, its columns with their types and statistics.

    Args:
        source: The schema the table is in.
        table: The name of the table.
        columns: The columns to count, by their names, all of the table where None; the table
            holds those alone.
        given: The sentinels given by hand of its columns, by their names, in place of those of
            the tool; a column not named has those of the tool.

    Returns:
        The table, its rows counted, its columns in their order, each with those of the sentinels
        given of it that its type can hold, for `refuse_unfit` to refuse the others.

    Raises:
        SourceError: The schema has no such table, or the database fails to count it.
    """
    dialect = source.dialect
    # Of each column, the sentinels given it was counted with, the sentinels counted, and the
    # expressions of each group of its statistics; a group that is not asked for has none.
    asked = []
    for name, kind in source.columns(table).items():
        if columns is not None and name not in columns:
            continue
        given_of = given.get(name)
        texts = dialect.held(kind, sentinels(given_of))
        counted_with = None if given_of is None else tuple(t for t in given_of if t in texts)
        values = dialect.column(name)
        kept = dialect.without(name, kind, texts)
        of_counts = [dialect.nulls(values), dialect.distinct(kept)]
        listed = sorted(texts)
        of_sentinels = [dialect.sentinels(name, kind, {text}) for text in listed]
        of_range = (
            [dialect.text(dialect.smallest(kept), kind), dialect.text(dialect.largest(kept), kind)]
            if dialect.is_ordered(kind)
            else []
        )
        of_lengths = (
            [dialect.shortest(kept), dialect.longest(kept)] if dialect.is_text(kind) else []
        )
        groups = (of_counts, of_sentinels, of_range, of_lengths)
        asked.append((name, kind, counted_with, listed, groups))
    expressions = chain.from_iterable(chain.from_iterable(groups) for *_, groups in asked)
    statement = dialect.select([dialect.rows(), *expressions], table)
    (row,) = source.query(statement, f"counting the statistics of {source.name(table)}")
    answers = iter(row)
    rows = counted(next(answers), table)
    found_columns = []
    for name, kind, counted_with, listed, groups in asked:
        counts, found, ranged, lengths = ([next(answers) for _ in group] for group in groups)
        statistics = _statistics(
            rows, counts, zip(listed, found, strict=True), ranged, lengths, f"{table}.{name}"
        )
        found_columns.append(
            Column(name=name, type=kind, statistics=statistics, sentinels=counted_with)
        )
    return Table(name=table, rows=rows, columns=tuple(found_columns))


def _statistics(
    rows: int,
    counts: list[object],
    found: Iterable[tuple[str, object]],
    ranged: list[object],
    lengths: list[object],
    where: str,
) -> Statistics:
    """The statistics of the column `where`, from what each group of its expressions counted.

    A group that was not asked for, or that holds nulls only, as of a column of nulls, is None;
    `found` are the sentinels asked for, each with its rows, of which those of none are left out.
    The distinct values are at most those of the `rows` of the table the column is filled in.
    """
    nulls, distinct = counts
    of_sentinels = ((text, counted(number, where)) for text, number in found)
    sentinels = sorted((Value(text, number) for text, number in of_sentinels if number), key=_most)
    smallest, largest = ranged or (None, None)
    shortest, longest = lengths or (None, None)
    statistics = Statistics(
        nulls=counted(nulls, where),
        distinct=counted(distinct, where),
        lengths=None
        if shortest is None
        else Lengths(counted(shortest, where), counted(longest, where)),
        range=None if smallest is None else Range(str(smallest), str(largest)),
        sentinels=tuple(sentinels),
    )
    return replace(statistics, distinct=min(statistics.distinct, statistics.filled(rows)))


def _most(value: Value) -> tuple[int, str]:
    """The order of the sentinels of a column: the most frequent first, else by their texts."""
    return -value.rows, value.value
