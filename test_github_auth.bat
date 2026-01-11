@echo off
echo 🔍 GitHub Authentication Test
echo =============================
echo.
set /p username="Enter your GitHub username: "
set /p token="Enter your Personal Access Token: "
echo.
echo Testing authentication...
echo.

REM Test if we can access GitHub API with the token
curl -H "Authorization: token %token%" https://api.github.com/user

echo.
echo.
echo If you see your GitHub user info above, your token works!
echo If you see an error, please check your token.
echo.
pause