# Operation Delay Analysis – Project Methodology

## 1. Introduction
This project analyzes operational delays in a synthetic Surat textile manufacturing dataset. The objective is to understand production performance and identify operational factors associated with delayed orders.

## 2. Dataset Collection
- Dataset: Surat Textile Manufacturing
- Original records: 12,075
- Original columns: 21
- Data format: CSV
- Data type: Synthetic dataset

## 3. Data Inspection
Initial inspection included:
- Dataset dimensions
- Column data types
- Missing-value identification
- Duplicate detection
- Statistical summaries
- Unique-value analysis

## 4. Data Cleaning
The following cleaning activities were performed:
- Removed 75 duplicate records.
- Standardized inconsistent date formats.
- Handled missing values.
- Identified invalid negative numerical values.
- Corrected invalid measurements.
- Created standardized date columns.
- Checked consistency between expected, actual and delay values.

## 5. Exploratory Data Analysis
EDA was performed to understand:
- Order status distribution
- Production delay distribution
- Department-wise delays
- Machine-wise delays
- Monthly production trends
- Monthly completion delays

## 6. Root Cause Exploration
The following operational factors were analyzed:
- Department
- Material delays
- Machine breakdowns
- Quality rework
- Production shifts
- Order priority

Average delay and late-order rates were compared across categories.

## 7. Correlation Analysis
A correlation matrix was generated to examine relationships between numerical variables, including:
- Order quantity
- Expected duration
- Actual duration
- Delay days
- Worker count
- Downtime hours
- Electricity consumption

Correlation indicates statistical association, not necessarily causation.

## 8. Visualization
Matplotlib was used to create charts and export them into the `reports/figures/` directory.

## 9. Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook

## 10. Conclusion
The project provides insights into production delays and operational performance using data cleaning, exploratory analysis, statistical summaries and visualization.