# Refactoring & Test Patterns

## Refactoring Patterns

### 1. Extract Method

**Description**
Move a block of code into a separate method or function to improve readability and reusability.

**Benefits**
- Improves readability
- Reduces duplicate code
- Makes maintenance easier

**Example**

Before:

```python
total = 0
for item in cart:
    total += item.price
print(total)
```

After:

```python
def calculate_total(cart):
    return sum(item.price for item in cart)

print(calculate_total(cart))
```

---

### 2. Rename Variable

**Description**
Rename variables to make their purpose clearer.

**Example**

Before:

```python
x = customer.getAge()
```

After:

```python
customer_age = customer.getAge()
```

**Benefits**
- Makes code self-explanatory
- Easier for other developers to understand

---

### 3. Remove Duplicate Code

**Description**
Replace repeated code with a reusable function.

**Example**

Before:

```python
print("Welcome " + user1)
print("Welcome " + user2)
```

After:

```python
def greet(name):
    print("Welcome " + name)

greet(user1)
greet(user2)
```

**Benefits**
- Less repetition
- Easier maintenance
- Fewer bugs

---

# Test Writing Patterns

## 1. Arrange – Act – Assert (AAA)

**Description**
Organize tests into three steps:
- Arrange: Set up the test data.
- Act: Execute the code.
- Assert: Verify the result.

**Example**

```python
def test_add():
    a = 2
    b = 3

    result = a + b

    assert result == 5
```

---

## 2. Test Edge Cases

**Description**
Test unusual or boundary inputs to ensure the code behaves correctly.

**Example**

```python
assert factorial(0) == 1
```

**Benefit**
Catches bugs that occur only at the limits of valid input.

---

## 3. One Assertion Per Test

**Description**
Each test should verify one specific behavior.

**Example**

```python
def test_login():
    assert login("admin", "password")
```

**Benefits**
- Easier debugging
- Clear test failures
- Better maintainability