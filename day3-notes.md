# Day 3 – Prompt Engineering Basics

Prompt engineering means giving GitHub Copilot clear instructions and enough context so that it can generate more relevant and useful code.

## 1. Comment-to-Code

### What it means

Comment-to-code means describing what we want the code to do in a comment and allowing GitHub Copilot to generate the code from that description.

### Example

# Function name: filterAndSort
# Function arguments: numbers (array)
# Return only numbers greater than 10, sorted in ascending order

Copilot can use these requirements to generate a function such as:


def filterAndSort(numbers):
    return sorted([num for num in numbers if num > 10])


### Key point

The more clearly we describe the requirements in the comment, the more useful the generated code can be.

---

## 2. Code-to-Comment

### What it means

Code-to-comment means giving Copilot existing code and asking it to generate comments that explain what the code does.

### Example

Given:

def get_unique_names(names):
    return list(set(name.strip().lower() for name in names)

Copilot can generate comments explaining that the function removes extra spaces, converts names to lowercase, removes duplicates, and returns the result as a list.

### Key point

This is useful when existing code is difficult to understand or does not have enough comments.

---

## 3. Type Hinting

### What it means

Type hinting means explicitly specifying the expected data types of parameters and return values.
This gives both developers and Copilot more context about the code.

### Example

def calculate_average(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)

Here:

* \`numbers: list[float]\` means numbers should be a list of decimal numbers.
* \`-> float\` means the function returns a decimal number.

### Key point

Type hints improve code readability and can help Copilot produce more accurate suggestions.

---

## 4. Regular Expressions

### What it means

Regular expressions (regex) are patterns used to search for, match, or extract specific text.
Copilot can help create regex patterns from examples or natural-language descriptions.

### Example

Suppose we want to extract email addresses from:

\`\`\`
Contact me at john@example.com or admin@test.org
\`\`\`

A regex such as:

\`\`\`
r'[\w.-]+@[\w.-]+\.\w+'
\`\`\`

can be used to find the email addresses.

Example:

import re

text = "Contact me at john@example.com or admin@test.org"
pattern = r'[\w.-]+@[\w.-]+\.\w+'
emails = re.findall(pattern, text)
print(emails)

Output:

['john@example.com', 'admin@test.org']

### Key point

Copilot can help create simple regex patterns, but complex regex should still be reviewed and verified by a developer.

---

## 5. Test Generation

### What it means

Copilot can generate tests when we clearly specify what should be tested.
Instead of simply asking for "unit tests", we can provide details such as the testing framework and the different valid and invalid inputs that should be tested.

### Example

Given:

def calculateDiscount(price, discount):
    return price - (price * discount / 100)

We can ask Copilot:

# Using pytest, generate tests for calculateDiscount.
# Test a normal discount, 0% discount, and 100% discount.

Copilot can then generate test cases based on these requirements.

### Key point

Being specific about the testing framework, inputs, and expected scenarios can result in more useful and comprehensive tests.
```