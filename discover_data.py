from pathlib import Path

import pandas as pd


SCORE_COLUMNS = ("math score", "reading score", "writing score")


def discover_dataframe(
    input_csv: str,
    output_csv: str,
    report_path: str = "reports/data_quality_report.md",
) -> None:
    df = pd.read_csv(input_csv)
    raw_df = pd.read_csv(input_csv, dtype=str, keep_default_na=False)

    print("=== First 5 Rows (df.head()) ===")
    print(df.head().to_string())

    print("\n=== Shape & Columns ===")
    print(f"Rows: {len(df)} | Columns: {list(df.columns)}")

    print("\n=== DataFrame Info (df.info()) ===")
    df.info()

    print("\n=== Missing Values Count (df.isnull().sum()) ===")
    print(df.isnull().sum().to_string())

    missing_counts = raw_df.apply(lambda column: column.str.strip().eq("").sum())
    score_checks = []
    issue_details = []

    for column in SCORE_COLUMNS:
        values = raw_df[column].str.strip()
        missing = values.eq("")
        numeric_values = pd.to_numeric(values.mask(missing), errors="coerce")
        non_numeric = ~missing & numeric_values.isna()
        out_of_range = numeric_values.notna() & ~numeric_values.between(0, 100)

        score_checks.append(
            (column, int(missing.sum()), int(non_numeric.sum()), int(out_of_range.sum()))
        )
        for index in raw_df.index[non_numeric]:
            issue_details.append(
                (int(index) + 2, column, "Non-numeric score", raw_df.at[index, column])
            )
        for index in raw_df.index[out_of_range]:
            issue_details.append(
                (int(index) + 2, column, "Outside 0-100 range", raw_df.at[index, column])
            )

    output_file = Path(output_csv)
    report_file = Path(report_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    report_file.parent.mkdir(parents=True, exist_ok=True)
    raw_df.to_csv(output_file, index=False, encoding="utf-8")

    missing_table = "\n".join(
        f"| {column} | {int(count)} |" for column, count in missing_counts.items()
    )
    score_table = "\n".join(
        f"| {column} | {missing} | {non_numeric} | {out_of_range} |"
        for column, missing, non_numeric, out_of_range in score_checks
    )
    issue_table = "\n".join(
        f"| {line} | {column} | {issue} | {value} |"
        for line, column, issue, value in issue_details
    )
    if not issue_table:
        issue_table = "| - | - | No score issues found | - |"

    gender_counts = raw_df["gender"].str.strip().replace("", "<blank>").value_counts()
    gender_table = "\n".join(
        f"| {gender} | {int(count)} |" for gender, count in gender_counts.items()
    )
    report = f"""# Students' Exam Scores - Data Discovery Report

## Dataset overview

- Records: {len(raw_df)}
- Columns: {len(raw_df.columns)}
- Fields: {", ".join(raw_df.columns)}
- Source notebook: `Data_discovery.ipynb`
- Source data: `{Path(input_csv).name}` (preserved; no rows were cleaned or removed)

## Notebook extraction

The notebook loads the CSV, displays the data, inspects the DataFrame structure,
and checks missing values. Its first five records are:

```csv
{df.head().to_csv(index=False).replace("\r\n", "\n").rstrip()}
```

In the notebook's pandas import, `gender` and `math score` are `object` columns;
`reading score` and `writing score` are numeric columns. The notebook reports
2 missing gender values, 0 pandas-null math scores, 3 missing reading scores,
and 3 missing writing scores.

## Missing values

Blank cells counted directly from the source CSV:

| Column | Missing |
| --- | ---: |
{missing_table}

Gender values:

| Value | Rows |
| --- | ---: |
{gender_table}

## Score validation

Scores are checked for numeric values and the expected 0-100 range. Blank cells,
non-numeric text, and numeric values outside that range are reported separately.

| Score column | Missing | Non-numeric | Outside 0-100 |
| --- | ---: | ---: | ---: |
{score_table}

| CSV line | Column | Issue | Value |
| ---: | --- | --- | --- |
{issue_table}

CSV line numbers include the header row. The original source data is retained in
the exported CSV; this report flags issues but does not silently alter them.

## Generated files

- `outputs/discovered_students_exams.csv` - full source dataset exported by the script.
- `reports/data_quality_report.md` - this report.
"""
    report_file.write_text(report, encoding="utf-8")

    print(f"\nExported full data to '{output_file}' with {len(raw_df)} rows.")
    print(f"Saved data quality report to '{report_file}'.")


if __name__ == "__main__":
    discover_dataframe(
        "Students_exams_error.csv",
        "outputs/discovered_students_exams.csv",
    )