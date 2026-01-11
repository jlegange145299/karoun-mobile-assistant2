@echo off
echo 🚀 Setting up karoun-mobile-assistant2 for jlegange145299
echo ========================================================
echo.
echo Repository: https://github.com/jlegange145299/karoun-mobile-assistant2
echo.

REM Initialize git if not already done
if not exist ".git" (
    echo Initializing Git repository...
    git init
    echo.
)

REM Add all files
echo Adding files to Git...
git add .
echo.

REM Check if there are changes to commit
git diff --cached --quiet
if %errorlevel% neq 0 (
    echo Making initial commit...
    git commit -m "Initial commit: Karoun Mobile Menu Assistant"
    echo.
) else (
    echo No changes to commit.
    echo.
)

REM Get Personal Access Token
set /p token="Enter your GitHub Personal Access Token: "
echo.

REM Remove any existing remote
echo Removing existing remote...
git remote remove origin 2>nul

REM Add the correct remote for your repository
echo Adding remote for jlegange145299/karoun-mobile-assistant2...
git remote add origin https://jlegange145299:%token%@github.com/jlegange145299/karoun-mobile-assistant2.git

REM Set main branch
echo Setting main branch...
git branch -M main

REM Push to GitHub
echo Pushing to GitHub...
git push -u origin main

if %errorlevel% == 0 (
    echo.
    echo ✅ SUCCESS! Your mobile app is now on GitHub!
    echo 🌐 View it at: https://github.com/jlegange145299/karoun-mobile-assistant2
    echo.
    echo 📱 Next steps for Streamlit Cloud deployment:
    echo 1. Go to https://streamlit.io/cloud
    echo 2. Sign in with GitHub
    echo 3. Click "New app"
    echo 4. Select your repository: jlegange145299/karoun-mobile-assistant2
    echo 5. Main file path: app.py
    echo 6. Add your API keys in Advanced settings ^> Secrets
    echo 7. Deploy!
) else (
    echo.
    echo ❌ Push failed. Common issues:
    echo 1. Invalid Personal Access Token
    echo 2. Token doesn't have 'repo' scope
    echo 3. Network connectivity issues
    echo.
    echo To create a new token:
    echo 1. Go to https://github.com/settings/tokens
    echo 2. Generate new token ^(classic^)
    echo 3. Select 'repo' scope
    echo 4. Copy the token and try again
)

echo.
pause