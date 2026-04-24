@echo off
title Push to GitHub
color 0B

echo.
echo ================================================================
echo           PUSH PROJECT TO GITHUB
echo ================================================================
echo.
echo This script will help you push your project to GitHub
echo.
echo PREREQUISITES:
echo 1. Create a new repository on GitHub first:
echo    https://github.com/new
echo.
echo 2. Repository name suggestion: sales-data-analysis
echo.
echo ================================================================
echo.

set /p REPO_URL="Enter your GitHub repository URL (or press Enter for default): "

if "%REPO_URL%"=="" (
    set REPO_URL=https://github.com/Mmharshith6/sales-data-analysis.git
)

echo.
echo ================================================================
echo Configuring Git...
echo ================================================================
git config user.name "Mmharshith6"
git config user.email "mmharshith6@gmail.com"
echo SUCCESS: Git configured!
echo.

echo ================================================================
echo Adding remote repository...
echo ================================================================
git remote add origin %REPO_URL%
if %errorlevel% neq 0 (
    echo Remote already exists or error occurred.
    echo Updating existing remote...
    git remote set-url origin %REPO_URL%
)
echo SUCCESS: Remote configured!
echo.

echo ================================================================
echo Checking status...
echo ================================================================
git status
echo.

echo ================================================================
echo Pushing to GitHub...
echo ================================================================
echo This may take a few minutes...
echo.
git push -u origin master

if %errorlevel% equ 0 (
    echo.
    echo ================================================================
    echo           SUCCESS! PROJECT PUSHED TO GITHUB!
    echo ================================================================
    echo.
    echo Your project is now live on GitHub!
    echo Repository URL: %REPO_URL%
    echo.
    echo Next Steps:
    echo 1. Visit your repository on GitHub
    echo 2. Add topics: python, data-analysis, sales, powerbi, excel
    echo 3. Share the link in your portfolio
    echo 4. Add to your LinkedIn profile
    echo.
    echo ================================================================
) else (
    echo.
    echo ================================================================
    echo           ERROR: Push failed!
    echo ================================================================
    echo.
    echo Possible solutions:
    echo 1. Make sure you created the repository on GitHub
    echo 2. Check if the URL is correct
    echo 3. Try authenticating with GitHub Desktop or git credential manager
    echo 4. If authentication fails, use GitHub Desktop instead
    echo.
    echo For manual push, use GitHub Desktop:
    echo   1. Download: https://desktop.github.com/
    echo   2. Add local repository
    echo   3. Publish to GitHub
    echo.
    echo ================================================================
)

echo.
pause
