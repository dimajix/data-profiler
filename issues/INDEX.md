# Issues — Index

Every issue, one line each, under its area and by number. Generated from the field lines of the
issue files by `issues/generate.sh` - never edit it by hand: change the issue file, and the
pre-commit hook (`.githooks/pre-commit`) or a run of the script brings this file up to date. How
issues are kept is described in [README.md](README.md); those open or in progress are listed in
[OPEN.md](OPEN.md).

## Profile

| No. | Status | Issue |
|---|---|---|
| [03](03-the-profile.md) | done | There is no profile yet: the stages have no format in which to hand on what they found about a database. |
| [11](11-overrides.md) | done | A wrong proposal cannot be corrected for good: a correction made in the profile is lost at the next run of describe. |
| [19](19-names-of-tables-that-differ-in-case-alone.md) | open | Two tables whose names differ in case alone, `Cust` and `cust`, get two files of the profile and of the workspace that are one file on a file system that ignores case, as those of Windows and macOS do. |
| [26](26-overrides-read-by-scan.md) | done | A profile written by scan holds the range and the values of the columns an override marks sensitive, as scan does not read the overrides, so that the profile, which is shared, holds what the overrides were to withhold. |
| [30](30-abbreviations-given-that-no-name-has.md) | done | An abbreviation the overrides give that no name of the profile has ends `describe` and `report` with an error, though the overrides are the same for all environments of a project and its glossary may well hold terms of tables that one environment does not have, or not yet. |
| [39](39-documents-of-the-formats.md) | done | The formats of `project.yml`, `overrides.yml` and the profile are described only in the prose of the README and in doc comments, without a reference of their fields and without examples of what a person writes, so that a developer writing overrides reads the code to learn what a field takes, and a description written by hand would drift from the classes it describes. |
| [40](40-overrides-in-several-files.md) | done | The overrides of a project are one file, `overrides.yml`, which grows with every table corrected and every concept given, so that a database of many tables has overrides of thousands of lines that cannot be split by subject - a glossary apart from the tables, a group of tables apart from the others - and that two developers correcting different tables change in the same file. |
| [44](44-merging-the-glossary-proposed-into-the-overrides.md) | done | What `describe` proposes of the glossary reaches the overrides only where a person copies it there by hand, concept by concept and into the right one of several files, so that the glossary of a project does not grow with what the tool found and a proposal a person agrees with stays a proposal. |
| [55](55-the-rows-a-column-is-filled-in.md) | done | How many rows of its table a column is filled in - holds a value, neither null nor a sentinel - is computed from its statistics in two places, `references` and the template of the report, under two names, "present" and "filled", instead of being asked of the table. |
| [68](68-tables-given-that-an-environment-does-not-have.md) | open | An override of a table that the scan does not select, or the profile does not have, ends every stage with an error, though the overrides are the same for all environments of a project, so that a new environment cannot be scanned with the overrides written for another one as soon as they give a table it does not have. |

## Scan

