"""
========================================================
  Password Strength Checker
  A beginner-friendly cybersecurity project in Python
========================================================

WHAT THIS PROGRAM DOES:
  - Takes a password as input from the user
  - Checks it against 5 security criteria using regex
  - Rates the password: Weak / Medium / Strong
  - Gives suggestions to make weak passwords better
  - Flags common passwords that hackers know instantly

HOW IT WORKS (high level):
  1. We define what a "good" password looks like (rules)
  2. We score each password based on how many rules it passes
  3. We decide the strength from the score
  4. We tell the user what they can improve

CONCEPTS YOU WILL LEARN:
  - Functions
  - Regular expressions (regex)
  - Lists
  - String methods
  - if/elif/else logic
"""

# ── Imports ───────────────────────────────────────────────────────────────────

import re  # The 're' module lets us use regular expressions (pattern matching)


# ── Common Passwords List ─────────────────────────────────────────────────────
# These are the most frequently used passwords in the world.
# Hackers use "dictionary attacks" — they simply try all of these first.
# If your password appears here it will be cracked in seconds.

COMMON_PASSWORDS = {
    "password", "password1", "password123",
    "123456", "12345678", "123456789", "1234567890",
    "111111", "000000", "qwerty", "qwerty123",
    "abc123", "letmein", "welcome", "iloveyou",
    "admin", "admin123", "root", "toor",
    "test", "test123", "user", "guest",
    "login", "master", "dragon", "monkey",
    "shadow", "sunshine", "princess", "football",
    "passw0rd", "pass@123", "p@ssword", "p@ssw0rd",
}


# ── Rule Definitions ──────────────────────────────────────────────────────────
# We define our rules as constants so they're easy to change later.
# Changing MIN_LENGTH from 8 to 12 here fixes it everywhere automatically.

MIN_LENGTH = 8        # NIST recommends at least 8 characters
STRONG_LENGTH = 12    # 12+ characters is considered strong
IDEAL_LENGTH = 16     # 16+ characters is very strong


# ── Core Check Functions ──────────────────────────────────────────────────────
# Each function below checks ONE specific rule.
# They each return True (rule passed) or False (rule failed).
# Small focused functions are easier to test and understand.

def has_minimum_length(password):
    """
    Rule 1: Password must be at least MIN_LENGTH (8) characters long.

    Why? Short passwords have fewer combinations, making them easy
    to crack with brute-force attacks. Every extra character multiplies
    the number of possible combinations astronomically.

    'len()' counts the number of characters in the string.
    """
    return len(password) >= MIN_LENGTH


def has_uppercase(password):
    """
    Rule 2: Password must contain at least one uppercase letter (A-Z).

    Why? Mixing uppercase and lowercase greatly increases the number
    of possible combinations, making brute-force attacks much harder.

    Regex pattern:  [A-Z]
      [A-Z]  →  any single character in the range A through Z
      re.search() scans the whole string and returns a match if found.
      If a match is found, it's "truthy" (evaluates to True).
      If no match, it returns None, which is "falsy" (evaluates to False).
    """
    return bool(re.search(r"[A-Z]", password))


def has_lowercase(password):
    """
    Rule 3: Password must contain at least one lowercase letter (a-z).

    Regex pattern:  [a-z]
      [a-z]  →  any single character in the range a through z
    """
    return bool(re.search(r"[a-z]", password))


def has_digit(password):
    """
    Rule 4: Password must contain at least one digit (0-9).

    Why? Including numbers means attackers cannot crack the password
    using letter-only wordlists.

    Regex pattern:  \\d
      \\d  →  any digit character (shorthand for [0-9])
    """
    return bool(re.search(r"\d", password))


def has_special_character(password):
    """
    Rule 5: Password must contain at least one special character.

    Why? Special characters massively expand the character set that
    must be searched, making brute-force attacks exponentially harder.

    Regex pattern:  [!@#$%^&*()_+=\\-\\[\\]{};':\",.<>/?\\\\|`~]
      The square brackets [ ] define a "character class" — match any
      ONE character that appears in the list.
    """
    pattern = r"[!@#$%^&*()\-_=+\[\]{};:'\",.<>?/\\|`~]"
    return bool(re.search(pattern, password))


def is_common_password(password):
    """
    Bonus check: Is the password in our list of well-known weak passwords?

    We convert to lowercase first so 'Password' matches 'password'.
    Using a Python 'set' (curly braces) makes this lookup O(1) — instant,
    no matter how large the list grows.
    """
    return password.lower() in COMMON_PASSWORDS


# ── Strength Calculator ───────────────────────────────────────────────────────

def calculate_strength(score):
    """
    Convert a numeric score into a human-readable strength label.

    Score ranges:
      0 – 2  →  Weak    (missing too many criteria)
      3 – 4  →  Medium  (good start, but could be better)
      5 – 6  →  Strong  (meets all criteria, well done!)

    Args:
        score (int): The password score between 0 and 6.

    Returns:
        str: One of "Weak", "Medium", or "Strong".
    """
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


# ── Main Check Function ───────────────────────────────────────────────────────

