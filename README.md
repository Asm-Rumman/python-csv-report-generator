# Python CSV Report Generator

Group and total a CSV column from the command line and export a Markdown report.

## Features
- Group rows by any column and total/average any numeric column
- Skips rows with missing or non-numeric values
- Prints a Markdown table and can save it to a .md file
- Clear error message if a column name is wrong

## How to run
Needs Python 3.8+ and no extra packages. A small sample file is included.

~~~
python report.py sample_sales.csv --group region --value amount
python report.py sample_sales.csv --group product --value amount --markdown report.md
~~~
