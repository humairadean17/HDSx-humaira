# Dependency note

The R analysis uses readr to import the NHANES CSV and dplyr to filter records
and summarize BMI by income group and gender. Quarto renders the R report to HTML.

The Python notebook uses pandas for data import, filtering, and grouped summaries.
It uses pathlib and sys from Python's standard library to locate the dataset
and import the local summarize_bmi function from helpers.py.

I used the packages provided in the course Codespace