@echo off
title Sales Data Analysis Project
color 0A

echo.
echo ================================================================
echo           SALES DATA ANALYSIS - QUICK START
echo ================================================================
echo.
echo Author: Harshith
echo Email: mmharshith6@gmail.com
echo.
echo ================================================================
echo.

echo [1/4] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b
)
echo SUCCESS: Python found!
echo.

echo [2/4] Installing required packages...
pip install -r requirements.txt -q
if %errorlevel% neq 0 (
    echo ERROR: Failed to install packages
    pause
    exit /b
)
echo SUCCESS: Packages installed!
echo.

echo [3/4] Running Data Cleaning and EDA...
python data_cleaning_eda.py
if %errorlevel% neq 0 (
    echo ERROR: Data cleaning failed
    pause
    exit /b
)
echo.

echo [4/4] Generating Visualizations...
python visualization.py
if %errorlevel% neq 0 (
    echo ERROR: Visualization generation failed
    pause
    exit /b
)
echo.

echo ================================================================
echo           ANALYSIS COMPLETED SUCCESSFULLY!
echo ================================================================
echo.
echo Generated Files:
echo   - data/sales_data_cleaned.csv
echo   - analysis_results/ (5 report files)
echo   - visualizations/ (7 chart files)
echo.
echo Next Steps:
echo   1. Open visualizations folder to view charts
echo   2. Open analysis_results folder for detailed reports
echo   3. Run Jupyter Notebook for interactive analysis:
echo      jupyter notebook sales_analysis_notebook.ipynb
echo   4. Import data into Power BI (see POWER_BI_GUIDE.md)
echo.
echo ================================================================
echo.

pause
