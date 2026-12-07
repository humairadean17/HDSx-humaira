# AI-use note

## What AI helped with

AI helped with turning the BMI calculation into an R function. It also translated the R summary into a pandas function. 

## What I changed

I added the reusable R function to the Quarto report, placed the Python
summary function in helpers.py, and called it from translation.ipynb.
I recorded the side-by-side results in the parity table.

## How I verified the result

I ran both analyses in my Codespace. Both retained 87,647 records after
filtering. I compared the six groups by label and checked their participant
counts and mean BMI values rounded to two decimal places