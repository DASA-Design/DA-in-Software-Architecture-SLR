# Topic Analysis Across Primary Studies

## Topic Definitions and Document Distribution

### Topic Composition

| Topic | Key Terms | Focus Area | Suggested Label |
| --- | --- | --- | --- |
| TOP-01 | units, parameters, machines, processor, processors, matrix, latency, numrich, power, point | **Processor Models & Parameters** | PROCMOD - Processor Models & Machine Parameters |
| TOP-02 | computational, forces, parallel, formula, unit, algorithm, hardware, relationship, self, performance | **Computational Forces & Performance** | COMPFOR - Computational Forces & Performance |
| TOP-03 | surface, force, efficiency, machine, software, dimensional, table, values, large, quantity | **Efficiency Surfaces & Visualisation** | SURFVIS - Efficiency Surfaces & Result Visualisation |
| TOP-04 | variables, dimensionless, repeating, data, groups, physical, used, using, variable, function | **Dimensionless Variables & Groups** | DIMVAR - Dimensionless Variables & Repeating Groups |
| TOP-05 | dimensional, dimensions, terms, set, pi, example, similarity, fundamental, problems, quantities | **Dimensional Theory & Foundations** | DIMTHEO - Dimensional Theory & Mathematical Foundations |

### Topic Distribution by Document (%)

| ID | Title | Voyant Name | TOP-01 PROCMOD | TOP-02 COMPFOR | TOP-03 SURFVIS | TOP-04 DIMVAR | TOP-05 DIMTHEO | Primary Focus |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| PS-01 | Implementation of Buckingham's Pi theorem using Python | Implementation of Buckingham's Pi theorem using Python | 3.81 | 4.10 | 7.14 | **47.24** | 37.71 | Dimensional Analysis Python tool |
| PS-02 | Self-similarity of parallel machines | Self-similarity of parallel machines | **39.14** | 30.95 | 14.38 | 6.29 | 9.24 | Computational & Processor Analysis between clusters |
| PS-03 | Computer performance analysis and the Pi Theorem | PS-03 - Numrich - 2014 - Computer performance analysis and the Pi Theorem | 25.24 | 27.52 | 10.19 | 6.67 | **30.38** | Dimensional Analysis & Computational performance/efficiency |
| PS-04 | Computational forces in the SAGE benchmark | PS-04 - Numrich - 2009 - Computational forces in the SAGE benchmark | **39.14** | 26.38 | 24.38 | 2.10 | 8.00 | Processor Models & Forces in SAGE benchmark |
| PS-05 | Computational forces in the Linpack benchmark | doi:10.1016/j.jpdc.2008.02.008 | 13.90 | **47.05** | 32.48 | 1.90 | 4.67 | Analysis & Forces in Linpack benchmark |
| PS-06 | Dimensional Analysis Applied to a Parallel QR Algorithm | Title | 18.38 | 31.90 | **42.29** | 2.57 | 4.86 | Efficiency surfaces and visualisation of machines in a parallel QR algorithm |
| PS-07 | BuckinghamPy: A Python software for dimensional analysis | PS-07 - Karam and Saad - 2021 - BuckinghamPy A Python software for dimensional an | 12.86 | 2.19 | 6.48 | **54.29** | 24.19 | Dimensionless variables and repeating groups in BuckinghamPy |
| PS-08 | LabDA: A Python GUI application for generating scalings with dimensional analysis | LabDA: A Python GUI application for generating scalings with dimensional analysis | 5.62 | 2.00 | 14.00 | **49.33** | 29.05 | Dimensionless variables and scalings in a Python GUI |

## Key Observations

1. **Topic Distribution Patterns**
   - TOP-01 (PROCMOD) peaks in PS-02 (39.14%)
   - TOP-02 (COMPFOR) peaks in PS-05 (47.05%)
   - TOP-03 (SURFVIS) peaks in PS-06 (42.29%)
   - TOP-04 (DIMVAR) peaks in PS-07 (54.29%)
   - TOP-05 (DIMTHEO) peaks in PS-01 (37.71%)

2. **Document Focus**
   - **PS-01**. DIMVAR (47.24%) and DIMTHEO (37.71%)
   - **PS-02**. PROCMOD (39.14%) and COMPFOR (30.95%)
   - **PS-03**. DIMTHEO (30.38%) and COMPFOR (27.52%)
   - **PS-04**. PROCMOD (39.14%) and COMPFOR (26.38%)
   - **PS-05**. COMPFOR (47.05%) and SURFVIS (32.48%)
   - **PS-06**. SURFVIS (42.29%) and COMPFOR (31.90%)
   - **PS-07**. DIMVAR (54.29%) and DIMTHEO (24.19%)
   - **PS-08**. DIMVAR (49.33%) and DIMTHEO (29.05%)

3. **Cross-cutting Themes**
   - DIMVAR and DIMTHEO together carry the three Python tools (PS-01, PS-07, PS-08).
   - PROCMOD and COMPFOR carry the Numrich studies on parallel machines and benchmarks (PS-02, PS-03, PS-04, PS-05).
   - SURFVIS is strongest in PS-06 and PS-05, the studies built around efficiency surfaces.

*Note: Values in the distribution table are percentages. Bold numbers indicate the dominant topic for each document. Topic labels are our own reading of each topic's key terms.*
