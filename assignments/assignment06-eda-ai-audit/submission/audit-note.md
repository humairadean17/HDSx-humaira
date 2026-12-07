# Assignment 6: Table 1 audit

## Cohort and missingness

The source snapshot contained 105,626 participant records. I kept participants
aged 20 through 80, including both endpoints, which gave a cohort of 57,137.
Within this cohort, 1,009 records had missing BMI and 5,395 had missing income
group. I reported missingness before restricting Table 1 to the 50,851
participants with both values recorded.

## Planted issues

| Evidence in the starter | Category | Why it matters | Correction |
|---|---|---|---|
| The text says ages 20–80 inclusive, but the code uses `Age > 20, Age < 80`. | Correctness | The filter excludes 993 participants aged 20 and 2,716 aged 80. | I used `between(Age, 20, 80)` and counted participants at both endpoints. |
| `na.omit()` runs on the entire dataset. | Correctness | Someone with recorded age, BMI, and income can be excluded because an unrelated field is missing. This changes who contributes to the summary and hides the original missingness. | I counted missing values in the age-defined cohort first, then filtered on BMI and income group for Table 1. |
| The columns are labelled mean (SD), but the code calls `var(BMI)` and `var(Age)`. | Correctness | Variance is measured in squared units. Reporting it as SD misstates the spread of BMI and age. | I used `sd(BMI)` and `sd(Age)` and reported each SD alongside its mean. |
| The first candidate data path points to `C:/Users/analyst/Documents/`. | Reproducibility | If that file exists, the starter selects it before the course copy. Two people could run the same code against different CSVs. | I loaded the course snapshot directly using the repository-relative path `examples/nhanes-equity/data/nhanes_equity_v6.csv`. |
| The interpretation calls the BMI differences statistically significant and says income determines BMI. | Interpretation | The table reports group means and SDs. It includes no significance test or analysis that could establish causation. | I described the observed differences as unweighted summaries of the included participants and limited the conclusions to this classroom sample. |
| The import comment says the data were downloaded fresh from NHANES “last week.” | Stewardship | The code reads a local CSV, and the comment gives readers an unsupported account of its origin and timing. | I identified the input as the prepared NHANES classroom snapshot supplied in the course repository. |

## AI-use check

ChatGPT helped organize the audit and explain how the planted errors affect
the analysis. I checked the examples against the starter and compared the
cohort counts and Table 1 output with my corrected R analysis.