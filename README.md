# Infosys Stock Analysis

## Project Overview

This project analyzes one year of Infosys stock market data (2025) using Python, Pandas, and Matplotlib.

The objective was to practice data cleaning, exploratory data analysis, visualization, and basic financial analysis.

## Skills Used

* Python
* Pandas
* Matplotlib
* Git & GitHub
* Data Cleaning
* Data Visualization
* Financial Data Analysis

## Analysis Performed

* Downloaded stock data using yfinance
* Cleaned MultiIndex stock data
* Inspected data quality
* Calculated daily returns
* Analyzed return distribution
* Identified best and worst trading days
* Analyzed price trends
* Measured volatility using daily price range
* Created visualizations

## Key Findings

* Dataset contains 249 trading days.
* Average closing price was approximately ₹1535.84.
* Highest closing price was approximately ₹1869.95.
* Lowest closing price was approximately ₹1327.87.
* Best trading day: 12 May 2025 (+7.91%).
* Worst trading day: 17 January 2025 (-5.86%).
* Significant decline occurred between March and May 2025.
* Recovery signs appeared during November–December 2025.
* Most daily returns were concentrated near 0%.
* A few highly volatile trading days were observed.

## Project Structure

data/

* infosys.csv
* infosys_processed.csv

images/

* returns_histogram.png
* line_chart.png
* daily_range_histogram.png

src/

* download_data.py
* analysis.py
* return_analysis.py

## How To Run

Install dependencies:

pip install -r requirements.txt

Download data:

python src/download_data.py

Run analysis:

python src/return_analysis.py
