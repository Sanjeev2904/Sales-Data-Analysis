# Sales Data Analysis using Python and SQL

A beginner-friendly retail sales analysis project. It uses a sample CSV dataset to calculate revenue, compare product and city performance, and explore monthly sales trends.

## Tools used
- Python
- Pandas
- Matplotlib
- SQL (queries written with MySQL-compatible monthly date formatting)

## Project structure

```text
Sales-Data-Analysis/
├── sales_data.csv
├── sales_analysis.py
├── analysis.sql
├── requirements.txt
└── README.md
```

## Run the Python analysis

1. Install Python 3.
2. Open this folder in VS Code.
3. Open the terminal in VS Code.
4. Install the required libraries:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Run the script:

   ```bash
   python sales_analysis.py
   ```

The script prints summary results and creates an `outputs/` folder containing three charts and `analyzed_sales_data.csv`.

## SQL practice

Import `sales_data.csv` into your SQL database as a table named `sales`, then run the queries in `analysis.sql`. The monthly revenue query uses MySQL syntax.

## Analysis questions
- What is the total revenue?
- Which product generated the most revenue?
- Which city generated the most revenue?
- How did revenue change month by month?
- Which product sold the most units?

## Dataset note
This is a small, fictional sample dataset created for learning and demonstration. It is not real company or customer data.

## Author
Sanjeev  
GitHub: https://github.com/Sanjeev2904
