# CBP 2023 Table

## Analytical question
How do establishments, employment, first-quarter payroll, and annual payroll compare across Delaware, the District of Columbia, Maryland, Pennsylvania, and Virginia in the 2023 County Business Patterns data?

## Scope
- U.S. Census Bureau County Business Patterns (CBP), 2023
- NAICS2017 `00` — Total for all sectors
- LFO `001`
- EMPSZES `001`
- Measures: `ESTAB`, `EMP`, `PAYQTR1`, `PAYANN`

## Presentation and accessibility
The accessible HTML table provides exact lookup values with a caption, scoped column/row headers, text labels, and right-aligned numeric values. Payroll is displayed in nominal billions for readability. The machine-readable CSV preserves the published source units ($1,000). No information is encoded by color alone.

## Reproducibility
Python and R read the same stable snapshot and produce CSV and HTML outputs. Neither visualization implementation calls the Census API.

## Source
U.S. Census Bureau, County Business Patterns (CBP), 2023.
