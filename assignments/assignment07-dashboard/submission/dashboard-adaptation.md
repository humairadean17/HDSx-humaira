# Dashboard adaptation note

## Audience
A public-health analyst preparing a short briefing on BMI patterns in the NHANES classroom dataset.

## Dashboard question
Among participants aged 20–80 in the selected income group, how did average BMI vary across NHANES survey cycles?

## Control and visualization
The analyst sets `selected_income` in the Quarto source and renders the dashboard again. The table then shows participant counts and average BMI by survey cycle for the selected group. Each point on the line graph displays the average BMI from the corresponding table row.

## Before and after
I changed the chart title from “Mean BMI for [selected income group]” to “Average BMI by survey cycle — [selected income group].” An analyst can now tell from the title what each point represents and which group the briefing covers.

## Test result
After switching from Low Income to Middle Income and rendering again, the chart title updated. For 1999–2000, the participant count changed from 1,091 to 1,327 and average BMI changed from 28.8 to 29.0.

## Limitation
Each participant contributes equally to these averages. The graph describes the classroom sample and cannot establish a national BMI trend or a causal effect of income.

## Privacy check
The graph displays one average per survey cycle. The preview is limited to aggregate results, and the interpretation makes no claims about individuals or small subgroups.