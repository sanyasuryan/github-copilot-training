# Import regular expression module
import re


class EmailValidator:
    """Validate email addresses and detect duplicates."""

    allowed_tlds = {'.com', '.org', '.net', '.edu', '.gov'}
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    def validate_email(self, email):
        """Validate an email address using a regular expression and TLD check."""
        return bool(re.match(self.email_pattern, email)) and self.has_allowed_tld(email)

    def has_allowed_tld(self, email):
        """Return whether an email address has an allowed top-level domain."""
        tld = '.' + email.split('.')[-1]
        return tld in self.allowed_tlds

    def detect_duplicates(self, email_list):
        """Return repeated email addresses in the order they are encountered."""
        unique_emails = set()
        duplicates = []
        for email in email_list:
            if email in unique_emails:
                duplicates.append(email)
            unique_emails.add(email)
        return duplicates

# Test the email validator with valid and invalid email addresses
if __name__ == "__main__":
    validator = EmailValidator()

    # Define a list of test email addresses
    test_emails = [
        "user@example.com",
        "user@example.org",
        "user@example.net",
        "user@example.edu",
        "user@example.gov",
        "user@example.invalid"
    ]

    # Test the email validator
    for email in test_emails:
        is_valid = validator.validate_email(email)
        # Store the result of the TLD validation without overwriting the function
        has_allowed_tld_result = validator.has_allowed_tld(email)
        print(f"Email: {email}")
        print(f"Valid: {is_valid}")
        # Print whether the email has an allowed TLD
        print(f"Has allowed TLD: {has_allowed_tld_result}")
        print()

    # Test duplicate detection with a list containing duplicate email addresses
    email_list = [
            "user@example.com", 
            "user@example.com", 
            "user@example.org"
        ]
    duplicates = validator.detect_duplicates(email_list)
    print(f"Duplicate emails: {duplicates}")