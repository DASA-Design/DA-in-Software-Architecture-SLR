# Protocol

This document records the protocol of the systematic literature review (SLR) on Dimensional Analysis (DA) in software architecture and development. It lets a reader repeat the search, the screening and the analysis. The review follows the guidelines of Kitchenham and Charters (2007), Brereton et al. (2007), Petersen et al. (2008, 2015) and Kitchenham et al. (2010).

## Contents

1. [Process](#1-process)
2. [Research questions](#2-research-questions)
3. [Data sources and strategy](#3-data-sources-and-strategy)
4. [Search strings](#4-search-strings)
5. [Inclusion and exclusion criteria](#5-inclusion-and-exclusion-criteria)
6. [Data and metadata fields](#6-data-and-metadata-fields)
7. [Mapping schema](#7-mapping-schema)
8. [Quality assessment](#8-quality-assessment)
9. [Screening steps and counts](#9-screening-steps-and-counts)
10. [Text analysis settings](#10-text-analysis-settings)
11. [References](#11-references)

## 1. Process

The review has three stages (Plan, Execute and Report) in nine steps. The diagram follows BPMN 2.0. Each step carries the identifiers of its tasks (T), decision points (C), data objects (O) and data sources (DS), which are listed in the table below.

![SLR protocol process diagram](img/png/meth_slr_flow.png)

The vector version is [img/svg/meth_slr_flow.svg](img/svg/meth_slr_flow.svg).

The detailed version below shows every task, decision point and data object of the process. It writes the task identifiers with three digits (for example T-001), which correspond to T-01 and so on in the table.

![SLR protocol process diagram, detailed version](img/png/meth_slr_tasks.png)

The vector version is [img/svg/meth_slr_tasks.svg](img/svg/meth_slr_tasks.svg).

In the Plan stage we define the research questions, the search strategy, the search string and the criteria, and we check the quality of the protocol (T-01 to T-06). In the Execute stage we run the search, collect the documents, apply the criteria and extract the data (T-07 to T-11). In the Report stage we synthesise the data, expand the corpus by snowballing, map and classify the documents, summarise the findings and deliver the report (T-12 to T-19).

| ID | Type | Description |
|---|---|---|
| T-01 | Task | To define research questions from the preliminary search string. |
| T-02 | Task | To specify the search strategy, namely sources, period and document types. |
| T-03 | Task | To create the search string with PICO. |
| T-04 | Task | To define the inclusion and exclusion criteria. |
| T-05 | Task | To review protocol quality with control instruments. |
| T-06 | Task | To update the protocol if necessary. |
| T-07 | Task | To use the search string in the academic databases. |
| T-08 | Task | To collect documents and metadata from the results. |
| T-09 | Task | To apply the inclusion and exclusion criteria to the documents. |
| T-10 | Task | To extract data and metadata from the documents. |
| T-11 | Task | To update the search string and strategy if necessary. |
| T-12 | Task | To synthesise document data, from methods to future work. |
| T-13 | Task | To perform reference snowballing to expand the corpus. |
| T-14 | Task | To create the category map from document content. |
| T-15 | Task | To classify documents with the category map. |
| T-16 | Task | To summarise findings, namely contributions, trends and gaps. |
| T-17 | Task | To review report quality with control instruments. |
| T-18 | Task | To update the report if necessary. |
| T-19 | Task | To deliver the final report with diagrams and findings. |
| C-01 | Decision | Decides whether the protocol meets quality controls. If not, T-06. |
| C-02 | Decision | Decides whether documents meet all selection criteria. If not, T-11. |
| C-03 | Decision | Decides whether the report meets quality standards. If not, T-18. |
| O-01 | Data object | Record of the research questions. |
| O-02 | Data object | Record of the data sources and search strategy. |
| O-03 | Data object | Artifact with the search string. |
| O-04 | Data object | Artifact with the inclusion and exclusion criteria. |
| O-05 | Data object | Artifact with the approved protocol. |
| O-06 | Data object | Record of the documents found by the search. |
| O-07 | Data object | Record of the Primary Studies. |
| O-08 | Data object | Record of tabulated data and statistics. |
| O-09 | Data object | Artifact with the classification mapping scheme. |
| O-10 | Data object | Artifact with the systematic map of data and metadata. |
| O-11 | Data object | Record of insights, namely contributions, gaps and challenges. |
| O-12 | Data object | Artifact with the final SLR report. |
| DS-01 | Data source | Provides documents from the five scientific archives. |
| DS-02 | Data source | Provides reference management with Zotero. |
| DS-03 | Data source | Provides text analysis with Voyant. |

## 2. Research questions

| ID | Question |
|---|---|
| RQ-01 | What are the current applications of Dimensional Analysis in modern software development or architecture? |
| RQ-02 | How do engineers use Dimensional Analysis in software development or architecture? |
| RQ-03 | What are the software tools associated with Dimensional Analysis? |

## 3. Data sources and strategy

We searched five academic archives in December 2026 for studies published from 2010 to 2026. The raw exports are in [../data/raw](../data/raw). The table gives the number of records each archive reported for the query and the number with full text available. The raw exports hold fewer records than the first count (see the [data profile](../data/profile.md#3-records-per-archive-and-stage)).

| ID | Archive | Records found | Full text available |
|---|---|---|---|
| DS-01 | ACM Digital Library | 5546 | 1574 |
| DS-01 | ASME Digital Collection | 1003 | 484 |
| DS-01 | IEEE Xplore | 482 | 22 |
| DS-01 | Science Direct | 676 | 643 |
| DS-01 | Springer Nature/Link | 931 | 931 |
| | **Total** | **8638** | **3654** |

We drafted the query from the research questions and refined it with the Population, Intervention, Comparison and Outcomes (PICO) strategy. The final query uses only Population and Intervention terms, because adding Comparison and Outcome terms is known to lose relevant studies (Frandsen et al., 2020).

| Element | Description |
|---|---|
| Population | Studies (2010-2026) on Dimensional Analysis in software architecture or development. |
| Intervention | Use of DA techniques (Pi-Theorem, dimensionless numbers, dimensional matrices) to model, design or evaluate software architecture or development, aligned with our research questions. |
| Comparison | Traditional software architecture modelling approaches (for example scenario-based analysis with ATAM, or UML-based design) that do not apply DA, as the default methodological baseline. |
| Outcomes | Identify the current state and trends of DA in software architecture or development. |

## 4. Search strings

Preliminary searches returned two kinds of false positives. The first kind uses the query terms in another sense, such as dimensional analysis as the mining of feature combinations in server logs, multi-dimensional analysis of data warehouses, or Buckingham as the surname of an unrelated person. The second kind describes classical dimensional models of physical systems, such as head losses in irrigation connectors or slag formation in steelmaking, where software is at most a supporting toolkit.

Each string joins with `AND` the method terms (`dimensional analysis`, `pi theorem`, `buckingham`) and the terms that set a software development or architecture context. The strings use `computer performance` instead of `performance`, which also describes physical systems. The expression is joined with `OR`, so it is not a requirement. Screening removes the false positives that still satisfy the strings.

| Archive | Search string |
|---|---|
| ACM Digital Library | `("dimensional analysis" OR "pi-theorem" OR "pi theorem" OR "buckingham") AND (software OR "computer performance" OR "computing" OR "computer science") AND (architecture OR develop* OR modeling OR analysis OR evaluation)` |
| ASME Digital Collection | `("dimensional analysis" OR "pi-theorem" OR "pi theorem" OR buckingham) AND (software OR "computer performance" OR computing)` |
| IEEE Xplore | `("dimensional analysis" OR "pi-theorem" OR "pi theorem" OR buckingham) AND (software OR architecture OR "computer performance" OR computing)` |
| Science Direct | `("dimensional analysis" OR "pi theorem" OR buckingham) AND ("computer performance" OR "software architecture" OR "software engineering" OR "software development" OR "engineering software")` |
| Springer Nature/Link | `("dimensional analysis" OR "pi theorem" OR buckingham) AND ("computer performance" OR "software architecture" OR "software engineering" OR "software modeling" OR "software development")` |

## 5. Inclusion and exclusion criteria

A record must meet every inclusion criterion and no exclusion criterion. Its title and its abstract must both name the topic, so that DA is a subject of the study and not a passing mention. The term `scaling` counts in titles only, because abstracts use it in many unrelated senses. IC-01 applies to the database search. Studies found by snowballing may predate 2010.

| ID | Type | Criterion | Description |
|---|---|---|---|
| IC-01 | Inclusion | Date Relevance | The document was published from 2010 to 2026 (database search only). |
| IC-02 | Inclusion | Text Availability | The document has full text available in one of the academic sources. |
| IC-03 | Inclusion | Document Type | The document is an article, journal article, conference paper or review. |
| IC-04 | Inclusion | Title Keywords | The document title names one of `dimensional analysis`, `pi theorem`, `pi-theorem`, `buckingham`, `self-similar` or `scaling`. |
| IC-05 | Inclusion | Abstract Keywords | The document abstract names one of the title terms, except `scaling`. |
| EC-01 | Exclusion | No Title | The document has no title. |
| EC-02 | Exclusion | No Authors | The document lists no authors. |
| EC-03 | Exclusion | No DOI | The document has no Digital Object Identifier, as is common for programmes and cover pages. |
| EC-04 | Exclusion | No Abstract | The document has no abstract. |
| EC-05 | Exclusion | Is Book | The document is a book or a book part (for example a chapter or a section). |
| EC-06 | Exclusion | Not Readable | The document is written in a language other than English or Spanish. |

## 6. Data and metadata fields

| ID | Type | Feature | Description |
|---|---|---|---|
| SD-01 | Data | Title | Given document title. |
| SD-02 | Data | Abstract | Reported document summary. |
| SD-03 | Data | Keywords | Keywords or labels from the academic source. |
| SD-04 | Data | Author | Listed contributors and collaborators. |
| SD-05 | Data | Methodology | Reported research methods. |
| SD-06 | Data | Tools | Used software or technologies. |
| SD-07 | Data | Results | Main findings and contributions. |
| SD-08 | Data | Limitations | Discussed limitations and challenges. |
| SD-09 | Data | Future Directions | Proposed future work. |
| SD-10 | Data | References | Cited works details and count. |
| SMD-01 | Metadata | Source | Academic database name. |
| SMD-02 | Metadata | Venue | Publication title. |
| SMD-03 | Metadata | Date Added | Date added to the database. |
| SMD-04 | Metadata | Year | Publication year. |
| SMD-05 | Metadata | DOI | Digital Object Identifier. |
| SMD-06 | Metadata | Type | Document type. |

## 7. Mapping schema

We created the categories from a Voyant word cloud analysis and from the study types (SMD-06).

| ID | Name | Description |
|---|---|---|
| CAT-01 | Subjects | The main topics, concepts or issues (for example software metrics, performance) addressed in the documents. |
| CAT-02 | Methods | The techniques or approaches used (for example case study, simulation) in the research. |
| CAT-03 | Tools | The instruments, artifacts, software or models applied (for example MATLAB, custom scripts) in the study. |
| CAT-04 | Outcomes | The results, findings or conclusions (for example improved accuracy, limitations) found. |

## 8. Quality assessment

We evaluated each study against six Quality Features. A feature is rated YES (1.0), PARTIAL (0.5) or NO (0.0). We accepted as a Primary Study each document with an average score of at least 0.75. We also used Voyant to check semantic cohesion, that is, whether the studies apply DA to software and computing and not only use software to solve dimensional problems.

| ID | Feature | Question | Scale |
|---|---|---|---|
| QF-01 | Key Sources | Does the document reference indexed sources on Dimensional Analysis? | Y/N |
| QF-02 | Centrality | Is Dimensional Analysis central to the document? | Y/N/P |
| QF-03 | Research Goals | Does it state a goal, research question or modelling goal on Dimensional Analysis? | Y/N/P |
| QF-04 | Methodology | Does it describe or apply identifiable steps, rules or computational procedures related to Dimensional Analysis? | Y/N/P |
| QF-05 | Evidence | Does it provide quantitative evidence, simulation results or empirical validation to support the application of Dimensional Analysis? | Y/N/P |
| QF-06 | Limitations | Does it discuss challenges of applying Dimensional Analysis in the research context? | Y/N/P |

The scores of the 10 documents that reached this step are in sheet `01B - QF Score` of [../report/notebooks](../report/notebooks).

## 9. Screening steps and counts

Each step filters only the records that the previous step kept. The count is the number of records that remain after the step. The workbook `01A` holds the counts (sheet `04 - SLR Filter Count`) and the per-record decisions (sheet `03B - Doc Filter`).

| Step | Criteria | Action | Count | Difference |
|---|---|---|---|---|
| FLT-01 | Query | Retrieve the documents that match the query in each source. | 8638 | |
| FLT-02, FLT-03 | IC-02 | Include documents with full text available. | 3654 | -4984 |
| FLT-04 | IC-01, EC-06 | Include documents published from 2010 to 2026 in English or Spanish. | 3453 | -201 |
| FLT-05 | EC-01 | Exclude documents without a title. | 3449 | -4 |
| FLT-06 | EC-02 | Exclude documents without authors. | 3118 | -331 |
| FLT-07 | EC-03 | Exclude documents without a DOI. | 2881 | -237 |
| FLT-08 | EC-04 | Exclude documents without an abstract. | 2807 | -74 |
| FLT-09 | SD-01, SD-04, SMD-02, SMD-05 | Exclude duplicate documents. | 2783 | -24 |
| FLT-10, FLT-11 | EC-05, IC-03 | Exclude books and book parts and include research document types. | 2491 | -292 |
| FLT-12 | IC-04 | Include documents that name a topic term in the title. | 55 | -2436 |
| FLT-13 | IC-05 | Include documents that also name a topic term in the abstract. | 21 | -34 |
| FLT-14 | SD-01 to SD-03 | Exclude documents that belong to another field. | 11 | -10 |
| FLT-15 | SD-01 to SMD-06 | Include documents that apply DA to software or computing. | 5 | -6 |
| FLT-16 | SD-10 | Add documents found through the references (snowballing). | 10 | +5 |
| FLT-17 | QF-01 to QF-06 | Include documents with a quality score of at least 0.75. | 8 | -2 |

The 8 documents that remain are the Primary Studies, PS-01 to PS-08.

## 10. Text analysis settings

We loaded the 8 Primary Studies into Voyant (70,335 words in total). We extended the Voyant English stopword list with corpus-specific terms.

- A term is removed as high frequency when it occurs at least 150 times, appears in at least 4 of the 8 documents and has a relative peakedness of 0 or less.
- A term is removed as low frequency when it occurs 1 to 3 times.
- We tagged further terms by hand and kept the terms that name the subject of the corpus.

The script [../report/voyant/scripts/stopword-analitics.py](../report/voyant/scripts/stopword-analitics.py) builds the lists. The lists and the Voyant exports are in [../report/voyant/data](../report/voyant/data).

## 11. References

Brereton, P., Kitchenham, B. A., Budgen, D., Turner, M., & Khalil, M. (2007). Lessons from applying the systematic literature review process within the software engineering domain. *Journal of Systems and Software, 80*(4), 571–583. https://doi.org/10.1016/j.jss.2006.07.009

Frandsen, T. F., Bruun Nielsen, M. F., Lindhardt, C. L., & Eriksen, M. B. (2020). Using the full PICO model as a search tool for systematic reviews resulted in lower recall for some PICO elements. *Journal of Clinical Epidemiology, 127*, 69–75. https://doi.org/10.1016/j.jclinepi.2020.07.005

Kitchenham, B., & Charters, S. (2007). *Guidelines for performing systematic literature reviews in software engineering* [Joint report]. Keele University and Durham University.

Kitchenham, B., Pretorius, R., Budgen, D., Brereton, O. P., Turner, M., Niazi, M., & Linkman, S. (2010). Systematic literature reviews in software engineering – A tertiary study. *Information and Software Technology, 52*(8), 792–805. https://doi.org/10.1016/j.infsof.2010.03.006

Petersen, K., Feldt, R., Mujtaba, S., & Mattsson, M. (2008). Systematic mapping studies in software engineering. In *Proceedings of the 12th International Conference on Evaluation and Assessment in Software Engineering* (EASE'08) (pp. 68–77). BCS Learning & Development. https://doi.org/10.14236/ewic/EASE2008.8

Petersen, K., Vakkalanka, S., & Kuzniarz, L. (2015). Guidelines for conducting systematic mapping studies in software engineering: An update. *Information and Software Technology, 64*, 1–18. https://doi.org/10.1016/j.infsof.2015.03.007