| No. | Status | Issue |
|---|---|---|
| [06](06-source-and-dialect-for-trino.md) | done | The tool cannot reach a database: nothing connects to Trino, lists its tables or sends it a query. |
| [07](07-the-stage-scan.md) | done | Nothing counts what the columns of a table hold - their nulls, their distinct values, their ranges, whether they are enumerations - and nothing takes a sample of them. |
| [18](18-a-scan-written-table-by-table.md) | done | A scan writes its profile only once it has counted every table, so that a run that fails or is interrupted at one table loses all the tables before it, and a new scan replaces the profile whole. |
| [23](23-sentinel-values.md) | done | A value that stands for no value - an empty text, `00000`, `9999-12-31` - is counted as a value like any other, so that a column of them looks filled, its range runs to the sentinel, and its share of a semantic type falls below the threshold. |
| [25](25-groups-of-columns-filled-together.md) | done | Nothing tells which columns of a table are filled together - the street, postal code and city of a different delivery address -, so that columns that belong together are named and described each on its own. |
| [34](34-primary-keys.md) | done | Nothing tells which columns identify the rows of a table, so that a data model derived from the profile has no keys, and no reference of another table can be found to them. |
| [36](36-entities-of-a-table.md) | done | A table that holds the rows of several entities of the business - told apart by a simple condition, such as the value of a column of their kind, each with columns of its own filled - is profiled as one, so that nothing tells which entities it holds and which columns belong to each. |
| [37](37-values-determined-by-another-column.md) | done | Nothing tells which columns of a table are determined by another column than its key - the name of a customer repeated in each of its orders -, so that values copied from another entity, which a normalized model holds once, are not seen. |
| [43](43-columns-of-lists-of-values.md) | done | A column whose texts are lists of values, separated by semicolons - `12;47;3` -, is taken for a column of texts like any other, so that what its values are, whether they are values of a key of another table, and whether they tell kinds of rows apart is not found: each text is counted whole, as a value of its own. |
| [59](59-sentinels-given-that-a-type-cannot-hold.md) | done | A sentinel given of a column that its type cannot hold - `N/A` of a `bigint`, `-1` of a `double`, which Trino writes `-1.0E0` - is left aside without a word, while sentinels given of a column of no text are refused, although both are overrides that cannot be what they give. |
| [61](61-enumerations-given-and-of-types-that-are-none.md) | done | Whether a column is an enumeration is decided by the count of its distinct values alone, so that a column of UUIDs, of dates, times or moments, or of floating numbers is taken for one where it has few values, and nothing can be given by hand to make a column an enumeration or none, where the tool decides otherwise. |
| [62](62-a-scan-drops-the-references-of-the-tables-it-counts-anew.md) | done | A scan drops the references and reference candidates of every table it counts anew, but keeps those of the other tables to it, so that a profile scanned again has no references of the tables counted until relate runs again, though they were only possibly outdated, as those kept are. |
| [63](63-a-separator-of-lists-given-of-a-column.md) | done | The separator of lists is given of the project and of a table alone, so that the columns of a table whose lists are of different separators cannot all be found, and a column the tool takes wrongly for one of lists, or misses, cannot be corrected by an override of the column, nor a table of no lists be given none where the project gives one. |
| [64](64-refuse-uncounted-refuses-more-than-its-name-says.md) | done | `TableOverride.refuse_uncounted` is named after the sentinels a table was not counted with, but refuses as well a column the table does not have, a primary key of no columns or of one twice, and since issue 63 a separator of lists of a column of a type that holds no texts, so that its name does not say what a reader finds in it. |
| [65](65-whether-a-table-agrees-with-the-overrides-is-decided-in-two-places.md) | done | Whether a table a resumed run counted agrees with the overrides is decided by `TableOverride.agrees_with` and, for the separator of lists, by `lists.is_listed_with`, joined in `scan`, as the overrides of a table do not know the separator of the project, so that one question has two owners and a caller that has to know both. |
| [73](73-more-distinct-values-than-rows.md) | done | The statistics of a column may count more distinct values than the table has rows, and the report shows that number as if it were exact. |
| [74](74-exact-distinct-counts-of-small-tables.md) | open | The distinct values of every column are an estimate, also of a table small enough to count them exactly, and neither the profile nor the report tells how accurate the estimate is. |

## Relate

| No. | Status | Issue |
|---|---|---|
| [35](35-references-between-tables.md) | done | Nothing tells which columns of a table refer to the key of another - the customer of an order -, so that the relationships between the tables, which a data model is made of, are left to a person to find. |
| [50](50-a-probe-of-too-many-columns-is-refused.md) | done | The stage relate puts every column indicated for ten keys into one query, without a limit, so that on a wide schema Starburst refuses the query for having too many stages and relate fails. |

## Detection

| No. | Status | Issue |
|---|---|---|
| [08](08-detection.md) | done | Nothing recognises what the values of a column are - phone numbers, postal codes, IBANs, card numbers, dates -, nor whether they are sensitive. |
| [15](15-a-detector-of-uuids.md) | done | Nothing recognises a column of UUIDs written as text, so that a key of that kind is told to the language model as nothing but a text. |
| [16](16-semantic-types-of-a-project.md) | done | The semantic types are fixed in the code, so that a pattern of one database alone - an account number `A` and ten digits - cannot be recognised without changing the tool. |
| [20](20-detectors-of-boolean-pairs.md) | done | Nothing recognises a column of flags written as `true`/`false`, `yes`/`no` or `0`/`1`, so that a flag is told to the language model as nothing but a text or a number. |
| [21](21-a-detector-of-free-text.md) | done | Nothing recognises a column of free text - comments, notes, descriptions -, so that it is told to the language model as a text like any other, and its values are disclosed like those of a code. |
| [22](22-a-condition-of-a-column.md) | done | A detector judges each value on its own, against one threshold of all types, so that a type that shows only in the values of a column together - a pair of flags, free text - cannot be recognised. |
| [41](41-detectors-of-currencies.md) | done | Nothing recognises a column of currencies - written as the alphabetic code of ISO 4217, `EUR`, as its number, `978`, or by its English name, `Euro` -, so that a currency is told to the language model as nothing but a text or a number. |
| [42](42-detectors-of-countries.md) | done | Nothing recognises a column of countries - written as a code of ISO 3166-1 of two letters, `DE`, or of three, `DEU`, as its number, `276`, or by its name, `Germany` -, so that a country is told to the language model as nothing but a text or a number. |
| [66](66-detectors-of-json-documents.md) | done | Nothing recognises a column of text whose values are JSON documents - objects or arrays, such as payloads, settings or attributes of a row -, nor the broken documents among them, so that such a column is told to the language model as nothing but a text, and is checked for codes, enumerations and free text like any other. |

