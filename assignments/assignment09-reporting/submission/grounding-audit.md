# Grounding Audit

| Claim in report | Evidence type | Evidence location | Verified |
|---|---|---|---|
| The age-defined cohort included 57,137 participants. | Code output | In `report.html`, the Methods missingness table shows 57,137 in the `rows` column. In `report.qmd`, the age filter includes both 20 and 80. | Yes |
| The BMI comparison included 50,851 participants with recorded BMI and income group. | Code output | In the Results table, the three group counts sum to 50,851: 16,330 + 15,293 + 19,228. | Yes |
| The largest gap between the displayed group averages was 0.8 BMI points. | Code output | The Results table gives 29.4 for the low-income group, 29.3 for the middle-income group, and 28.6 for the high-income group. Using the rounded values, 29.4 − 28.6 = 0.8. | Yes |
| The classroom snapshot is derived from CDC/NCHS NHANES public-use data. | Citation | The Data Source section cites `@cdc-nhanes`. The matching entry in `references.bib` names NHANES and links to the CDC survey website. | Yes |
| The comparison describes the included participants and cannot establish that income caused the BMI differences. | Limitation | The Methods and Results code groups participants by income and calculates unweighted averages. The Limitations section explains the scope of that comparison. | Yes |

## Notes

The starter described BMI as differing across groups. I made that statement more precise by reporting the observed range and specifying that the 0.8-point gap uses the rounded values shown in the table.