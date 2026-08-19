# Day 6 – Email Validator
## Assignment 1 – Inline Suggestions Warm-Up

This assignment used GitHub Copilot inline suggestions, Tab/cycling suggestions, and comment-driven code generation to build an email validator in Python.

## Prompts Used

I used comments in the Python file as prompts for GitHub Copilot's inline suggestions.

### 1. Importing the required module

Prompt:

# Import regular expression module

This prompt was used to generate the import for Python's `re` module, which is required for regular expression matching.

### 2. Defining allowed TLDs

Prompt:

# Define a list of allowed top-level domains (TLDs)

This prompt generated a list of allowed domains:

`.com`, `.org`, `.net`, `.edu`, and `.gov`.

### 3. Creating email validation

Prompt:

# Create a function that validates an email address using a regular expression

This prompted Copilot to generate the `validate_email()` function.

I then used the following comment to guide the regular expression:

# Define a regular expression pattern for a valid email address

The function checks the email format and then checks whether its TLD is in the allowed TLD list.

### 4. Checking the TLD

Prompt:

# Check whether the email address has an allowed top-level domain

This prompted Copilot to generate the `has_allowed_tld()` function, which extracts the TLD and checks it against the allowed list.

### 5. Detecting duplicates

Prompt:

# Create a function that detects duplicate email addresses in a list

This prompted Copilot to generate the `detect_duplicates()` function.

Additional comments guided the implementation:

# Create a set to store unique email addresses

# Create a list to store duplicate email addresses

The function uses a set to track emails that have already appeared and adds repeated emails to the duplicates list.

### 6. Testing the program

Prompt:

# Test the email validator with valid and invalid email addresses

This was used to generate test cases for valid and invalid email addresses.

I also used:

# Test duplicate detection with a list containing duplicate email addresses

to generate a test list containing a duplicate email.

## Result

The program was successfully tested. It correctly validated the allowed TLDs, rejected `user@example.invalid`, and detected `user@example.com` as a duplicate.

The exercise demonstrated how comments can be used as prompts to guide GitHub Copilot's inline code suggestions.
