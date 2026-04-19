# 🔐 Password Strength Checker

A beginner-friendly Python tool that evaluates password strength, scores it across five security criteria, and gives you actionable suggestions to create safer passwords. Built as an educational cybersecurity project.

## 🎯 Features

- **5-Criteria Evaluation** — checks length, uppercase, lowercase, digits, and special characters
- **Smart Scoring System** — 0–6 point scale with Weak / Medium / Strong classifications
- **Visual Strength Bar** — instant at-a-glance indicator (`[████░░]`)
- **Improvement Suggestions** — tells you exactly what your password is missing
- **Common Password Detection** — flags passwords like `password123` that hackers try first
- **Interactive Mode** — keep checking passwords in a loop until you quit
- **Demo Mode** — see example outputs immediately without typing anything
- **Beginner-Friendly Code** — every function, regex, and concept is explained in comments

## 🚀 Quick Start

### Requirements

- Python 3.7 or higher
- No third-party libraries needed for `password_checker.py` — it uses only the built-in `re` module

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/password-strength-checker.git
cd password-strength-checker
```

### Run the program

```bash
# Interactive mode — keep checking passwords until you type 'quit'
python password_checker.py

# Demo mode — see example outputs immediately, no typing required
python password_checker.py --demo
```

---

## 📺 Example Output

### Interactive Mode

```text
====================================================
       🔐  Password Strength Checker
====================================================
  Type a password to check its strength.
  Type 'quit' to exit.
====================================================

  Enter password: cat

────────────────────────────────────────────────────
  Strength : ⚠️  WEAK
  Score    : 0/6  [░░░░░░]
────────────────────────────────────────────────────

  Suggestions to improve your password:
    •  Too short! Use at least 8 characters (you have 3)
    •  Add at least one uppercase letter (A–Z)
    •  Add at least one number (0–9)
    •  Add at least one special character (!@#$%^&* etc.)
```

```text
  Enter password: Hello123

────────────────────────────────────────────────────
  Strength : ⚡ MEDIUM
  Score    : 4/6  [████░░]
────────────────────────────────────────────────────

  Suggestions to improve your password:
    •  Add at least one special character (!@#$%^&* etc.)
```

```text
  Enter password: Secure@2024!

────────────────────────────────────────────────────
  Strength : ✅ STRONG
  Score    : 6/6  [██████]
────────────────────────────────────────────────────

  Great password! No suggestions — keep it safe.
```

### Common Password Detection

```text
  Enter password: password123

────────────────────────────────────────────────────
  Strength : ⚠️  WEAK
  Score    : 3/6  [███░░░]
────────────────────────────────────────────────────

  Suggestions to improve your password:
    •  This is a very common password — change it immediately!
    •  Add at least one uppercase letter (A–Z)
    •  Add at least one special character (!@#$%^&* etc.)
```

---

## 📋 Scoring System

| Score | Strength     | What it means                          |
|-------|--------------|----------------------------------------|
| 0 – 2 | **Weak**     | Missing most criteria — easy to crack  |
| 3 – 4 | **Medium**   | Decent, but missing one or two things  |
| 5 – 6 | **Strong**   | Meets all criteria — hard to crack     |

### How points are awarded

| Criterion                        | Points |
|----------------------------------|--------|
| At least 8 characters            | +1     |
| At least 12 characters (bonus)   | +1     |
| Contains uppercase letter (A–Z)  | +1     |
| Contains lowercase letter (a–z)  | +1     |
| Contains a digit (0–9)           | +1     |
| Contains a special character     | +1     |

> Common passwords are **always rated Weak** regardless of their score.

---

## 🔍 How the Code Works (Step by Step)

### 1. Individual check functions

Each rule is its own small function. This keeps the code clean and easy to test:

```python
def has_uppercase(password):
    # re.search() scans the string for the pattern [A-Z]
    # [A-Z] means: any single character from A to Z
    return bool(re.search(r"[A-Z]", password))

def has_special_character(password):
    pattern = r"[!@#$%^&*()\-_=+\[\]{};:'\",.<>?/\\|`~]"
    return bool(re.search(pattern, password))
```

### 2. Main check function

`check_password()` calls every rule function, builds up the score, and collects suggestions:

```python
result = check_password("Hello123")
# Returns a dict:
# {
#   "strength":    "Medium",
#   "score":       4,
#   "max_score":   6,
#   "suggestions": ["Add at least one special character (!@#$%^&* etc.)"],
#   "common":      False
# }
```

### 3. Common password detection

We use a Python `set` for O(1) instant lookup — it doesn't slow down no matter how many passwords are in the list:

```python
COMMON_PASSWORDS = {"password", "123456", "qwerty", ...}

def is_common_password(password):
    return password.lower() in COMMON_PASSWORDS
```

### 4. Entry point

```python
if __name__ == "__main__":
    main()   # Only runs when you execute: python password_checker.py
             # Skipped when another file imports this module
```

---

## 🔐 Security Concepts Covered

This project teaches you the following real-world cybersecurity concepts:

| Concept                   | Where it appears                                        |
|---------------------------|---------------------------------------------------------|
| Brute-force attacks       | Why length matters (more chars = more combinations)     |
| Dictionary attacks        | Common password list detection                          |
| Character set expansion   | Why mixing types makes passwords harder to crack        |
| OWASP guidelines          | Minimum length of 8, character diversity requirements   |
| Defense in depth          | Multiple independent checks rather than one rule        |

---

## 📁 Project Structure

```text
password-strength-checker/
│
├── password_checker.py          ← Start here! Beginner-friendly standalone file
│
├── src/                         ← Advanced version (class-based, CLI, importable)
│   ├── __init__.py
│   ├── password_checker.py      # Class-based core logic
│   └── cli.py                   # Full CLI with batch file support
│
├── tests/
│   └── test_password_checker.py # Unit tests (pytest)
│
├── requirements.txt
├── setup.py
└── README.md
```

### Which file should I use?

| File                          | Best for                                                |
|-------------------------------|---------------------------------------------------------|
| `password_checker.py` (root)  | Learning, experimenting, understanding the code         |
| `src/cli.py`                  | Checking passwords from the terminal with arguments     |

---

## 🧪 Running Tests

```bash
# Install pytest first
pip install pytest

# Run all tests
pytest tests/ -v
```

---

## 💡 Real-World Security Advice

- Use a **password manager** (Bitwarden, 1Password) to generate and store strong passwords
- Never reuse passwords across sites — one breach exposes all your accounts
- Enable **2-Factor Authentication (2FA)** wherever possible
- The best passwords are long, random, and unique — aim for 16+ characters

---

## 🤝 Contributing

Contributions are welcome! For major changes:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-improvement`)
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
