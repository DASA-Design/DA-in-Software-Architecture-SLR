# Data profile

This folder holds the bibliographic data of the systematic literature review on Dimensional Analysis in software architecture. The data moves through three stages. Each stage has its own folder, and the next stages (screening, analysis and results) are in [../report](../report).

## Contents

1. [Overview](#1-overview)
2. [Stages and files](#2-stages-and-files)
3. [Records per archive and stage](#3-records-per-archive-and-stage)
4. [Naming and formats](#4-naming-and-formats)
5. [How the stages connect](#5-how-the-stages-connect)
6. [Handling and reuse](#6-handling-and-reuse)

## 1. Overview

| Folder | Stage | What it holds | Formats |
|---|---|---|---|
| [raw/](raw) | 1. Raw | The search results as downloaded from each archive, one export per search run or page. | BibTeX, CSV, RIS |
| [prep/](prep) | 2. Prep | One RIS file per archive, ready to import into Zotero. | RIS |
| [consolidated/](consolidated) | 3. Consolidated | The records after import into Zotero, per archive and for all archives together. | CSV, RIS |

The search ran in December 2026 over five archives for the period 2010 to 2026. The queries are in [../protocol/process.md](../protocol/process.md#4-search-strings). The archives are the ACM Digital Library, the ASME Digital Collection, IEEE Xplore, Science Direct and Springer Nature/Link. The files do not contain the full texts of the documents.

## 2. Stages and files

### 2.1 Raw ([raw/](raw))

| Archive | Files | Format | Entries |
|---|---|---|---|
| ACM Digital Library | `01 - ... -pg2010-2022.bib`, `01 - ... -pg2022-2026.bib` | BibTeX | 731 and 937 (two pages that overlap in 2022) |
| ASME Digital Collection | `03 - ASME ... -all.csv` | CSV | 484 |
| IEEE Xplore | `03 - IEEE ... -all.csv`, `-open.csv`, `-subscribed.csv` | CSV | 482, 21 and 22 |
| Science Direct | `04 - ... -pg1.ris` to `-pg7.ris` | RIS | 654 in 7 pages |
| Springer Nature/Link | `05 - ... .csv` | CSV | 930 |

The exports are kept as the archives delivered them. The archives limit how many records one export can hold, so ACM and Science Direct come in pages.

### 2.2 Prep ([prep/](prep))

One RIS file per archive, built from the raw exports so that Zotero can import all five sources in the same format. The IEEE file combines the open and subscribed exports. The Springer file adds abstracts that the raw CSV lacks.

### 2.3 Consolidated ([consolidated/](consolidated))

The Zotero library after the import, exported per archive and for all archives together (files `01` to `05` and `06 - Full Academic Sources`). Each archive has a CSV with the Zotero metadata fields and a RIS file.

## 3. Records per archive and stage

| Archive | Found by the query | Raw | Prep | Consolidated | Full text available |
|---|---|---|---|---|---|
| ACM Digital Library | 5546 | 1668 | 1574 | 1574 | 1574 |
| ASME Digital Collection | 1003 | 484 | 484 | 484 | 484 |
| IEEE Xplore | 482 | 482 | 22 | 22 | 22 |
| Science Direct | 676 | 654 | 643 | 643 | 643 |
| Springer Nature/Link | 931 | 930 | 931 | 931 | 931 |
| **All archives** | **8638** | | | **3649** (RIS) | **3654** |

- "Found by the query" is the count the archives reported in December 2026. "Full text available" is the number of records in the screening workbook that passed criterion IC-02. Both are the numbers of the paper.
- The raw ACM and Science Direct pages overlap, and repeated records disappear when Zotero imports them.
- The full-sources RIS file `06 - Full Academic Sources - DA in Archisoft.ris` holds 3649 records. The full-sources CSV file holds 3166, because it does not include the ASME records. The screening workbook `01A` (sheet `02F - All Sources`) holds 3654 records. It has 5 records more than the RIS because Zotero had merged them as duplicates of records from another archive. Use the workbook as the reference list of the 3654 records.

## 4. Naming and formats

- File names follow `NN - Archive - DA in Archisoft` with the search date `@2026-12-07` in the raw and prep files. `NN` is 01 for ACM, 02 or 03 for ASME and IEEE, 04 for Science Direct, 05 for Springer and 06 for all archives.
- The CSV files use UTF-8 and the Zotero export columns (for example `Key`, `Item Type`, `Publication Year`, `Author`, `Title`, `Publication Title`, `DOI`, `Url`, `Abstract Note`, `Manual Tags`).
- The RIS files follow the standard tags (`TY`, `TI`, `AU`, `PY`, `DO`, `AB` and others).

## 5. How the stages connect

| From | To | Where to look |
|---|---|---|
| Raw exports | Prep RIS files | [raw/](raw), [prep/](prep) |
| Prep RIS files | Zotero library and consolidated files | [consolidated/](consolidated) |
| Consolidated records | Screening workbook `01A` (17 steps, 8638 to 5 records) | [../report/notebooks](../report/notebooks) |
| Screened records and snowballing | Primary Studies and quality scores, workbook `01B` | [../report/notebooks](../report/notebooks) |
| The 8 Primary Studies | Zotero export | [../report/zotero](../report/zotero) |
| The 8 Primary Studies | Text analysis with Voyant | [../report/voyant](../report/voyant) |

## 6. Handling and reuse

- The files contain bibliographic metadata and abstracts as the archives provide them. They remain subject to the terms of the archives.
- We removed local file paths and institutional proxy links from the attachment, URL and link fields of the exports. We changed no other field.
- This repository is licensed under CC BY 4.0 (see [../LICENSE](../LICENSE)).
