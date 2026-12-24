# Insights

This file consolidates the 12 insights of the systematic literature review on Dimensional Analysis (DA) in software architecture and development. Each insight draws on the analysis of the 8 Primary Studies (PS-01 to PS-08) and on the discussion of the findings. They hold within the limits of our search.

The last column lists the research questions that each insight helps to answer. The questions are in [../protocol/process.md](../protocol/process.md#2-research-questions).

| ID | Theme | Description | Related to |
|---|---|---|---|
| I-01 | Theoretical Foundation | Görtler's work provides robust DA foundations for software, untapped outside performance modelling. | RQ-01, RQ-02 |
| I-02 | Missing Dimensional Adaptation | No Primary Study defines dimensions or units for software quantities beyond those of computing performance. | RQ-02 |
| I-03 | No Design Method | No Primary Study uses DA within a software design method. | RQ-01, RQ-02 |
| I-04 | Architecture Artifacts Untouched | None of the 8 Primary Studies relates DA to architecture artifacts such as UML, C4 or Quality Scenarios. | RQ-01, RQ-02 |
| I-05 | Historical Progression | DA evolved from Hockney's empirical surfaces to Numrich's rigorous modelling. | RQ-01, RQ-02 |
| I-06 | Narrow Scope | DA applications stay confined to computing performance. No study addresses software architecture, quality attribute trade-offs or design decisions. | RQ-01, RQ-02 |
| I-07 | Numrich's Contributions | Numrich introduced the concepts of `computational forces`, `efficiency surfaces` and `dimensionless ratios`. | RQ-02 |
| I-08 | Criticism and Limitations | Numrich's approach is criticised for being too abstract. | RQ-02 |
| I-09 | Application Patterns | Consistent patterns, namely to simplify relationships, enable comparison, reveal scaling and find invariants. | RQ-02 |
| I-10 | Disconnected Models | No Primary Study links DA with queueing, Average Memory Access Time (AMAT) or Markov models of software. | RQ-02 |
| I-11 | Gap in Tooling | There are no specialised DA tools or guidelines for software architecture and development. | RQ-03 |
| I-12 | Empirical Validation | Empirical studies are needed to confirm DA in real-world scenarios. | RQ-01, RQ-02, RQ-03 |

## Where the evidence is

| Folder | What it holds |
|---|---|
| [notebooks/](notebooks) | The screening workbook `01A` (17 steps, 8638 records to 8 Primary Studies) and the Primary Studies workbook `01B` (quality scores, summaries, Voyant statistics and category map). |
| [zotero/](zotero) | The bibliographic export of the 8 Primary Studies as CSV and RIS, and the Zotero report. |
| [voyant/data/](voyant/data) | The Voyant exports, the stopword lists and the corpus workbook that the script [voyant/scripts/stopword-analitics.py](voyant/scripts/stopword-analitics.py) reads. |
| [voyant/md/](voyant/md) | The Voyant results as notes (below). |
| [voyant/img/](voyant/img) | The Voyant figures, in `png/` and `svg/` with the same names (below). |

Note on years. The Voyant document names show the year of the journal issue for two studies (PS-03 is 2014 and PS-04 is 2009), and the Zotero export does the same for PS-04 (2009). The README and the paper give 2010 and 2008. The DOI identifies each study.

### Voyant notes

| File | Content |
|---|---|
| [voy_documents_table.md](voyant/md/voy_documents_table.md) | Statistics of each Primary Study (tokens, unique forms, readability). |
| [voy_documents_summary.md](voyant/md/voy_documents_summary.md) | Overview of the corpus and its documents. |
| [voy_summary_table.md](voyant/md/voy_summary_table.md) | Corpus summary analysis. |
| [voy_topics_digest.md](voyant/md/voy_topics_digest.md) | The 5 topics and their distribution across the Primary Studies. |
| [voy_word_trends_default.md](voyant/md/voy_word_trends_default.md) | Relative frequency of the 5 most frequent terms. |
| [voy_word_trends_custom.md](voyant/md/voy_word_trends_custom.md) | Relative frequency of the 10 custom terms. |
| [voy_docs_classification.md](voyant/md/voy_docs_classification.md) | Classification of the Primary Studies by mapping category (CAT-01 to CAT-04). |

### Voyant figures

| File | Content |
|---|---|
| `voy_top50_words` | The 50 most frequent terms of the corpus. |
| `voy_term_links_1`, `voy_term_links_2` | Links between the most frequent terms and the words around them (two views). |
| `voy_topics_map` | Topic weights per Primary Study. |
| `voy_topics_diagnostics` | The Voyant Topics tool with the 5 topics and their share of each document. |
| `voy_cats_count` | Number of Primary Studies in each mapping category. |
| `voy_ps_analytics` | Text statistics of each Primary Study. |
| `voy_trends_top5` | Relative frequency of the 5 most frequent terms. |
| `voy_trends_custom10` | Relative frequency of the 10 custom terms. |
| `voy_word_trends_custom` | The Voyant trends view of the custom terms. |
