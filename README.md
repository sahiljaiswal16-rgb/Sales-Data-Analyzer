# Sales Data Analyzer using Python

## Project Overview

Sales Data Analyzer is a beginner-friendly data analytics project built using Python and Pandas. It analyzes synthetic supermarket sales data, performs data quality checks, calculates revenue, and generates useful sales reports.

The project also includes an interactive dashboard created using Microsoft Power BI.

## Dataset Information

- Total Records: 100
- Data Format: CSV
- Date Range: January–December 2026
- Dataset Type: Synthetic sales data created for educational and project purposes.
- Cities: Mumbai, Pune, Nashik
- Branches: A, B, C
- Product Categories: 6
- Payment Methods: Cash, Ewallet, Credit card

**Note:** The dataset is synthetic and does not represent actual supermarket transactions.

## Features

- Load sales data from CSV using Pandas.
- Check missing values and duplicate records.
- Clean sales data.
- Calculate total revenue and quantity sold.
- Calculate average transaction value.
- Analyze revenue by product category.
- Analyze city-wise sales.
- Analyze monthly sales trends.
- Analyze payment methods.
- Analyze branch performance.
- Identify the top 5 sales transactions.
- Export 8 analysis reports in CSV and TXT formats.
- Visualize sales performance using Power BI.

## Technologies Used

- Python 3.13
- Pandas
- NumPy
- Microsoft Power BI
- CSV

## Project Structure

```text
python_project2/
│
├── data/
│   └── sales.csv
│
├── outputs/
│   ├── cleaned_sales.csv
│   ├── category_sales.csv
│   ├── city_sales.csv
│   ├── monthly_sales.csv
│   ├── payment_analysis.csv
│   ├── branch_analysis.csv
│   ├── top_5_sales.csv
│   └── sales_summary.txt
│
├── images/
│   └── powerbi_dashboard.png
│
├── src/
│   ├── data_loader.py
│   ├── analysis.py
│   └── data_cleaning.py
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── Sales_Analysis_Dashboard.pbix
```

## How to Run the Project

### 1. Download the project

Download or clone the project to your computer.

### 2. Create a virtual environment

```bash
py -3.13 -m venv venv
```

### 3. Activate the environment (Windows)

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the project

```bash
python main.py
```

The analysis results will appear in the terminal, and the generated reports will be saved in the `outputs/` folder.

## Sample Analysis Results

The current dataset contains 100 synthetic sales transactions.

| Metric | Result |
|---|---:|
| Total Records | 100 |
| Total Revenue | ₹29,175.75 |
| Total Quantity Sold | 567 |
| Average Transaction Value | ₹291.76 |
| Missing Values | 0 |
| Duplicate Records | 0 |
| Best Performing Category | Fashion accessories |
| Highest Revenue City | Pune |
| Highest Revenue Branch | Branch B |

## Output Reports

The project generates 8 reports in the `outputs/` folder:

1. `cleaned_sales.csv` – Cleaned sales dataset.
2. `category_sales.csv` – Revenue by product category.
3. `city_sales.csv` – Revenue by city.
4. `monthly_sales.csv` – Monthly revenue analysis.
5. `payment_analysis.csv` – Payment method analysis.
6. `branch_analysis.csv` – Branch performance analysis.
7. `top_5_sales.csv` – Top 5 sales transactions.
8. `sales_summary.txt` – Overall sales summary.

## Power BI Dashboard

An interactive supermarket sales dashboard built using Microsoft Power BI.

### Dashboard Preview

![Sales Analysis Dashboard](images/powerbi_dashboard.png)

### Dashboard Features

- Total Revenue KPI
- Total Quantity Sold
- Average Transaction Value
- Revenue by Product Category
- Revenue by City
- Monthly Revenue Trends
- Payment Method Analysis
- Branch Performance
- Interactive City Filter

## Future Improvements

- Integrate a SQL database.
- Add profit and profit-margin analysis when cost data is available.
- Work with larger real-world datasets.
- Automate data updates and reporting.
- Explore more advanced data analytics techniques.

## Author

**Sahil Jaiswal**

Second Year – Information Technology Engineering

## Project Status

Completed beginner-level Python data analytics project with CSV processing, data cleaning, sales analysis, automated report generation, and an interactive Power BI dashboard.
