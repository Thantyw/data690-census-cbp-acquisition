# CBP Validation Record

This repository separates Census API acquisition from approved analytical snapshots and downstream reproducible visualization work.

## Approved Analytical Snapshots

The 2018 and 2023 state-level County Business Patterns (CBP) extracts in `data/validated/` were promoted from candidate outputs after the acquisition validation reports returned `PASS` and the cross-year structural review returned `PASS`.

Scope for both snapshots:

- Geography: state
- Selected FIPS: 10 (Delaware), 11 (District of Columbia), 24 (Maryland), 42 (Pennsylvania), 51 (Virginia)
- Industry: NAICS2017 code `00` (Total for all sectors)
- Legal form: `001`
- Employment size: `001`
- Core measures: `ESTAB`, `EMP`, `PAYQTR1`, `PAYANN`
- Retained disclosure/noise fields: `EMP_N`, `PAYQTR1_N`, `PAYANN_N`

## Acquisition Validation

Each source candidate passed checks for required columns, selected geography coverage, one row per selected state, state name/FIPS agreement, numeric conversion, nonnegative core measures, missing core measures, the first-quarter/annual payroll relationship, and retention of noise/disclosure fields.

The original acquisition metadata is preserved in `data/metadata/`. It records the source API endpoint, retrieval timestamp, requested variables, validation results, and confirms that the API key was not stored.

## Cross-Year Validation

The 2018–2023 comparison passed all structural checks recorded in:

- `results/validation/cbp_2018_2023_validation.csv`
- `results/validation/cbp_2018_2023_crossyear_report.json`

Both years use the same selected geography set, NAICS2017 code `00`, legal-form slice `001`, employment-size slice `001`, and core measures.

Payroll comparisons are **nominal unless an explicit inflation adjustment is performed**. Downstream visualizations must preserve that interpretation.

## Visualization Validation

Three reproducible CBP examples were developed from the validated analytical data.

### Bar Chart — 2023 Employment

The 2023 employment bar chart compares `EMP` across the five selected jurisdictions.

Python and R implementations use the same analytical values and were checked for cross-language equivalence.

Validation evidence is stored in:

- `results/validation/CBP_BarChart_2023_CrossLanguage_Report.json`
- `results/validation/CBP_BarChart_2023_CrossLanguage_Validation.csv`
- `results/validation/CBP_BarChart_2023_Python_R_Comparison.csv`

The CBP employment example does not present `EMP_N` as an ACS-style margin of error.

### Slope Diagram — 2018–2023 Annual Payroll

The slope diagram compares `PAYANN` between 2018 and 2023 for the five selected jurisdictions.

The final standardized Python and R implementations use the same underlying analytical values and preserve the interpretation of annual payroll as nominal dollars.

Final validation evidence is stored in:

- `results/validation/CBP_SlopeDiagram_2018_2023_Standardized_CrossLanguage_Report.json`
- `results/validation/CBP_SlopeDiagram_2018_2023_Standardized_CrossLanguage_Validation.csv`
- `results/validation/CBP_SlopeDiagram_2018_2023_Standardized_Python_R_Comparison.csv`
- `results/validation/CBP_SlopeDiagram_Standardization_Report.json`
- `results/validation/CBP_SlopeDiagram_Standardization_Validation.csv`

The comparison is descriptive. The payroll values are not adjusted for inflation.

### Table — 2023 Business Measures

The 2023 table presents `ESTAB`, `EMP`, `PAYQTR1`, and `PAYANN` for the five selected jurisdictions.

Python and R outputs were checked for analytical equivalence. Machine-readable outputs preserve the source payroll units, while the human-readable HTML presentation converts payroll to clearly labeled nominal billions of dollars.

Validation evidence is stored in:

- `results/validation/CBP_Table_2023_Validation.csv`
- `results/validation/CBP_Table_2023_Validation_Report.json`

The HTML output uses semantic table structure, including a caption and scoped headers, to support accessibility.

## Reproducibility Rule

Visualization scripts should use stable, validated inputs rather than making a new Census API request during normal reproduction.

The Census API acquisition process remains available in `data_acquisition/` for controlled refreshes and candidate generation. New API output should not silently overwrite approved analytical snapshots.

The reproducibility workflow is:

```text
Acquire → Validate → Review → Analyze → Visualize → Cross-validate → Publish
```

This separation allows acquisition logic to remain reusable while publication-oriented examples remain stable and reviewable.