def check_password(password):
    """
    Run ALL checks on the password and produce a full report.

    This is the "brain" of the program — it calls every check function,
    accumulates the score, and collects improvement suggestions.

    Args:
        password (str): The password entered by the user.

    Returns:
        dict: A result dictionary with keys:
              - "strength"    : "Weak" / "Medium" / "Strong"
              - "score"       : int  (0 – 6)
              - "max_score"   : int  (6)
              - "suggestions" : list of improvement strings
              - "common"      : bool (True if it's a known bad password)
    """
    score = 0              # We'll add 1 for every rule the password passes
    suggestions = []       # We'll add advice for every rule it fails

    # ── Bonus Check First ──────────────────────────────────────────────────
    # Flag common passwords before scoring — they are always Weak
    # regardless of how many rules they technically pass.
    common = is_common_password(password)
    if common:
        suggestions.append("This is a very common password — change it immediately!")

    # ── Rule 1: Length ─────────────────────────────────────────────────────
    if has_minimum_length(password):
        score += 1
        # Reward longer passwords with bonus points
        if len(password) >= STRONG_LENGTH:   # 12+ chars
            score += 1
    else:
        suggestions.append(
            f"Too short! Use at least {MIN_LENGTH} characters "
            f"(you have {len(password)})"
        )

    # ── Rule 2: Uppercase ──────────────────────────────────────────────────
    if has_uppercase(password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter (A–Z)")

    # ── Rule 3: Lowercase ──────────────────────────────────────────────────
    if has_lowercase(password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter (a–z)")

    # ── Rule 4: Digit ──────────────────────────────────────────────────────
    if has_digit(password):
        score += 1
    else:
        suggestions.append("Add at least one number (0–9)")

    # ── Rule 5: Special Character ──────────────────────────────────────────
    if has_special_character(password):
        score += 1
    else:
        suggestions.append("Add at least one special character (!@#$%^&* etc.)")

    # Cap the score at 6 (in case bonuses push it over)
    score = min(score, 6)

    # Force common passwords to Weak regardless of score
    strength = "Weak" if common else calculate_strength(score)

    return {
        "strength":    strength,
        "score":       score,
        "max_score":   6,
        "suggestions": suggestions,
        "common":      common,
    }


# ── Display Function ──────────────────────────────────────────────────────────

def display_result(result):
    """
    Print the password strength report in a clear, readable format.

    Args:
        result (dict): The dictionary returned by check_password().
    """
    strength   = result["strength"]
    score      = result["score"]
    max_score  = result["max_score"]
    suggestion = result["suggestions"]

    # Visual strength bar — a quick at-a-glance indicator
    # Each filled block (█) represents a point scored.
    filled  = "█" * score
    empty   = "░" * (max_score - score)
    bar     = filled + empty

    # Pick a label decoration based on strength
    decorations = {
        "Weak":   "⚠️  WEAK",
        "Medium": "⚡ MEDIUM",
        "Strong": "✅ STRONG",
    }
    label = decorations.get(strength, strength)

    print()
    print("─" * 52)
    print(f"  Strength : {label}")
    print(f"  Score    : {score}/{max_score}  [{bar}]")
    print("─" * 52)

    if suggestion:
        print("\n  Suggestions to improve your password:")
        for tip in suggestion:
            print(f"    •  {tip}")
    else:
        print("\n  Great password! No suggestions — keep it safe.")

    print()


# ── Interactive Entry Point ───────────────────────────────────────────────────

def main():
    """
    The main loop of the program.

    Keeps asking for passwords until the user types 'quit'.
    This is called a REPL — Read, Evaluate, Print, Loop.
    """
    print("=" * 52)
    print("       🔐  Password Strength Checker")
    print("=" * 52)
    print("  Type a password to check its strength.")
    print("  Type 'quit' to exit.")
    print("=" * 52)

    while True:
        # Get input; strip() removes accidental leading/trailing spaces
        try:
            password = input("\n  Enter password: ").strip()
        except (KeyboardInterrupt, EOFError):
            # User pressed Ctrl+C or Ctrl+D — exit gracefully
            print("\n\n  Goodbye! Stay secure. 🔒")
            break

        if password.lower() == "quit":
            print("\n  Goodbye! Stay secure. 🔒\n")
            break

        if not password:
            print("  Please enter a password (it cannot be empty).")
            continue

        # Run the checks and show the result
        result = check_password(password)
        display_result(result)


# ── Demo / Example Outputs ────────────────────────────────────────────────────

def run_demo():
    """
    Show example outputs for a range of passwords.
    Run this to see how the program behaves without typing anything.
    """
    demo_passwords = [
        "cat",               # Too short, nothing good
        "password",          # Common password
        "Hello123",          # Missing special char
        "Secure@2024",       # Strong password
        "X#9kP!mQ2$vL",      # Very strong password
    ]

    print("=" * 52)
    print("         Demo: Example Passwords")
    print("=" * 52)

    for pwd in demo_passwords:
        # Mask the password so we don't reveal it in plain text
        masked = pwd[:2] + "*" * (len(pwd) - 2)
        print(f"\n  Password: {masked}  (length: {len(pwd)})")
        result = check_password(pwd)
        display_result(result)


# ── Script Entry Point ────────────────────────────────────────────────────────
# This block only runs when you execute THIS file directly:
#     python password_checker.py
#
# If another file imports this module, this block is skipped.
# That's what  if __name__ == "__main__":  means.

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        # Run:  python password_checker.py --demo
        run_demo()
    else:
        # Run:  python password_checker.py
        main()