## Describe

| No. | Status | Issue |
|---|---|---|
| [04](04-can-a-small-model-name-columns.md) | done | Nobody knows yet whether a language model of 1 to 2 billion parameters, running locally, names columns well enough from prepared facts - and the stage describe rests on it. |
| [09](09-the-glossary.md) | done | The original names are not split into their terms, so nothing can give a term one word for the whole database and compose harmonized names from it. |
| [10](10-the-stage-describe.md) | done | Nobody proposes words for the terms or names and descriptions for the columns: the language model is not asked. |
| [24](24-terms-written-together.md) | done | Terms written together without a separator, `LFADR` in `KD_LFADR_PLZ`, stay one term, so that the glossary needs a word for every combination of terms, and the same term reads differently where it is written together. |
| [27](27-glossary-of-concepts.md) | done | The glossary gives each term one word and nothing else, so that two abbreviations of one concept are two entries, an abbreviation of several meanings has one of them, a prefix that means nothing becomes part of every name, and the language model is told no more of a term than a word. |
| [28](28-terms-and-readings.md) | done | The terms of a name are computed whenever they are needed, and which concept a term of several stands for is said nowhere, so that the split of a name changes unseen with the profile, a name of a term repeated in two meanings cannot be read, and a scan would lose what was found of the names. |
| [29](29-the-word-of-a-concept-as-a-term.md) | done | A concept is written only as its abbreviations, not as its word, so that a name written in full - `name`, `customer_id` - finds no concept until its word is given once more as an abbreviation, and a concept cannot be given without abbreviations at all. |
| [31](31-describe-without-llm.md) | done | `describe` cannot run without the language model of its project, though splitting the names and reading those of one candidate for each term needs none, so that a person working on the glossary waits for Ollama at every run, and cannot run it at all where Ollama is not there. |
| [32](32-descriptions-of-the-database-and-its-tables.md) | done | Nothing tells the language model what the database is about - the business it serves - or what a table holds, so that it proposes concepts, chooses readings and describes columns from the names, values and statistics of one column alone, without the context a person who knows the business has. |
| [46](46-a-word-proposed-as-its-own-abbreviation.md) | done | `describe` records a term written out as an abbreviation of the concept of the same word, `iban: [iban]`, though the abbreviations of a concept are the terms it is written as beside its word. |
| [47](47-descriptions-written-as-a-dictionary-does.md) | done | The descriptions `describe` proposes of columns and concepts talk about the column or the word, `This column contains the serial number of a credit card`, where the information alone, `serial number of a credit card`, says the same. |
| [52](52-the-reference-of-a-column-shown-to-the-model.md) | done | The question for the description of a column does not show the language model the reference of the column to a key of another table, though the profile holds it. |
| [53](53-a-term-that-begins-with-digits.md) | done | A name is cut inside `3rd`, into `3` and `rd`, and a concept of `3rd` is never found. |

## Export

