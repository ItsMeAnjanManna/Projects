# Day 1: Setup, Variables, Data Types, Strings

**Today's goal:** run your first script and learn how Python stores and manipulates text and numbers. Time: about 1.5 to 2 hours.

---

## Part 1: Setup (10 minutes)

1. Create a folder on your computer called `python-agentic`.
2. Open it in VS Code (**File → Open Folder**).
3. Create a file called `day1.py` inside it.
4. Type this in:

```python
print("Hello, Agentic AI!")
```

5. Open the VS Code terminal (**Terminal → New Terminal**) and run:

```bash
python day1.py
```

(On Mac/Linux you may need `python3 day1.py`.)

You should see `Hello, Agentic AI!`. You just ran your first program. For the rest of today, write each example in `day1.py` (or a new file per section) and run it the same way.

---

## Part 2: Variables

A **variable** is a labeled box that holds a value. You create one with `=`.

```python
name = "Asha"
age = 25
height = 5.6

print(name)
print(age)
print(height)
```

You can change what's in the box at any time:

```python
score = 10
print(score)   # 10

score = 20
print(score)   # 20

score = score + 5
print(score)   # 25
```

**Naming rules:**
- Use letters, numbers, and underscores, and don't start with a number.
- Use `snake_case` by convention: `user_name`, not `userName`.
- Names are case-sensitive: `Age` and `age` are different variables.

```python
user_name = "Ravi"     # good
total_price = 99.5     # good
# 2nd_place = "Sam"    # ERROR: can't start with a number
```

**Predict the output:**

```python
a = 5
b = a
a = 10
print(a, b)
```

*Answer: `10 5`. `b` got a copy of the value 5 and wasn't affected when `a` changed.*

---

## Part 3: Data Types

Every value has a **type**. The four basic ones:

| Type | Meaning | Example |
|---|---|---|
| `int` | whole number | `42` |
| `float` | decimal number | `3.14` |
| `str` | text | `"hello"` |
| `bool` | True or False | `True` |

There's also `None`, which means "no value" and shows up constantly in API work.

```python
age = 25
price = 19.99
city = "Pune"
is_student = True
nothing = None

print(type(age))         # <class 'int'>
print(type(price))       # <class 'float'>
print(type(city))        # <class 'str'>
print(type(is_student))  # <class 'bool'>
print(type(nothing))     # <class 'NoneType'>
```

### Math with numbers

```python
print(10 + 3)    # 13   addition
print(10 - 3)    # 7    subtraction
print(10 * 3)    # 30   multiplication
print(10 / 3)    # 3.3333333333333335  division (always a float)
print(10 // 3)   # 3    floor division (drops the decimal)
print(10 % 3)    # 1    remainder
print(10 ** 3)   # 1000 power
```

### Comparisons give booleans

```python
print(5 > 3)       # True
print(5 == 5)      # True  (== checks equality; = assigns)
print(5 != 5)      # False
print("a" == "A")  # False
```

### Converting between types

Input from users and APIs often arrives as the wrong type, so conversion matters.

```python
age_text = "25"
age_number = int(age_text)
print(age_number + 1)   # 26

print(float("3.5"))     # 3.5
print(str(100))         # "100"
print(int(7.9))         # 7  (cuts off, doesn't round)
```

**Predict the output:**

```python
print("5" + "3")
print(5 + 3)
print(int("5") + int("3"))
```

*Answer: `53`, `8`, `8`. Adding strings joins them; adding numbers does math.*

---

## Part 4: Strings

A string is text inside quotes (single or double both work).

```python
greeting = "Hello"
language = 'Python'

print(greeting + " " + language)   # Hello Python  (concatenation)
print("ha" * 3)                    # hahaha
print(len(greeting))               # 5  (number of characters)
```

### f-strings: the best way to mix variables into text

Put an `f` before the quote and variables inside `{}`:

```python
name = "Asha"
age = 25

print(f"My name is {name} and I am {age} years old.")
print(f"Next year I will be {age + 1}.")

price = 19.987
print(f"Price: {price:.2f}")   # Price: 19.99  (2 decimal places)
```

You'll use f-strings constantly, for example to build API URLs.

### Indexing: grabbing single characters

Positions start at **0**, not 1.

```python
word = "Python"
#       P y t h o n
#       0 1 2 3 4 5
#      -6-5-4-3-2-1   (negative counts from the end)

print(word[0])    # P
print(word[3])    # h
print(word[-1])   # n
```

