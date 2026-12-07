# AI-Use Note

## Audit trail

- AI prompt: Calculate the percentage of participant records missing BMI.
- Verified: R returned 8.857668%, consistent with 9,356 missing BMI values in 105,626 records.

## What AI helped with

CoPilot helped me calculate the percentage of records missing BMI and interpret the grouped summary table.

## What I changed

I added the missing-BMI calculation to the inspection section and explained the result in the report. I also corrected my reading of the middle-income row after checking the column headings

## How I verified the result

I ran dim(nhanes) and confirmed that the dataset contained 105,626 rows and 18 columns. In the grouped output, I checked that 32,414 appeared under n and 26.0 appeared under mean_bmi for the middle-income group