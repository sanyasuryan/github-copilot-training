```markdown
# Day 3 - Prompt Engineering Basics

Prompt engineering means giving GitHub Copilot clear instructions and enough context so it can generate more relevant and useful code.

## 1. Comment-to-Code

Describing what we want the code to do in a comment, and letting Copilot generate the code from that description.

```python
# Function name: filterAndSort
# Function arguments: numbers (array)
# Return only numbers greater than 10, sorted in ascending order
```

Copilot can use these requirements to generate a function like:

```python
def filterAndSort(numbers):
    return sorted([num for num in numbers if num > 10])
```

* The more clearly we describe the requirements in the comment, the more useful the generated code can be.

## 2. Code-to-Comment

Giving Copilot existing code and asking it to generate comments that explain what the code does.

```python
def get_unique_names(names):
    return list(set(name.strip().lower() for name in names))
```

Copilot can generate comments explaining that the function removes extra spaces, converts names to lowercase, removes duplicates, and returns the result as a list.

* Useful when existing code is hard to understand or doesn't have enough comments.

## 3. Type Hinting

Explicitly specifying the expected data types of parameters and return values, so Copilot (and other developers) have more context about the code.

```python
def calculate_average(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)
```

* `numbers: list[float]` means numbers should be a list of decimal numbers
* `-> float` means the function returns a decimal number
* Type hints improve readability and can help Copilot produce more accurate suggestions

## 4. Regular Expressions

Regex patterns are used to search for, match, or extract specific text. Copilot can help build regex from examples or plain-language descriptions.

Say we want to extract emails from:

```
Contact me at john@example.com or admin@test.org
```

```python
import re

text = "Contact me at john@example.com or admin@test.org"
pattern = r'[\w.-]+@[\w.-]+\.\w+'
emails = re.findall(pattern, text)
print(emails)
```

Output: `['john@example.com', 'admin@test.org']`

* Copilot can help with simple regex, but complex regex should still be reviewed by a developer.

## 5. Test Generation

Copilot can generate tests when we clearly specify what should be tested - the framework, and the valid/invalid inputs to cover, instead of just asking for "unit tests."

```python
def calculateDiscount(price, discount):
    return price - (price * discount / 100)
```

```python
# Using pytest, generate tests for calculateDiscount.
# Test a normal discount, 0% discount, and 100% discount.
```

* Being specific about the framework, inputs, and scenarios leads to more useful, comprehensive tests.
```