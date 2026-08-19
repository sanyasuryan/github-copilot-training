# Import regular expression module
import re
# Define a list of allowed top-level domains (TLDs)
allowed_tlds = ['.com', '.org', '.net', '.edu', '.gov']
# Create a function that validates an email address using a regular expression
def validate_email(email):
    # Define a regular expression pattern for a valid email address
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    # Check if the email matches the pattern
    if re.match(pattern, email):
        # Extract the TLD from the email address
        tld = '.' + email.split('.')[-1]
        # Check if the TLD is in the list of allowed TLDs
        if tld in allowed_tlds:
            return True
        else:
            return False
    else:
        return False

# Check whether the email address has an allowed top-level domain
def has_allowed_tld(email):
    # Extract the TLD from the email address
    tld = '.' + email.split('.')[-1]
    # Check if the TLD is in the list of allowed TLDs
    return tld in allowed_tlds

# Create a function that detects duplicate email addresses in a list
def detect_duplicates(email_list):
    # Create a set to store unique email addresses
    unique_emails = set()
    # Create a list to store duplicate email addresses
    duplicates = []
    # Iterate through the list of email addresses
    for email in email_list:
        # Check if the email is already in the set of unique emails
        if email in unique_emails:
            # If it is, add it to the list of duplicates
            duplicates.append(email)
        else:
            # If it isn't, add it to the set of unique emails
            unique_emails.add(email)
    return duplicates

# Test the email validator with valid and invalid email addresses
if __name__ == "__main__":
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
        is_valid = validate_email(email)
        # Store the result of the TLD validation without overwriting the function
        has_allowed_tld_result = has_allowed_tld(email)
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
    duplicates = detect_duplicates(email_list)
    print(f"Duplicate emails: {duplicates}")