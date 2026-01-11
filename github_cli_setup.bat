@echo off
echo 🚀 GitHub CLI Setup (Easiest Method)
echo ===================================
echo.
echo This method uses GitHub CLI to handle authentication automatically.
echo.
echo Step 1: Install GitHub CLI
echo -------------------------
echo If you don't have GitHub CLI installed:
echo 1. Go to: https://cli.github.com/
echo 2. Download and install GitHub CLI
echo 3. Or run: winget install GitHub.cli
echo.
pause
echo.
echo Step 2: Login and Create Repository
echo ----------------------------------
echo.

REM Check if gh is installed
gh --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ GitHub CLI not found. Please install it first.
    echo Download from: https://cli.github.com/
    pause
    exit /b 1
)

echo ✅ GitHub CLI found!
echo.
echo Logging in to GitHub...
gh auth login

echo.
echo Creating repository and pushing...
gh repo create karoun-mobile-assistant --public --source=. --remote=origin --push

echo.
if %errorlevel% == 0 (
    echo ✅ Success! Repository created and pushed!
    echo 🌐 View at: https://github.com/%USERNAME%/karoun-mobile-assistant
) else (
    echo ❌ Failed. Please check the error messages above.
)
echo.
pause