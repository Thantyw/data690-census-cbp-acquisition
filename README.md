# DATA 690 Census County Business Patterns

This repository supports the DATA 690 Census Bureau capstone project by demonstrating a reproducible workflow for acquiring, validating, analyzing, and visualizing U.S. Census Bureau County Business Patterns (CBP) data.

The project extends earlier ACS-based visualization work to a second Census data program and demonstrates how validated Census data can move from API acquisition through exploratory analysis to reproducible Python and R visualization examples.

## Project Workflow

```text
Census CBP API
      ↓
Secure data acquisition
      ↓
Candidate/versioned data
      ↓
Schema, geography, and numeric validation
      ↓
Validated data
      ↓
Cross-year exploratory analysis
      ↓
Reproducible visualization examples
   ├── Bar Chart
   ├── Slope Diagram
   └── Table
      ↓
Python/R cross-language validation
      ↓
Publication-ready outputs
```

The acquisition workflow separates candidate data from validated data so that previously validated datasets are not unintentionally overwritten.

## Data Source

**U.S. Census Bureau — County Business Patterns (CBP)**

The current analysis uses selected state-level CBP data for:

- Delaware
- District of Columbia
- Maryland
- Pennsylvania
- Virginia

The reproducible examples use total-for-all-sectors observations and selected CBP measures, including:

- `ESTAB` — Number of establishments
- `EMP` — Number of employees
- `PAYQTR1` — First-quarter payroll
- `PAYANN` — Annual payroll

Payroll values are retained in their published source units in machine-readable data. Human-readable outputs may convert payroll to billions of nominal dollars when clearly labeled.

## Repository Structure

```text
data690-census-cbp-acquisition/
│
├── .github/
│   └── workflows/
│
├── analysis/
│   └── Cross-year exploratory analysis
│
├── data/
│   └── Stable inputs used by reproducible examples
│
├── data_acquisition/
│   └── Census API acquisition and validation utilities
│
├── results/
│   ├── charts/
│   │   └── Final Python and R chart outputs
│   ├── tables/
│   │   └── Accessible and machine-readable table outputs
│   └── validation/
│       └── EDA and cross-language validation evidence
│
├── visualization/
│   └── Reproducible Python and R implementations
│
├── BARCHART.md
├── SLOPEDIAGRAM.md
├── TABLE.md
├── VALIDATION.md
├── data_dictionary.csv
└── README.md
```

## Reproducible Visualization Examples

### Bar Chart — 2023 Employment

The bar chart compares 2023 employment across the five selected jurisdictions.

The Python and R implementations use the same validated CBP input data and are checked for analytical equivalence.

See `BARCHART.md` for implementation details.

### Slope Diagram — 2018–2023 Annual Payroll

The slope diagram compares annual payroll between 2018 and 2023 for the five selected jurisdictions.

Annual payroll is presented in **nominal dollars** and is not adjusted for inflation. The example is intended as a descriptive comparison rather than a measure of real payroll growth.

The final standardized Python and R implementations are supported by cross-language validation evidence.

See `SLOPEDIAGRAM.md` for implementation details.

### Table — 2023 Business Measures

The table provides exact values for:

- Establishments
- Employment
- First-quarter payroll
- Annual payroll

The HTML implementation uses semantic table structure, including captions and scoped headers, to support accessibility. Machine-readable CSV outputs preserve the original analytical values and payroll source units.

Python and R outputs were validated for analytical equivalence.

See `TABLE.md` for implementation details.

## Validation Approach

Validation occurs at multiple stages of the workflow.

### Acquisition and Data Validation

Candidate data are checked for items such as:

- expected schema;
- required CBP measures;
- expected geography coverage;
- valid numeric values;
- industry and scope consistency; and
- relevant disclosure/noise information.

Validated datasets are separated from candidate acquisition outputs.

### Cross-Year Validation

The 2018 and 2023 CBP datasets are checked for structural comparability before they are used for cross-year analysis.

The workflow verifies factors such as geography coverage, core measures, industry classification, legal-form scope, employment-size scope, and available disclosure information.

### Python/R Validation

Reproducible visualization implementations use common validated inputs.

Python and R analytical outputs are compared to verify that both implementations represent the same underlying Census values.

Validation evidence is stored in:

`results/validation/`

Additional information is available in `VALIDATION.md`.

## Reproducibility

The visualization scripts do not require a live Census API request during normal reproduction.

Instead, they use stable data inputs stored in the repository. This separates data acquisition from publication-oriented visualization code and helps prevent changes in an external API response from unexpectedly changing a published example.

The general workflow is:

```text
Acquire → Validate → Review → Analyze → Visualize → Cross-validate → Publish
```

## API Key Security

Census API credentials are not stored in source code, committed datasets, validation reports, or visualization outputs.

For acquisition workflows requiring an API key, use the `CENSUS_API_KEY` environment variable or the configured GitHub Actions repository secret.

Never commit an API key to the repository.

## Running the Visualization Examples

From the repository root, Python implementations can be run using commands such as:

```text
python visualization/BarChart.py
python visualization/SlopeDiagram.py
python visualization/Table.py
```

Corresponding R implementations can be run using:

```text
Rscript visualization/BarChart.R
Rscript visualization/SlopeDiagram.R
Rscript visualization/Table.R
```

The generated outputs are written to the appropriate `results/` directories.

## Documentation

Additional documentation is available in:

- `BARCHART.md` — 2023 employment bar chart
- `SLOPEDIAGRAM.md` — 2018–2023 annual payroll slope diagram
- `TABLE.md` — 2023 business measures table
- `VALIDATION.md` — data and reproducibility validation
- `data_dictionary.csv` — selected data definitions

## Project Context

This repository was developed as part of the University of Maryland Global Campus (UMGC) DATA 690 Analytics Capstone Census Bureau-sponsored project.

The broader project focuses on improving Census data visualization guidance through consistent documentation, reproducible R and Python examples, accessibility considerations, and evidence-based use of Census data.

The validated examples developed here are intended to support publication-oriented visualization guidance while keeping data acquisition, exploratory analysis, and validation evidence reproducible and reviewable.

## Source

U.S. Census Bureau, County Business Patterns (CBP).