| No. | Status | Issue |
|---|---|---|
| [12](12-the-stage-report.md) | done | What the tool found can only be read as YAML: there is no report a person reads. |
| [48](48-the-values-of-a-column-in-the-report.md) | done | The line that separates the columns in a table of the report runs between a column and its values instead of below them, and a column of nothing but UUIDs lists all of its values, up to 500, where five say all there is to see. |
| [49](49-the-reading-of-a-name-in-the-report.md) | done | The report shows the harmonized name of a table or column but not its reading, the concept each term of the name stands for, so that a person cannot see how a name was understood, and not at all where no harmonized name comes of it. |
| [51](51-the-references-of-a-table-in-the-report.md) | done | The report writes the references of a table as running text, those to it without their key, cardinality or coverage, and nothing shows at a glance which tables a table is connected to. |
| [54](54-a-column-of-no-information-in-the-report.md) | done | A column that holds nothing but nulls and sentinels looks in the report like any other column, so that a person reading a table has to work out from its shares of nulls and sentinels which of its columns say nothing at all. |
| [56](56-a-column-of-one-value-in-the-report.md) | done | A column that holds the same value in every row of its table looks in the report like any other column, so that a person reading a table has to work out from its distinct count and its shares of nulls and sentinels which of its columns tell no row from another. |
| [57](57-export-as-open-data-contract.md) | done | The profile can only be exported as an HTML report, a document for people, so that what the tool found - the tables, columns, keys, references, sensitivity, descriptions - cannot be handed to the catalogs and tools that read an Open Data Contract Standard (ODCS) contract. |
| [60](60-the-range-of-times-in-the-contract-is-not-widened-to-their-sentinels.md) | done | The data contract widens the range of a column to the sentinels found in it, which the range is counted without, but not that of a column of the logical type `time`, so that its rule of minimum and maximum fails on rows it was observed of. |
| [67](67-the-sentinels-of-the-tool-in-the-contract.md) | done | The data contract writes, of every column of no nulls and no sentinels found, a rule against all the sentinels of the tool its type can hold - `''`, `NULL`, `null`, `N/A`, `n/a`, `-` of every column of text, the six forms of the first and the last day of every date -, although neither the overrides nor the data name them, so that the contract is full of sentinels nobody gave and nothing holds. |
| [69](69-columns-excluded-from-the-target-model.md) | done | Nothing can be given by hand to mark a column as one that is not to appear in the target data model - one redundant in the source system -, so that the report and the data contract show it like any other column, and a person reading them cannot tell the columns deliberately left out from those to be taken over. |
| [70](70-the-reference-of-a-column-at-the-column-in-the-report.md) | done | The report shows which table and key a column refers to only in the table of references below the columns, so that a person reading a column has to look it up there to see that it is a foreign key and what it refers to. |
| [71](71-notes-on-columns-in-the-report.md) | done | Nothing can be given by hand to note of a column a finding or a question to be cleared with the team of the system examined, so that the points to be discussed are kept apart from the report, and a person reading it cannot see at a column what is still open about it, what is important and what was cleared. |
| [72](72-the-open-points-at-the-top-of-the-report.md) | done | The notes of the columns that are still to be discussed - the important remarks and the open questions - are shown only at their columns, so that a person preparing a meeting with the team of the system examined has to read every table of the report to find them. |

## Command line

| No. | Status | Issue |
|---|---|---|
| [13](13-projects-and-environments.md) | done | Nothing keeps the configuration of a database together with the results of profiling it, so every run is given the URL, the tables and the paths anew, and the same database in dev, test and prod cannot be profiled side by side. |
| [17](17-the-user-apart-from-the-url.md) | done | The user of an environment is part of its URL, so that it cannot be taken from a variable while the host, the catalog and the schema stay in the configuration the team shares. |
| [45](45-a-stage-interrupted-ends-in-a-traceback.md) | done | A command stopped by Ctrl-C ends in the traceback of Python on standard error, though users are to see of a failure its message alone and the traceback goes to the log at `debug`. |
| [58](58-the-configuration-of-a-project-its-class-and-its-examples.md) | done | The example project, the README and PROJECT.md show the configuration of a project otherwise than it is - without the semantic types, the separator of lists or the contract, and of an older format -, and which sentinels a column of a type can hold is decided in two places apart from the dialect, which knows the types. |

## Simulation

| No. | Status | Issue |
|---|---|---|
| [05](05-the-simulation-environment.md) | done | There is no database to develop and test the tool against: the real Starburst is not reachable where the tool is developed. |

## Architecture

| No. | Status | Issue |
|---|---|---|
| [02](02-first-version-epic.md) | done | The tool does not exist yet: nothing scans a database, proposes names for its columns or reports what was found. |
| [33](33-major-and-minor-versions-of-the-formats.md) | done | The version of a format is raised with every change to its fields, and a document of another version is refused, so that a field added as optional makes every profile be scanned again and every `overrides.yml` and `project.yml` be edited by hand, though the document the version before wrote is read as it was. |
| [38](38-a-data-model-derived-from-the-profile-epic.md) | open | The profile describes the tables as they are, but nothing derives from it a data model that fits the processes of the business: the tables renamed, split into the entities they hold, with their keys and the references between them. |

## Tooling and process

| No. | Status | Issue |
|---|---|---|
| [01](01-initial-project-setup.md) | done | The repository is still the generic project template: its documents, checks and issue areas say nothing yet about this project, its language or its tools. |
| [14](14-a-dev-container.md) | done | The tool cannot be run on the machine that reaches the real database in a prepared environment: it has to be set up there by hand, on Windows, with its proxy, its certificates and a local language model. |
