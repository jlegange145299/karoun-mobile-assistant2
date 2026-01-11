@echo off
echo 🚀 Simple GitHub Push (No Workflows)
echo ====================================
echo.
echo This will push your mobile app without GitHub Actions workflows.
echo.
set /p username="Enter your GitHub username: "
set /p token="Enter your Personal Access Token (repo scope only): "
echo.
echo Removing GitHub Actions...
rmdir /s /q .github 2>nul
echo.
echo Adding changes...
git add .
git commit -m "Mobile app without workflows"
echo.
echo Setting up remote...
git remote remove origin 2>nul
git remote add origin https://%username%:%token%@github.com/%username%/karoun-mobile-assistant.git
echo.
echo Pushing to GitHub...
git push -u origin main
echo.
if %errorlevel% == 0 (
    echo ✅ Success! Repository created at:
    echo 🌐 https://github.com/%username%/karoun-mobile-assistant
    echo.
    echo 📱 To deploy to Streamlit Cloud:
    echo 1. Go to https://streamlit.io/cloud
    echo 2. Connect your GitHub account
    echo 3. Select this repository
    echo 4. Add your API keys in secrets
    echo 5. Deploy!
) else (
    echo ❌ Push failed. Check your username and token.
)
echo.
pause