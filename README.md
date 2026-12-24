# Introduction to Dimensional Analysis in Software Architecture: A Systematic Literature Review

Supplementary material for a systematic literature review (SLR) on Dimensional Analysis (DA) in software architecture and development. The repository holds the protocol, the search data, the screening and analysis workbooks and the text analysis, so that a reader can check and repeat the review.

## 1. Research questions

| ID | Question |
|---|---|
| RQ-01 | What are the current applications of Dimensional Analysis in modern software development or architecture? |
| RQ-02 | How do engineers use Dimensional Analysis in software development or architecture? |
| RQ-03 | What are the software tools associated with Dimensional Analysis? |

## 2. The review in numbers

| Item | Value |
|---|---|
| Archives | 5 (ACM Digital Library, ASME Digital Collection, IEEE Xplore, Science Direct, Springer Nature/Link) |
| Period | 2010 to 2026 for the database search. Studies found by snowballing may predate 2010. |
| Search | December 2026 (exports of 7 December 2026) |
| Records found | 8638 |
| Records with full text available | 3654 (42.3%) |
| Screening | 17 steps, FLT-01 to FLT-17 (8638, 3654, 2491, 55, 21, 11, 5 records, then +5 by snowballing, then 8 after quality assessment) |
| Quality assessment | 6 Quality Features, rated 1.0, 0.5 or 0.0. Threshold of an average of 0.75. |
| Primary Studies | 8 (PS-01 to PS-08) |
| Data fields | 16 (10 data fields and 6 metadata fields) |
| Mapping categories | 4 |
| Text analysis | 8 documents, 70,335 words, 8,583 unique word forms, 5 topics |
| Insights | 12 |

## 3. Repository map

```
README.md
LICENSE
protocol/                 The protocol of the review
  process.md                Process, research questions, search strings, criteria,
                            fields, categories, quality features, screening steps,
                            text analysis settings, references
  img/                      The process diagrams (png and svg)
data/                     The bibliographic data
  profile.md                What each folder holds and how many records
  raw/                      Search results as downloaded from each archive
  prep/                     One RIS file per archive, ready for import into Zotero
  consolidated/             Records per archive and for all archives, after import
report/                   Screening, analysis and results
  insights.md               The 12 insights and an index of the evidence
  notebooks/                01A screening workbook, 01B Primary Studies workbook
  zotero/                   Export of the 8 Primary Studies (csv, ris, html report)
  voyant/                   Text analysis of the Primary Studies
    data/                     Voyant exports, stopword lists, corpus workbook
    md/                       Results as notes
    img/                      Figures (png and svg)
    scripts/                  Stopword script and its requirements
```

## 4. The Primary Studies

| ID | Study | Year | DOI | Zotero key |
|---|---|---|---|---|
| PS-01 | Dumka et al., Implementation of Buckingham's Pi Theorem Using Python | 2022 | 10.1016/j.advengsoft.2022.103232 | MYTEGS2T |
| PS-02 | Numrich and Heroux, Self-Similarity of Parallel Machines | 2011 | 10.1016/j.parco.2010.11.003 | KJWNN35S |
| PS-03 | Numrich, Computer Performance Analysis and the Pi Theorem | 2010 | 10.1007/s00450-010-0147-8 | 7RV9TX4R |
| PS-04 | Numrich, Computational Forces in the SAGE Benchmark | 2008 | 10.1016/j.jpdc.2008.12.001 | AC5DH5AY |
| PS-05 | Numrich, Computational Forces in the Linpack Benchmark | 2008 | 10.1016/j.jpdc.2008.02.008 | UMFDQ7P5 |
| PS-06 | Numrich, Dimensional Analysis Applied to a Parallel QR Algorithm | 2008 | 10.1007/978-3-540-68111-3_16 | X59BM33R |
| PS-07 | Karam and Saad, BuckinghamPy: A Python Software for Dimensional Analysis | 2021 | 10.1016/j.softx.2021.100851 | 8SN5SLM3 |
| PS-08 | Williams, LabDA: A Python GUI Application for Generating Scalings with Dimensional Analysis | 2025 | 10.1016/j.softx.2025.102322 | UVJNFIA6 |

Some files give the year of the journal issue instead (for example 2014 for PS-03 and 2009 for PS-04). The DOI identifies each study without ambiguity.

Where the data of each study is:

- The bibliographic record is in [report/zotero/primary-studies.csv](report/zotero/primary-studies.csv), by Zotero key.
- The quality scores are in [report/notebooks](report/notebooks), workbook `01B`, sheets `01A - RD Summary` and `01B - QF Score`. The summary, the analysis, the topics and the category of each study (rows `PS-01` to `PS-08`) are in sheets `02A`, `03A`, `03F` and `04B`.
- The text statistics and the topics are also in [report/voyant](report/voyant).

The repository does not contain the full texts of the studies.

## 5. How to repeat the review

1. **Search.** Run the five search strings of [protocol/process.md](protocol/process.md#4-search-strings) in the five archives for the period 2010 to 2026. Export the results. The exports of this review are in [data/raw](data/raw).
2. **Prepare and consolidate.** Convert the exports to RIS and import them into Zotero, one source at a time. See [data/profile.md](data/profile.md) for the files of each stage.
3. **Screen.** Apply the criteria IC-01 to IC-05 and EC-01 to EC-06 ([section 5](protocol/process.md#5-inclusion-and-exclusion-criteria)) in the 17 steps of [section 9](protocol/process.md#9-screening-steps-and-counts). The workbook `01A` holds the formulas and the counts (sheets `03B - Doc Filter` and `04 - SLR Filter Count`).
4. **Snowball and score.** Read the selected studies in full, add the studies found in their references, and rate each document on QF-01 to QF-06 ([section 8](protocol/process.md#8-quality-assessment)). Keep the documents with an average of at least 0.75. The workbook `01B` holds the scores.
5. **Analyse the text.** Load the 8 Primary Studies into Voyant. Use [report/voyant/data/complete_stopwords.txt](report/voyant/data/complete_stopwords.txt) as the stopword list, 5 topics and 10 terms per topic for the topic model, and the 5 most frequent terms plus the 10 custom terms listed in [report/voyant/md/voy_word_trends_custom.md](report/voyant/md/voy_word_trends_custom.md) for the trends. The settings and the stopword rule are in [section 10](protocol/process.md#10-text-analysis-settings).
6. **Rebuild the stopword lists (optional).** The script needs Python 3.12.

   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r report/voyant/scripts/requirements.txt
   python report/voyant/scripts/stopword-analitics.py
   ```

   On Linux or macOS, activate the environment with `source venv/bin/activate`. The script reads `corpus-tokens-data.xlsx` and `default_en_stopwords.txt` from [report/voyant/data](report/voyant/data) and writes the lists to the same folder.

## 6. Data version

| Item | Date |
|---|---|
| Search exports | 7 December 2026 |
| Screening and text analysis | completed in December 2026 |
| Repository content | matches the manuscript under review |

## 7. Licence

This repository is licensed under [CC BY 4.0](LICENSE). The bibliographic metadata and abstracts come from the archives and remain subject to their terms.

## 8. How to cite

The manuscript is under review. Citation details will be added when it is published.
