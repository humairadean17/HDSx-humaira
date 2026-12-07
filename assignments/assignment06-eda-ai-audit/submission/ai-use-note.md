# AI-use note

## Audit trail

- AI prompt: Define the age 20–80 cohort and check both endpoints.
- Verified: The cohort contained 57,137 records, including 993 participants aged 20 and 2,716 aged 80.
- AI prompt: Count missing values for the Table 1 variables within the age-defined cohort.
- Verified: Of the 57,137 eligible records, 1,009 were missing BMI and 5,395 were missing income group.
- AI prompt: Summarize participant count, BMI, and age by income group.
- Verified: The three group counts in the R output summed to 50,851. I checked the age summaries against the output from my own code.

## What AI helped with

ChatGPT helped draft the R code, explain the planted errors, organize the
audit, and draft the documentation.

## What I changed

I used an inclusive age filter, reported missingness before excluding records,
and replaced variance with standard deviation in the Table 1 calculations.
I used the age summaries produced by my R code when the initial AI comparison
values differed.

## How I verified the result

I checked that the same filtered participants contributed to N, BMI, and age
within each income group. For example, the high-income row included 16,330
participants and showed a mean age of 49.6 years (SD 15.9). The initial AI
comparison used a broader set of participants for age, which explained the
discrepancy.