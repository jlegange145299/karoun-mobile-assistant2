#!/bin/bash

echo "🔐 GitHub Authentication Setup for Karoun Mobile Assistant"
echo "========================================================="
echo ""
echo "This script will help you set up GitHub authentication."
echo ""
echo "Step 1: Create a Personal Access Token"
echo "----------------------------------------"
echo "1. Go to: https://github.com/settings/tokens"
echo "2. Click 'Generate new token (classic)'"
echo "3. Name: 'Karoun Mobile Assistant'"
echo "4. Select scope: 'repo' (full control)"
echo "5. Click 'Generate token'"
echo "6. COPY THE TOKEN (you won't see it again!)"
echo ""
read -p "Press Enter when you have your token ready..."
echo ""

read -p "Enter your GitHub username: " username
read -s -p "Paste your Personal Access Token: " token
echo ""
echo ""

echo "Removing old remote..."
git remote remove origin 2>/dev/null

echo "Adding new remote with authentication..."
git remote add origin https://$username:$token@github.com/$username/karoun-mobile-assistant.git

echo "Pushing to GitHub..."
if git push -u origin main; then
    echo "✅ Success! Your repository is now on GitHub!"
    echo "🌐 View it at: https://github.com/$username/karoun-mobile-assistant"
else
    echo "❌ Push failed. Please check your token and try again."
fi

echo ""
read -p "Press Enter to continue..."