### Slicing: grabbing a chunk

`word[start:stop]` includes `start` but **excludes** `stop`.

```python
print(word[0:2])   # Py
print(word[2:])    # thon
print(word[:3])    # Pyt
print(word[::-1])  # nohtyP  (reversed!)
```

### Useful string methods

```python
text = "  Hello, World  "

print(text.lower())            # "  hello, world  "
print(text.upper())            # "  HELLO, WORLD  "
print(text.strip())            # "Hello, World"  (removes outer spaces)
print(text.replace("World", "Python"))
print(text.strip().split(","))  # ['Hello', ' World']

email = "asha@example.com"
print(email.startswith("asha"))   # True
print("@" in email)               # True
print(email.find("@"))            # 4
print(email.count("a"))           # 3
```

Note that methods **return a new string**. Strings can't be changed in place:

```python
s = "hello"
s.upper()
print(s)        # hello  (unchanged!)

s = s.upper()
print(s)        # HELLO  (you must reassign)
```

### Multi-line strings and escapes

```python
poem = """Roses are red,
Violets are blue."""
print(poem)

print("She said \"hi\"")   # backslash escapes a quote
print("Line1\nLine2")      # \n = new line
print("Col1\tCol2")        # \t = tab
```

### Getting user input

`input()` always returns a **string**:

```python
name = input("What's your name? ")
print(f"Nice to meet you, {name}!")

age = int(input("How old are you? "))
print(f"In 10 years you'll be {age + 10}.")
```

**Predict the output:**

```python
s = "agentic ai"
print(s.title())
print(s[0:7].upper())
print(len(s))
```

*Answer: `Agentic Ai`, `AGENTIC`, `10`.*

---

## Part 5: Common beginner mistakes

```python
# 1. Mixing types
print("Age: " + 25)          # TypeError! Fix: f"Age: {25}" or "Age: " + str(25)

# 2. Using = instead of ==
# if x = 5:                  # SyntaxError. Use ==

# 3. Forgetting quotes
# print(Hello)               # NameError: Python thinks Hello is a variable

# 4. Indentation errors: Python cares about leading spaces (more on Day 3)
```

When you hit an error, **read the last line of the message first.** It tells you the error type and usually the problem.

---

## Exercises

Create `day1_exercises.py` and do them in order. Try each yourself before asking for help.

### Warm-up (easy)

1. Create variables for your `name`, `age`, and `city`. Print: `My name is ___, I am ___ years old and I live in ___.` using an f-string.
2. Ask the user for two numbers using `input()`, then print their sum, difference, product, and division result.
3. Print `type()` of: `42`, `4.2`, `"42"`, `True`, `None`.

### Practice (medium)

4. **Tip calculator:** ask for a bill amount and a tip percentage (like `15`). Print the tip and the total, both to 2 decimal places.
5. **Name formatter:** ask for a full name in any messy format, such as `"  aSHA   sharma "`. Print it cleaned up in title case (`Asha Sharma`) with no extra outer spaces. Also print how many characters the cleaned name has.
6. **Email checker:** given `email = "  Asha.Sharma@Example.COM "`, print the cleaned lowercase version, the username part (before `@`), and the domain part (after `@`). *Hint: `.strip()`, `.lower()`, `.split("@")`.*

### Challenge (stretch)

7. **Palindrome check:** ask for a word and print `True` or `False` depending on whether it reads the same backwards (ignore upper/lowercase). `"Level"` → `True`. *Hint: slicing with `[::-1]`.*
8. **Mini report:** ask for a user's name, age, and favorite programming language, then print a neat multi-line profile using a triple-quoted f-string, with the name in uppercase and the year they were born (approximate, based on 2026).

---

## Recap

- Variables store values; `=` assigns, `==` compares.
- Core types: `int`, `float`, `str`, `bool`, `None`. Use `type()` to check and `int()`/`float()`/`str()` to convert.
- Strings support indexing `[0]`, slicing `[1:4]`, and methods like `.lower()`, `.strip()`, `.split()`, `.replace()`.
- f-strings (`f"Hello {name}"`) are the cleanest way to build text.
- `input()` always returns a string.

**Why this matters for agents:** API URLs are strings, API responses arrive as text you'll clean and convert, and prompts you send to AI models are strings built with f-strings.
