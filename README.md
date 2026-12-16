# Operation Delay Analysis

## Project Overview
Operation Delay Analysis is a data analytics project focused on identifying operational factors associated with production delays in textile manufacturing.

The project uses a synthetic dataset representing textile manufacturing operations in Surat, Gujarat, to analyze order completion performance, production delays, machine breakdowns, material delays, and quality rework.

## Objectives
- Analyze order completion and delay patterns.
- Identify departments with higher average delays.
- Examine the relationship between machine breakdowns and delays.
- Study the impact of material delays and quality rework.
- Explore monthly production trends.
- Identify operational factors associated with late orders.

## Dataset
- Records: 12,000
- Features: 28 (after cleaning and feature engineering)
- Domain: Textile Manufacturing
- Data type: Synthetic dataset

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook

## Project Structure
```text
Operation_delay_analysis_T1/
├── Datasets/
│   ├── raw/
│   └── processed/
├── documentation/
├── notebooks/
│   └── 01_data_inspection.ipynb
├── reports/
│   └── figures/
├── src/
│   └── analysis_utils.py
└── README.md
```

## Analysis Performed
1. Data inspection and exploration
2. Data cleaning and preprocessing
3. Missing-value treatment
4. Date format standardization
5. Outlier detection
6. Exploratory Data Analysis (EDA)
7. Department and machine delay analysis
8. Root-cause exploration
9. Correlation analysis
10. Visualization and reporting

## Key Findings
- Approximately 60.53% of completed orders were delayed.
- The Finishing department showed the highest average delay.
- Orders involving machine breakdowns had a higher average delay.
- Material delays and quality rework were also associated with increased delays.

These findings indicate associations in the synthetic dataset and do not establish causation.

## How to Run
1. Clone or download this repository.
2. Install the required Python libraries:
   `pip install pandas numpy matplotlib jupyter`
3. Open Jupyter Notebook.
4. Navigate to `notebooks/01_data_inspection.ipynb`.
5. Run the notebook cells sequentially.

## Author
Vedant Shinora  
B.Tech Computer Science Engineering  
GSFC University