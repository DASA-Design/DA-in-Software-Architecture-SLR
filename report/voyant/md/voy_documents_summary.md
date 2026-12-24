# Corpus Documents and Summary Analysis

## Overview Statistics

- **Total Documents**: 8
- **Total Words**: 70,335
- **Total Types (sum per document)**: 15,255
- **Unique word forms in the corpus**: 8,583
- **Average Ratio**: 0.239
- **Average Words/Sentence**: 26.53

## Document Statistics

| ID | Title | Voyant Name | Words | Types | Ratio | Words/Sentence | Readability Index | Comment |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| PS-01 | Implementation of Buckingham's Pi theorem using Python | Implementation of Buckingham's Pi theorem using Python | 5757 | 1341 | 0.233 | 25.36 | 23.052 | Python implementation of the Pi theorem, with the highest readability of the eight (python, repeating, dumka) |
| PS-02 | Self-similarity of parallel machines | Self-similarity of parallel machines | 11553 | 2279 | 0.197 | 21.72 | 12.037 | Cache and node behaviour of parallel machines, with the shortest sentences of the eight (cache, mixing, node) |
| PS-03 | Computer performance analysis and the Pi Theorem | PS-03 - Numrich - 2014 - Computer performance analysis and the Pi Theorem | 21530 | 4026 | 0.187 | 26.95 | 15.288 | Cache performance analysis, the longest document and the lowest vocabulary density (cache, byte, false) |
| PS-04 | Computational forces in the SAGE benchmark | PS-04 - Numrich - 2009 - Computational forces in the SAGE benchmark | 9348 | 2106 | 0.225 | 26.41 | 12.651 | Computational forces on a benchmark, the third longest document with low readability (efficiency, processor, latency) |
| PS-05 | Computational forces in the Linpack benchmark | doi:10.1016/j.jpdc.2008.02.008 | 9207 | 1741 | 0.189 | 24.95 | 11.139 | Computational forces in the Linpack benchmark, with the lowest readability and the second lowest vocabulary density (hardware, forces, box) |
| PS-06 | Dimensional Analysis Applied to a Parallel QR Algorithm | Title | 3246 | 1020 | 0.314 | 29.24 | 14.256 | Parallel QR algorithm, the shortest document and the highest vocabulary density (true, false, word) |
| PS-07 | BuckinghamPy: A Python software for dimensional analysis | PS-07 - Karam and Saad - 2021 - BuckinghamPy A Python software for dimensional an | 5298 | 1511 | 0.285 | 28.33 | 19.227 | BuckinghamPy software tool, with high vocabulary density and long sentences (buckinghampy, groups, repeating) |
| PS-08 | LabDA: A Python GUI application for generating scalings with dimensional analysis | LabDA: A Python GUI application for generating scalings with dimensional analysis | 4396 | 1231 | 0.280 | 29.31 | 21.756 | Python GUI tool for scalings, with the longest sentences and the second highest readability (gui, scalings, file) |

## Column Descriptions

- **ID**: Primary Study identifier (PS-XX format)
- **Title**: Standardised document title
- **Voyant Name**: Name Voyant Tools gives the document, taken from the PDF metadata
- **Words**: Total number of words in the document
- **Types**: Number of unique word types (vocabulary size)
- **Ratio**: Type-to-token ratio (vocabulary diversity)
- **Words/Sentence**: Average number of words per sentence
- **Readability Index**: Measure of text complexity
- **Comment**: Particular feature, comparison to the rest and top words of the document

## Corpus-wide Analysis

### Most Frequent Words

- dimensional (217)
- efficiency (182)
- machines (167)
- parallel (164)
- machine (162)

### Distinctive Words by Document

- **PS-01**: repeating (36), python (34), dumka (17), bupi (14), nrv (11)
- **PS-02**: cache (40), mixing (27), node (25), sgi (20), m.a (17)
- **PS-03**: cache (93), byte (61), false (39), misses (21), miss (19)
- **PS-04**: efficiency (47), processor (37), latency (34), cells (18), es45 (12)
- **PS-05**: hardware (58), forces (49), box (29), red (26), csg (17)
- **PS-06**: true (31), false (20), word (13), henry (10), 0.00000 (8)
- **PS-07**: buckinghampy (32), groups (29), repeating (23), buckinghampi (13), 00129 (13)
- **PS-08**: 00288 (49), gui (14), scalings (10), file (9), droplet (9)

The longest document (PS-03) is 6.6x longer than the shortest (PS-06).
Numeric tokens (`00288`, `00129`, `0.00000`) are extraction artefacts.
