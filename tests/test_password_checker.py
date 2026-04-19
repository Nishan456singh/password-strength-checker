"""
Unit tests for the password strength checker.
"""

import pytest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from password_checker import PasswordChecker, check_password


class TestPasswordChecker:
    """Test suite for PasswordChecker class."""

    def test_weak_password_too_short(self):
        """Test that short passwords are marked as weak."""
        strength, feedback, score = check_password("pass")
        assert strength == "Weak"
        assert any("8 characters" in f for f in feedback)

    def test_weak_password_no_uppercase(self):
        """Test that passwords without uppercase are penalized."""
        strength, feedback, score = check_password("password123!")
        assert any("uppercase" in f.lower() for f in feedback)

    def test_weak_password_no_lowercase(self):
        """Test that passwords without lowercase are penalized."""
        strength, feedback, score = check_password("PASSWORD123!")
        assert any("lowercase" in f.lower() for f in feedback)

    def test_weak_password_no_digits(self):
        """Test that passwords without digits are penalized."""
        strength, feedback, score = check_password("Password!")
        assert any("number" in f.lower() for f in feedback)

    def test_weak_password_no_special_chars(self):
        """Test that passwords without special characters are penalized."""
        strength, feedback, score = check_password("Password123")
        assert any("special character" in f.lower() for f in feedback)

    def test_medium_strength_password(self):
        """Test a medium-strength password."""
        strength, feedback, score = check_password("Pass123!")
        assert strength == "Medium"
        assert score >= 3

    def test_strong_password(self):
        """Test a strong password."""
        strength, feedback, score = check_password("MySecurePass123!")
        assert strength == "Strong"
        assert score >= 5

    def test_very_strong_password(self):
        """Test a very strong password."""
        strength, feedback, score = check_password("MyV3ry$tr0ng&P@ssw0rd!")
        assert strength == "Strong"
        assert score > 5

    def test_repeating_characters_warning(self):
        """Test that repeating characters generate a warning."""
        strength, feedback, score = check_password("Passs123!")
        assert any("repeating" in f.lower() for f in feedback)

    def test_sequential_characters_warning(self):
        """Test that sequential characters generate a warning."""
        strength, feedback, score = check_password("Pass123abc!")
        assert any("sequential" in f.lower() for f in feedback)

    def test_common_password_warning(self):
        """Test that common passwords generate a warning."""
        strength, feedback, score = check_password("Password123!")
        assert any("common" in f.lower() for f in feedback)

    def test_empty_password(self):
        """Test handling of empty password."""
        strength, feedback, score = check_password("")
        assert strength == "Weak"
        assert score == 0

    def test_special_characters_support(self):
        """Test various special characters."""
        special_passwords = [
            "Pass@123",
            "Pass#123",
            "Pass$123",
            "Pass%123",
            "Pass^123",
            "Pass&123",
            "Pass*123",
        ]
        for password in special_passwords:
            strength, feedback, score = check_password(password)
            assert not any("special character" in f.lower() for f in feedback)

    def test_password_with_spaces(self):
        """Test password with spaces."""
        strength, feedback, score = check_password("Pass 123!")
        # Spaces should not break the checker
        assert isinstance(strength, str)

    def test_unicode_characters(self):
        """Test password with unicode characters."""
        strength, feedback, score = check_password("Pässwörd123!")
        assert isinstance(strength, str)
        assert isinstance(feedback, list)

    def test_score_calculation(self):
        """Test that scores are calculated correctly."""
        passwords_and_expected_scores = [
            ("a", 0),  # Too short, no uppercase, no digits, no special
            ("A1a!", 2),  # 8+ chars (no), uppercase (yes), lowercase (yes), digits (yes), special (yes)
            ("Aa1!", 2),  # 8+ chars (no), uppercase, lowercase, digit, special
            ("Password1!", 4),  # 8+ chars (yes), uppercase, lowercase, digit, special
        ]
        for password, expected_min_score in passwords_and_expected_scores:
            strength, feedback, score = check_password(password)
            assert score >= expected_min_score or password == "a"


class TestConvenienceFunction:
    """Test the convenience function."""

    def test_check_password_returns_tuple(self):
        """Test that check_password returns a tuple."""
        result = check_password("Test123!")
        assert isinstance(result, tuple)
        assert len(result) == 3

    def test_check_password_returns_correct_types(self):
        """Test that check_password returns correct types."""
        strength, feedback, score = check_password("Test123!")
        assert isinstance(strength, str)
        assert isinstance(feedback, list)
        assert isinstance(score, int)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
