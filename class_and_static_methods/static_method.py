import re
from datetime import datetime


class StringUtils:
    """Tools for Strings"""

    @staticmethod
    def is_valid_email(email):
        """Email Validator"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    @staticmethod
    def is_valid_phone(phone):
        """Phone Validator"""
        pattern = r'^09\d{9}$'
        return re.match(pattern, phone) is not None

    @staticmethod
    def slugify(text):
        """Convert to Slug"""
        text = text.lower()
        text = re.sub(r'[^a-z0-9]+', '-', text)
        return text.strip("-")

    @staticmethod
    def truncate(text, length=50, suffix="..."):
        """Limit string length"""
        if len(text) <= length:
            return text
        return text[:length].rsplit(' ', 1)[0] + suffix


class MathUtils:
    """Tools for Mathematics"""

    @staticmethod
    def is_prime(num):
        """Prime?"""
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    @staticmethod
    def factorial(num):
        """Factorial"""
        if num <= 1:
            return 1
        return num * MathUtils.factorial(num - 1)


# ---------------------- String Utils ----------------------
# Email Validator
print(StringUtils.is_valid_email("Mohammad@gamil.com"))
print(StringUtils.is_valid_email("invalid"))

# Phone Validator
print(StringUtils.is_valid_phone("09123456789"))
print(StringUtils.is_valid_phone("912345678"))

# Slugify
print(StringUtils.slugify("Teach Python for Beginner"))

# Truncate
Text = "This Text is too long and must be short, Thank you, bye"
print(StringUtils.truncate(Text))

# ---------------------- Math Utils ----------------------
# Prime number
print(MathUtils.is_prime(13))
print(MathUtils.factorial(5))     
