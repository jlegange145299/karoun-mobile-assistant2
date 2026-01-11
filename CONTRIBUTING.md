# Contributing to Karoun Mobile Menu Assistant

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yourusername/karoun-mobile-assistant.git`
3. Create a virtual environment: `python -m venv venv`
4. Activate it: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
5. Install dependencies: `pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and add your API keys

## Development Guidelines

### Code Style
- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions small and focused

### Mobile-First Development
- Test on actual mobile devices when possible
- Use responsive design principles
- Optimize for touch interactions
- Consider mobile network limitations

### Testing
- Test on multiple mobile browsers (Safari, Chrome, Firefox)
- Verify touch interactions work properly
- Check performance on slower devices
- Ensure accessibility standards are met

## Submitting Changes

1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Make your changes
3. Test thoroughly on mobile devices
4. Commit with clear messages: `git commit -m "Add: description of changes"`
5. Push to your fork: `git push origin feature/your-feature-name`
6. Create a Pull Request

## Pull Request Guidelines

- Provide a clear description of changes
- Include screenshots for UI changes
- Test on mobile devices before submitting
- Update documentation if needed
- Ensure all tests pass

## Reporting Issues

- Use the issue templates provided
- Include mobile device information
- Provide steps to reproduce
- Add screenshots when helpful

## Questions?

Feel free to open a discussion or reach out to the maintainers!
