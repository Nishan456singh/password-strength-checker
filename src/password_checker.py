"""
Password Strength Checker
A tool to evaluate password strength and provide security recommendations.
"""

import re
from typing import Tuple, List


class PasswordChecker:
    """Evaluates password strength based on multiple security criteria."""

    # Scoring thresholds
    WEAK_THRESHOLD = 2
    MEDIUM_THRESHOLD = 4
    STRONG_THRESHOLD = 5

    # Requirements
    MIN_LENGTH = 8
    SPECIAL_CHARS = r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]"

    def __init__(self, password: str):
        """
        Initialize the password checker.

        Args:
            password: The password to evaluate
        """
        self.password = password
        self.score = 0
        self.feedback = []

    def check(self) -> Tuple[str, List[str], int]:
        """
        Check password strength and generate feedback.

        Returns:
            Tuple of (strength, feedback_list, score)
        """
        self._reset()
        self._evaluate_length()
        self._evaluate_uppercase()
        self._evaluate_lowercase()
        self._evaluate_digits()
        self._evaluate_special_chars()
        self._evaluate_common_patterns()

        strength = self._calculate_strength()
        return strength, self.feedback, self.score

    def _reset(self):
        """Reset score and feedback."""
        self.score = 0
        self.feedback = []

    def _evaluate_length(self):
        """Check password length."""
        if len(self.password) >= self.MIN_LENGTH:
            self.score += 1
        else:
            self.feedback.append(f"Use at least {self.MIN_LENGTH} characters")

        if len(self.password) >= 12:
            self.score += 1

        if len(self.password) >= 16:
            self.score += 1

    def _evaluate_uppercase(self):
        """Check for uppercase letters."""
        if re.search(r"[A-Z]", self.password):
            self.score += 1
        else:
            self.feedback.append("Add uppercase letter (A-Z)")

    def _evaluate_lowercase(self):
        """Check for lowercase letters."""
        if re.search(r"[a-z]", self.password):
            self.score += 1
        else:
            self.feedback.append("Add lowercase letter (a-z)")

    def _evaluate_digits(self):
        """Check for numbers."""
        if re.search(r"[0-9]", self.password):
            self.score += 1
        else:
            self.feedback.append("Add number (0-9)")

    def _evaluate_special_chars(self):
        """Check for special characters."""
        if re.search(self.SPECIAL_CHARS, self.password):
            self.score += 1
        else:
            self.feedback.append("Add special character (!@#$%^&* etc)")

    def _evaluate_common_patterns(self):
        """Check for common weak patterns."""
        common_patterns = [
            (r"(.)\1{2,}", "Avoid repeating characters (aaa, 111)"),
            (r"(012|123|234|345|456|567|678|789|890|abc|bcd|cde)", "Avoid sequential characters"),
            (r"^(password|admin|user|test|demo|123456)", "Avoid common passwords"),
        ]

        for pattern, message in common_patterns:
            if re.search(pattern, self.password.lower()):
                self.feedback.append(message)

    def _calculate_strength(self) -> str:
        """Calculate overall password strength."""
        if self.score <= self.WEAK_THRESHOLD:
            return "Weak"
        elif self.score <= self.MEDIUM_THRESHOLD:
            return "Medium"
        else:
            return "Strong"


def check_password(password: str) -> Tuple[str, List[str], int]:
    """
    Convenience function to check password strength.

    Args:
        password: Password to evaluate

    Returns:
        Tuple of (strength, feedback, score)
    """
    checker = PasswordChecker(password)
    return checker.check()
