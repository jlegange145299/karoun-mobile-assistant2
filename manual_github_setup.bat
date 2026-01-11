@echo off
echo 🔐 Manual GitHub Setup
echo =====================
echo.
echo IMPORTANT: Make sure you've created the repository on GitHub first!
echo Go to: https://github.com/new
echo Repository name: karoun-mobile-assistant
echo Make it Public, don't initialize with README
echo.
pause
echo.
set /p username="Enter your EXACT GitHub username: "
set /p token="Enter your Personal Access Token: "
echo.
echo Username: %username%
echo Token: %token:~0,4%...
echo.
set /p confirm="Is this correct? (y/n): "
if /i not "%confirm%"=="y" goto :eof
echo.
echo Removing any existing remote...
git remote remove origin 2>nul
echo.
echo Adding remote...
git remote add origin https://%username%:%token%@github.com/%username%/karoun-mobile-assistant.git
echo.
echo Verifying remote...
git remote -v
echo.
echo Pushing to GitHub...
git push -u origin main
echo.
if %errorlevel% == 0 (
    echo ✅ Success! Repository is now on GitHub!
    echo 🌐 https://github.com/%username%/karoun-mobile-assistant
) else (
    echo ❌ Push failed. Common issues:
    echo 1. Repository doesn't exist on GitHub
    echo 2. Username is incorrect
    echo 3. Token is invalid or expired
    echo 4. Token doesn't have 'repo' scope
)
echo.
pause