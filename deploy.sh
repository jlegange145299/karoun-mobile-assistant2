#!/bin/bash

# Karoun Mobile Menu Assistant Deployment Script
# This script helps deploy the mobile app to various platforms

set -e

echo "🚀 Karoun Mobile Menu Assistant Deployment"
echo "=========================================="

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📦 Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial commit: Karoun Mobile Menu Assistant"
fi

# Function to deploy to Streamlit Cloud
deploy_streamlit() {
    echo "☁️ Preparing for Streamlit Cloud deployment..."
    echo "1. Push your code to GitHub"
    echo "2. Go to https://streamlit.io/cloud"
    echo "3. Connect your GitHub repository"
    echo "4. Add your secrets in the Streamlit Cloud dashboard:"
    echo "   - OPENAI_API_KEY"
    echo "   - DID_API"
    echo "5. Deploy!"
    
    read -p "Press Enter to continue..."
}

# Function to deploy to Heroku
deploy_heroku() {
    echo "🔥 Deploying to Heroku..."
    
    # Check if Heroku CLI is installed
    if ! command -v heroku &> /dev/null; then
        echo "❌ Heroku CLI not found. Please install it first:"
        echo "https://devcenter.heroku.com/articles/heroku-cli"
        exit 1
    fi
    
    # Create Heroku app
    read -p "Enter your Heroku app name: " app_name
    heroku create $app_name
    
    # Set environment variables
    echo "Setting environment variables..."
    read -p "Enter your OpenAI API key: " openai_key
    read -p "Enter your D-ID API key (with Bearer prefix): " did_key
    
    heroku config:set OPENAI_API_KEY="$openai_key" --app $app_name
    heroku config:set DID_API="$did_key" --app $app_name
    
    # Deploy
    git push heroku main
    
    echo "✅ Deployed to Heroku: https://$app_name.herokuapp.com"
}

# Function to build Docker image
build_docker() {
    echo "🐳 Building Docker image..."
    
    read -p "Enter image name (default: karoun-mobile): " image_name
    image_name=${image_name:-karoun-mobile}
    
    docker build -t $image_name .
    
    echo "✅ Docker image built: $image_name"
    echo "Run with: docker run -p 8501:8501 $image_name"
}

# Function to run locally
run_local() {
    echo "💻 Running locally..."
    
    # Check if requirements are installed
    if ! python -c "import streamlit" 2>/dev/null; then
        echo "Installing requirements..."
        pip install -r mobile_requirements.txt
    fi
    
    # Check for .env file
    if [ ! -f ".env" ]; then
        echo "⚠️ No .env file found. Creating from example..."
        cp .env.example .env
        echo "Please edit .env with your API keys before running."
        exit 1
    fi
    
    echo "Starting Streamlit app..."
    streamlit run mobile_app.py
}

# Main menu
echo "Choose deployment option:"
echo "1) Run locally"
echo "2) Deploy to Streamlit Cloud"
echo "3) Deploy to Heroku"
echo "4) Build Docker image"
echo "5) Exit"

read -p "Enter your choice (1-5): " choice

case $choice in
    1)
        run_local
        ;;
    2)
        deploy_streamlit
        ;;
    3)
        deploy_heroku
        ;;
    4)
        build_docker
        ;;
    5)
        echo "👋 Goodbye!"
        exit 0
        ;;
    *)
        echo "❌ Invalid choice. Please run the script again."
        exit 1
        ;;
esac