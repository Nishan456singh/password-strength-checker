# 🔐 Password Strength Checker

A professional security tool for evaluating password strength and providing actionable security recommendations. Built for educational purposes and cybersecurity portfolio projects.

## 🎯 Features

- **Multi-Criteria Evaluation**: Checks length, character diversity, and common patterns
- **Smart Scoring System**: 0-8 point scale with Weak/Medium/Strong classifications
- **Security Recommendations**: Real-time feedback on how to improve weak passwords
- **Pattern Detection**: Identifies common weak patterns (sequential chars, repeating chars, common passwords)
- **CLI Interface**: Both interactive and batch processing modes
- **Batch Processing**: Check multiple passwords from a file
- **Well-Tested**: Comprehensive unit test suite with pytest
- **Production-Ready**: Proper Python packaging with setup.py

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/password-strength-checker.git
cd password-strength-checker

# Install dependencies
pip install -r requirements.txt

# Install the package
pip install -e .
```

### Usage

#### Interactive Mode
```bash
python src/cli.py
```

#### Check Single Password
```bash
python src/cli.py "YourPassword123!"
```

#### Batch Check from File
```bash
python src/cli.py -f passwords.txt
```

### Example Output

```
==================================================
Strength: Strong (Score: 7/8)
==================================================

✓ Great password! No suggestions.
```

## 📋 Scoring System

| Score | Strength | Requirements |
|-------|----------|--------------|
| 0-2   | **Weak** | Missing multiple criteria |
| 3-4   | **Medium** | Has most criteria, lacks length or complexity |
| 5-8   | **Strong** | Meets all criteria + length bonus |

### Scoring Criteria

- **Length**: +1 for 8+ chars, +1 for 12+, +1 for 16+
- **Uppercase**: +1 if contains A-Z
- **Lowercase**: +1 if contains a-z
- **Digits**: +1 if contains 0-9
- **Special Characters**: +1 if contains !@#$%^&* etc.
- **Pattern Check**: Deductions for common weak patterns

## 🔍 Security Checks

### What Gets Flagged

✗ **Length**: Less than 8 characters
✗ **Character Types**: Missing uppercase, lowercase, numbers, or special chars
✗ **Repeating Characters**: aaa, 111, etc.
✗ **Sequential Characters**: abc, 123, etc.
✗ **Common Passwords**: password, admin, test, etc.

### What's Recommended

✓ Passwords 12+ characters
✓ Mix of character types
✓ Unique, non-sequential characters
✓ Avoid dictionary words

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src
```

### Test Coverage

- Unit tests for all password criteria
- Edge case handling (empty, unicode, spaces)
- Score calculation validation
- Common pattern detection

## 📁 Project Structure

```
password-strength-checker/
├── src/
│   ├── __init__.py
│   ├── password_checker.py      # Core logic
│   └── cli.py                    # Command-line interface
├── tests/
│   └── test_password_checker.py  # Unit tests
├── requirements.txt
├── setup.py
├── README.md
├── .gitignore
└── LICENSE
```

## 🛠️ How It Works

### Core Algorithm

1. **Initialize**: Create PasswordChecker instance with password
2. **Evaluate**: Run 7 different security checks
3. **Score**: Accumulate points for each criterion met
4. **Classify**: Map score to strength (Weak/Medium/Strong)
5. **Feedback**: Generate improvement suggestions

### PasswordChecker Class

```python
from src.password_checker import PasswordChecker

checker = PasswordChecker("MyPassword123!")
strength, feedback, score = checker.check()

# Returns: ("Strong", [...suggestions...], 7)
```

## 💡 Security Best Practices

This tool implements OWASP password security recommendations:

- ✅ Enforces minimum length (8 characters)
- ✅ Requires character diversity
- ✅ Flags common weak patterns
- ✅ No character restrictions (supports special unicode)
- ✅ Realistic scoring (avoids overly complex requirements)

**Note**: This is an educational tool. In production, use established libraries like:
- `zxcvbn` (realistic password strength estimation)
- `argon2` (password hashing)
- `secrets` (cryptographic random generation)

## 📊 Real-World Examples

### Weak Password
```
Input: "pass123"
Strength: Weak (Score: 2/8)
Suggestions:
  • Use at least 8 characters
  • Add uppercase letter (A-Z)
  • Add special character (!@#$%^&* etc)
```

### Medium Password
```
Input: "MyPassword123"
Strength: Medium (Score: 4/8)
Suggestions:
  • Add special character (!@#$%^&* etc)
  • Avoid common passwords
```

### Strong Password
```
Input: "MySecurePass123!"
Strength: Strong (Score: 7/8)
Suggestions: ✓ Great password! No suggestions.
```

## 🤝 Contributing

Contributions are welcome! For major changes:

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🎓 Educational Value

This project demonstrates:

- **Security Concepts**: Password strength, pattern detection, security scoring
- **Python Best Practices**: OOP design, type hints, docstrings, testing
- **CLI Development**: Argparse, interactive prompts, batch processing
- **Testing**: Unit tests with pytest, edge case handling
- **Packaging**: Setup.py, requirements.txt, proper project structure

## ⚠️ Disclaimer

This tool is for **educational purposes only**. It's a teaching project demonstrating password security concepts. For production password validation, use established cryptographic libraries and never store passwords in plain text.

---

**Built for Cybersecurity Portfolio** | Python 3.8+ | MIT License
