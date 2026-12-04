# US H-1B Visa Sponsoring Employers and Wage Data (5,000 Verified Employers, 2026)

5,000 US employers with certified H-1B labor condition applications. Each row gives the employer's city and state, its certified H-1B and PERM cases, the positions it requested, its median offered wage and wage range, and its largest H-1B role: the SOC occupation, the job title, the worksite, the case count, the median offered wage, the median prevailing wage and the Department of Labor wage level. Every row links the Department of Labor disclosure file it comes from and the employer's page on SpecStream.

DOI: [10.5281/zenodo.24826820](https://doi.org/10.5281/zenodo.24826820)

Together these employers hold 1,256,717 certified H-1B cases and 213,877 certified PERM cases, decided from October 1, 2022 through September 30, 2026, in 53 states and territories and 1,255 cities. They are drawn from [182,280 H-1B and PERM employers](https://specstream.ai/data/hiring) on SpecStream.

## In numbers

| Measure | Value |
|:---|:---|
| Employers | 5,000 |
| Certified H-1B cases | 1,256,717 |
| Certified PERM cases | 213,877 |
| SOC occupations that lead an employer's H-1B filings | 267 |
| Median of the employers' median offered wages | $106,810 |
| Employers with a median offered wage of $150,000 or more | 779 |
| Fewest certified H-1B cases in a row | 10 |

## What the data shows

* 15-1252 Software Developers is the largest H-1B role at 2,020 of the 5,000 employers. Next come 15-2051 Data Scientists (142), 15-1251 Computer Programmers (119) and 17-2141 Mechanical Engineers (111).
* California 804, Texas 650, New York 468, New Jersey 398: the four states with the most sponsoring employers in the file.
* Wage level of the largest role: Level II at 2,207 employers, Level I at 1,303, Level III at 712 and Level IV at 581; 197 roles give no level.
* In 97.4% of these roles the median offered wage meets or beats the median prevailing wage. Across all 5,000, the offered wage runs a median $5,429 a year above the prevailing wage.
* The largest sponsors by certified H-1B cases: Amazon.com Services LLC 47,658; Cognizant Technology Solutions US Corp 42,406; Google LLC 36,523; Microsoft Corporation 32,746; Tata Consultancy Services Limited 29,994.

## Files

| File | Rows | Format |
|:---|:---|:---|
| `us_h1b_sponsors_wage_data_2026.csv` | 5,000 | UTF 8 CSV with a header row |
| `us_h1b_sponsors_wage_data_2026.parquet` | 5,000 | Parquet, zstd, wages and counts as integers |

## Columns

| Column | Meaning |
|:---|:---|
| `employer`, `city`, `state` | Employer as filed with the Department of Labor, and its city and state |
| `certified_h1b_cases`, `certified_perm_cases` | Certified H-1B labor condition applications and PERM labor certifications |
| `positions_requested` | Workers requested across certified H-1B cases |
| `median_offered_wage_usd`, `offered_wage_range` | Median yearly wage the employer offered, and the range across its cases |
| `top_h1b_occupation_soc`, `top_h1b_job_title` | SOC code and title of the employer's largest H-1B role, and its job title |
| `top_h1b_worksite_city`, `top_h1b_worksite_state` | Worksite of that role, empty when the file gives none |
| `top_h1b_role_cases` | Certified cases in that role |
| `top_h1b_role_median_offered_wage_usd` | Median yearly wage offered in that role |
| `top_h1b_role_median_prevailing_wage_usd` | Median prevailing wage the employer filed against |
| `top_h1b_role_wage_level` | Department of Labor wage level, I to IV |
| `latest_fiscal_year`, `latest_fiscal_year_h1b_cases`, `latest_fiscal_year_median_offered_wage_usd` | The employer's latest fiscal year with a certified case, its H-1B cases and median offered wage that year |
| `fiscal_years`, `latest_decision` | Fiscal years covered and the date of the latest decision |
| `dol_source_url` | The Department of Labor disclosure file the counts come from |
| `specstream_employer_url` | The employer's page on SpecStream, with every role and worksite |

## How the 5,000 were picked

The full list holds 182,280 employers. Employers with fewer than 10 certified H-1B cases were left out, then 205 names that read as a person or carry a professional credential, and 172 rows with a placeholder employer ID. That left 18,943 employers. The 1,000 largest by certified H-1B cases are all in the file; the other 4,000 are taken at even steps through the rest, ranked by cases, so the file runs from Amazon down to employers with 10 cases. An employer is kept only when its largest H-1B role has at least 3 certified cases, so every role wage is a median over 3 or more workers; 2,122 employers in the steps were passed over for this and the next one in rank was taken. The file has no employer ID (FEIN) column.

## Checks

Both files were checked by script before upload: exactly 5,000 rows, 0 email addresses, 0 phone numbers and 0 "@" characters in any cell of the CSV or the Parquet, no employer name that reads as a person, and strict UTF 8.

## The full data on SpecStream

* [H-1B and PERM filings by employer](https://specstream.ai/data/hiring): 2,621,107 certified cases from 182,280 employers, with a page for every employer and state. The newest 100 rows are $15, the Monthly Pro Pass is $49 a month (5,000 rows a month and API access), and the full list is $1,902.80.
* [H-1B visa sponsors](https://specstream.ai/data/h1b-sponsors) by city, state, role, occupation and wage tier, such as [sponsors in California](https://specstream.ai/data/h1b-sponsors/state/california).
* [H-1B employer lookup](https://specstream.ai/tools/h1b-employer-lookup): search an employer's certified roles and wages in the browser.
* By API: `GET https://api.specstream.ai/v1/data/lists?page=/data/hiring` describes the list with its row count and price, and `GET /v1/data/lists/rows` returns the rows with an API key. New accounts get $2 of credit, no card: [sign up](https://specstream.ai/signup).
* The [Search API](https://specstream.ai/docs/search-api) answers questions about an employer from the live web, with a source for each value. [Search packs](https://specstream.ai/deals#packs) start at 80,000 fast searches for $49, paid once.

## Source and license

Source: US Department of Labor, Office of Foreign Labor Certification, H-1B LCA and PERM disclosure data for fiscal years 2023 to 2026, read through September 30, 2026. The sample is published by SpecStream SAS under CC BY 4.0. Cite it as: SpecStream SAS (2026). US H-1B Visa Sponsoring Employers and Wage Data (5,000 Verified Employers, 2026). Zenodo. https://doi.org/10.5281/zenodo.24826820

## Same data elsewhere

[Hugging Face](https://huggingface.co/datasets/SpecStreamAI/us-h1b-sponsors-wage-data-2026), [Kaggle](https://www.kaggle.com/datasets/specstream/us-h1b-sponsors-wage-data-2026), [GitHub](https://github.com/specstream/us-h1b-visa-sponsors-python) and [Zenodo](https://doi.org/10.5281/zenodo.24826820). The GitHub repository adds a Python filter script. The [10,000 largest H-1B sponsors](https://huggingface.co/datasets/SpecStreamAI/us-h1b-visa-sponsors-2026) are a separate employer level file.

## Run the filter script

`filter_sponsors.py` uses only the Python standard library.

```bash
python filter_sponsors.py --state TX --occupation "Software Developers" --min-wage 120000 --top 10
python filter_sponsors.py --level IV --sort wage --top 10
```

It prints the matching employers with their largest H-1B role, its median offered and prevailing wage, and the employer's page on SpecStream. Run `python filter_sponsors.py --help` for every option.

## License

Data: CC BY 4.0. Code: MIT.
