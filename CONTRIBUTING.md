# Contributing to Password Strength Checker

We love your input! We want to make contributing to this project as easy and transparent as possible.

## Development Setup

1. Fork the repository
2. Clone your fork:

   ```bash
   git clone https://github.com/yourusername/password-strength-checker.git
   cd password-strength-checker
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Making Changes

1. Create a new branch:

   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes
3. Add tests for new functionality
4. Run tests:

   ```bash
   pytest tests/ -v
   ```

5. Commit with clear messages:

   ```bash
   git commit -m "Add feature: description of changes"
   ```

6. Push to your fork:

   ```bash
   git push origin feature/your-feature-name
   ```

7. Create a Pull Request

## Code Style

- Follow PEP 8
- Use type hints where possible
- Add docstrings to functions
- Keep functions focused and readable

## Testing

- All new features must include tests
- Run `pytest tests/` before submitting PR
- Aim for >80% code coverage

## Reporting Bugs

Use GitHub Issues to report bugs. Include:
- Python version
- Steps to reproduce
- Expected behavior
- Actual behavior

## Feature Requests

Open an issue with:
- Clear description
- Why it's needed
- Example usage

Thank you for contributing! 🚀
