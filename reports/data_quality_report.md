# Students' Exam Scores - Data Discovery Report

## Dataset overview

- Records: 1000
- Columns: 4
- Fields: gender, math score, reading score, writing score
- Source notebook: `Data_discovery.ipynb`
- Source data: `Students_exams_error.csv` (preserved; no rows were cleaned or removed)

## Notebook extraction

The notebook loads the CSV, displays the data, inspects the DataFrame structure,
and checks missing values. Its first five records are:

```csv
gender,math score,reading score,writing score
female,72,72.0,74.0
,69,90.0,88.0
female,90,95.0,93.0
male,47,,44.0
male,abc,,75.0
```

In the notebook's pandas import, `gender` and `math score` are `object` columns;
`reading score` and `writing score` are numeric columns. The notebook reports
2 missing gender values, 0 pandas-null math scores, 3 missing reading scores,
and 3 missing writing scores.

## Missing values

Blank cells counted directly from the source CSV:

| Column | Missing |
| --- | ---: |
| gender | 2 |
| math score | 0 |
| reading score | 3 |
| writing score | 3 |

Gender values:

| Value | Rows |
| --- | ---: |
| female | 517 |
| male | 481 |
| <blank> | 2 |

## Score validation

Scores are checked for numeric values and the expected 0-100 range. Blank cells,
non-numeric text, and numeric values outside that range are reported separately.

| Score column | Missing | Non-numeric | Outside 0-100 |
| --- | ---: | ---: | ---: |
| math score | 0 | 2 | 0 |
| reading score | 3 | 0 | 0 |
| writing score | 3 | 0 | 2 |

| CSV line | Column | Issue | Value |
| ---: | --- | --- | --- |
| 6 | math score | Non-numeric score | abc |
| 10 | math score | Non-numeric score | delete |
| 7 | writing score | Outside 0-100 range | 500 |
| 14 | writing score | Outside 0-100 range | 400 |

CSV line numbers include the header row. The original source data is retained in
the exported CSV; this report flags issues but does not silently alter them.

## Generated files

- `outputs/discovered_students_exams.csv` - full source dataset exported by the script.
- `reports/data_quality_report.md` - this report.
