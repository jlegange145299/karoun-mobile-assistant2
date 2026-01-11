# 📱 Karoun Mobile Menu Assistant

A mobile-optimized AI-powered menu assistant specifically designed for iPhone and mobile devices. Features an interactive chat interface with AI avatar video responses.

![Mobile Demo](https://img.shields.io/badge/Demo-Live-brightgreen) ![Platform](https://img.shields.io/badge/Platform-Mobile-blue) ![Framework](https://img.shields.io/badge/Framework-Streamlit-red)

## ✨ Features

- 🎬 **AI Avatar Videos**: Personalized video responses with auto-hide functionality
- 💬 **iOS-Style Chat**: Native mobile chat experience with message bubbles
- 🚀 **Quick Actions**: Touch-friendly buttons for common questions
- 📱 **Mobile-First Design**: Optimized for iPhone and mobile devices
- 🎨 **Modern UI**: Gradient backgrounds, smooth animations, and professional styling
- ⚡ **Fast Performance**: Optimized for mobile networks and devices

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/karoun-mobile-assistant.git
cd karoun-mobile-assistant
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your API keys
```

4. **Run the application**
```bash
streamlit run mobile_app.py
```

5. **Open in mobile browser**
```
http://localhost:8501
```

## 📱 Mobile Optimization

### iPhone-Specific Features
- **Sticky Video Player**: Videos stay at top while scrolling
- **Touch-Friendly Interface**: 50px minimum touch targets
- **iOS-Style Bubbles**: Native chat experience
- **Responsive Design**: Works on all iPhone sizes (SE to Pro Max)
- **Safari Optimized**: Perfect for iOS Safari browser

### Performance Optimizations
- **Fast Loading**: Minimal dependencies and optimized assets
- **Memory Efficient**: Limited message history and auto-cleanup
- **Network Friendly**: Compressed media and efficient updates
- **Battery Conscious**: Optimized animations and processing

## 🛠️ Configuration

### Environment Variables
Create a `.env` file with the following variables:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# D-ID Video Generation
DID_API=Bearer your_did_api_key_here

# Optional: Custom Configuration
RESTAURANT_NAME=Karoun Restaurant
RESTAURANT_PHONE=(555) 123-4567
RESTAURANT_ADDRESS=123 Main Street
```

### Streamlit Secrets
Alternatively, use `.streamlit/secrets.toml`:

```toml
OPENAI_API_KEY = "your_openai_api_key_here"
ASSISTANT_ID = "your_assistant_id_here"
```

## 🎨 Customization

### Branding
Update the following in `mobile_app.py`:

```python
# Restaurant branding
RESTAURANT_NAME = "Your Restaurant Name"
BRAND_COLOR = "#7A1214"  # Your brand color
LOGO_URL = "your_logo_url_here"
```

### Menu Content
Modify the `demo_chat_response()` function to include your actual menu items and pricing.

### Styling
Customize the CSS in the `st.markdown()` sections to match your brand colors and styling preferences.

## 📊 Demo Mode

The app includes a demo mode that works without real API keys:

- **Simulated Responses**: Pre-written responses for common questions
- **Demo Videos**: Uses placeholder video content
- **Full Functionality**: All UI features work in demo mode

Perfect for testing and development!

## 🔧 Production Deployment

### Streamlit Cloud
1. Push to GitHub repository
2. Connect to [Streamlit Cloud](https://streamlit.io/cloud)
3. Add secrets in Streamlit Cloud dashboard
4. Deploy with one click

### Heroku
```bash
# Add Procfile
echo "web: streamlit run mobile_app.py --server.port=\$PORT --server.address=0.0.0.0" > Procfile

# Deploy
git add .
git commit -m "Deploy to Heroku"
git push heroku main
```

### Docker
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8501

CMD ["streamlit", "run", "mobile_app.py"]
```

## 📱 Testing

### Device Testing
- **iPhone SE**: Minimum screen size support
- **iPhone 12/13/14**: Standard testing
- **iPhone Pro Max**: Large screen optimization
- **Android**: Cross-platform compatibility

### Browser Testing
- **Safari Mobile**: Primary iOS browser
- **Chrome Mobile**: Android and iOS
- **Firefox Mobile**: Alternative browser support

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: Check the [Mobile Optimization Guide](MOBILE_OPTIMIZATION_GUIDE.md)
- **Issues**: Report bugs via [GitHub Issues](https://github.com/yourusername/karoun-mobile-assistant/issues)
- **Discussions**: Join our [GitHub Discussions](https://github.com/yourusername/karoun-mobile-assistant/discussions)

## 🙏 Acknowledgments

- **OpenAI**: For the GPT API powering the chat responses
- **D-ID**: For AI avatar video generation
- **Streamlit**: For the amazing web framework
- **Community**: For feedback and contributions

## 📈 Roadmap

- [ ] **Voice Input**: Speech-to-text integration
- [ ] **PWA Support**: Add to home screen capability
- [ ] **Offline Mode**: Basic functionality without internet
- [ ] **Push Notifications**: Order updates and specials
- [ ] **Multi-language**: Support for multiple languages
- [ ] **Payment Integration**: In-app ordering and payment

---

**Made with ❤️ for mobile-first restaurant experiences**