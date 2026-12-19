# Day 4: Functions, Default Args, `*args`, `**kwargs`

**Today's goal:** package your code into reusable blocks called **functions**. Every tool an AI agent uses is a function, so this is a key day. Time: about 1.5 to 2 hours.

Create `day4.py` and type out each example.

---

## Part 1: What is a function?

A function is a **named block of code** you can run whenever you want, like a recipe you write once and cook many times. You've already *used* functions: `print()`, `len()`, `input()`. Now you'll write your own.

```python
def greet():
    print("Hello!")
    print("Welcome to Python.")

greet()   # run it
greet()   # run it again
```

- `def` means "I'm defining a function."
- `greet` is the name (snake_case, like variables).
- `()` holds inputs (empty for now), then a colon, then an **indented body**.
- Defining a function does **nothing** until you **call** it with `greet()`.

### Parameters: giving a function input

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Asha")    # Hello, Asha!
greet("Ravi")    # Hello, Ravi!
```

`name` is a **parameter** (the placeholder). `"Asha"` is the **argument** (the actual value you pass in).

Multiple parameters:

```python
def add(a, b):
    print(a + b)

add(3, 4)   # 7
```

### `return`: giving a value back

`print` only *shows* something. `return` *hands a value back* so you can store and reuse it.

```python
def add(a, b):
    return a + b

result = add(3, 4)
print(result)            # 7
print(add(10, 5) * 2)    # 30
```

Compare:

```python
def add_print(a, b):
    print(a + b)

x = add_print(3, 4)   # prints 7
print(x)              # None  <- nothing was returned!
```

**Rule of thumb:** functions that *calculate* should `return`. Printing is usually done outside.

`return` also **ends** the function immediately:

```python
def check_age(age):
    if age < 18:
        return "minor"
    return "adult"      # only reached if the if-block didn't return

print(check_age(10))   # minor
print(check_age(30))   # adult
```

### Dry run: tracing a function call

```python
def square(n):
    return n * n

total = square(3) + square(4)
print(total)
```

| Step | What happens |
|---|---|
| 1 | `square(3)`: `n = 3`, returns `9` |
| 2 | `square(4)`: `n = 4`, returns `16` |
| 3 | `total = 9 + 16 = 25` |

**Predict the output:**

```python
def double(x):
    return x * 2

print(double(double(3)))
```

*Answer: `12`. The inner call gives `6`, then the outer doubles it.*

---

## Part 2: Positional vs keyword arguments

```python
def introduce(name, age, city):
    return f"{name}, {age}, from {city}"

# Positional: order matters
print(introduce("Asha", 25, "Pune"))

# Keyword: order doesn't matter, and it's self-documenting
print(introduce(city="Pune", name="Asha", age=25))

# Mixed: positional first, then keyword
print(introduce("Asha", city="Pune", age=25))
```

Keyword arguments make calls readable. You'll see them everywhere in API code, such as `requests.get(url, timeout=5)`.

---

## Part 3: Default arguments

A parameter can have a **default** value, used when the caller doesn't provide one.

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Asha"))              # Hello, Asha!
print(greet("Asha", "Namaste"))   # Namaste, Asha!
print(greet("Asha", greeting="Hi"))  # Hi, Asha!
```

**Rule:** parameters with defaults must come **after** those without.

```python
# def bad(greeting="Hello", name):   # SyntaxError
```

A realistic example, similar to what you'll write for APIs:

```python
def fetch_data(url, timeout=10, retries=3):
    print(f"Fetching {url} (timeout={timeout}s, retries={retries})")

fetch_data("https://example.com")
fetch_data("https://example.com", retries=5)
```

### The mutable default trap

Never use a list or dictionary as a default value:

```python
# BAD
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("a"))   # ['a']
print(add_item("b"))   # ['a', 'b']  <- surprise! The list is shared between calls
```

The default list is created **once** and reused. The fix:

```python
# GOOD
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("a"))   # ['a']
print(add_item("b"))   # ['b']
```

You'll see the `=None` pattern constantly in real code.

---

## Part 4: `*args`: any number of positional arguments

What if you don't know how many arguments will come?

```python
def total(*args):
    print(args)          # a tuple of everything passed
    return sum(args)

print(total(1, 2, 3))        # (1, 2, 3) then 6
print(total(10, 20))         # (10, 20) then 30
print(total())               # () then 0
```

`*args` **packs** all extra positional arguments into a tuple. The name `args` is a convention. The `*` is what matters.

```python
def show_names(*names):
    for name in names:
        print(f"- {name}")

show_names("Asha", "Ravi", "Meera")
```

### Unpacking with `*` when calling

The `*` also works in reverse: it **spreads** a list into separate arguments.

```python
nums = [1, 2, 3]
print(total(*nums))    # same as total(1, 2, 3)
```

---

## Part 5: `**kwargs`: any number of keyword arguments

```python
def show_profile(**kwargs):
    print(kwargs)        # a dictionary!
    for key, value in kwargs.items():
        print(f"{key}: {value}")

show_profile(name="Asha", age=25, city="Pune")
```

Output:
```
{'name': 'Asha', 'age': 25, 'city': 'Pune'}
name: Asha
age: 25
city: Pune
```

`**kwargs` packs extra keyword arguments into a **dictionary**. Likewise, `**` can spread a dictionary when calling:

```python
person = {"name": "Asha", "age": 25, "city": "Pune"}
print(introduce(**person))   # same as introduce(name="Asha", age=25, city="Pune")
```

This is how agents call tools: the AI model returns a dictionary of arguments, and the code runs `tool(**arguments)`.

### Combining everything

The required order is: normal params, then `*args`, then keyword/default params, then `**kwargs`.

```python
def example(a, b=2, *args, **kwargs):
    print(f"a={a}, b={b}, args={args}, kwargs={kwargs}")

example(1)                          # a=1, b=2, args=(), kwargs={}
example(1, 5, 6, 7, x=10, y=20)     # a=1, b=5, args=(6, 7), kwargs={'x': 10, 'y': 20}
```

**Predict the output:**

```python
def info(title, *tags, **meta):
    print(title, len(tags), len(meta))

info("Post", "ai", "python", author="Asha", year=2026)
```

*Answer: `Post 2 2`. Two extra positional args went into `tags`, and two keyword args went into `meta`.*

---

## Part 6: Scope: variables live inside functions

Variables created inside a function exist **only there**.

```python
def make_message():
    message = "hi"
    return message

make_message()
# print(message)   # NameError: message doesn't exist out here
```

A function can *read* outside variables, but it's best practice to pass things in as parameters and `return` results instead.

```python
tax_rate = 0.18

def add_tax(price):          # reads tax_rate from outside; OK for constants
    return price * (1 + tax_rate)

print(round(add_tax(100), 2))   # 118.0
```

---

## Part 7: Docstrings and good function habits

A **docstring** describes what a function does, in triple quotes right under `def`:

```python
def calculate_average(numbers):
    """Return the average of a list of numbers, or 0 if the list is empty."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

print(calculate_average([4, 8, 12]))   # 8.0
print(calculate_average([]))           # 0
```

Good habits:
- **One job per function.** `calculate_average` calculates; it doesn't print or ask for input.
- **Name it with a verb:** `get_user`, `save_notes`, `clean_text`.
- **Return values** instead of printing inside calculation functions.
- Handle edge cases (like the empty list above). Note how `if not numbers` uses truthy/falsy from Day 3.

### Functions can call other functions

```python
def clean_name(name):
    return " ".join(name.split()).title()

def make_greeting(name):
    return f"Welcome, {clean_name(name)}!"

print(make_greeting("  aSHA   sharma "))   # Welcome, Asha Sharma!
```

This "small pieces combined into bigger ones" style is exactly how you'll structure your three builds.

---

## Part 8: Common beginner mistakes

```python
# 1. Forgetting to call the function
def hello():
    return "hi"
print(hello)     # prints <function hello ...>, not "hi". Needs hello()

# 2. print instead of return
def add(a, b):
    print(a + b)     # result is lost. Use return

# 3. Forgetting return gives None
def get_double(x):
    x * 2            # calculated, then thrown away! Needs return

# 4. Wrong number of arguments
# add(1)             # TypeError: missing 1 required positional argument

# 5. Mutable default argument (see Part 3). Use None instead.
```

---

## Exercises

Create `day4_exercises.py`. Same habits as before: read the question twice, snake_case, spaces around operators, single quotes inside f-strings, proofread output text.

### Warm-up (easy)

1. Write `say_hello(name)` that **returns** `"Hello, <name>!"`. Call it with two names and print the results.
2. Write `is_even(n)` that returns `True` if `n` is even, else `False`. Test it with `4` and `7`.
3. Write `rectangle_area(width, height)` that returns the area. Print the area for `5, 3`.

### Practice (medium)

4. **Default arg:** write `power(base, exponent=2)` that returns `base ** exponent`. Test `power(5)`, `power(2, 10)`, and `power(exponent=3, base=4)`.
5. **Grade function:** turn your Day 3 grade logic into `get_grade(score)` that **returns** `"A"`, `"B"`, `"C"`, or `"F"`. Then loop over `{"Asha": 92, "Ravi": 76, "Meera": 58, "Karan": 85}` and print `Asha: 92 (Grade A)` using your function.
6. **`*args`:** write `average(*numbers)` that returns the average, or `0` if no numbers are given. Test `average(2, 4, 6)` and `average()`.

### Challenge (stretch)

7. **Text cleaner:** write `clean_text(text, uppercase=False)` that strips extra spaces (use `" ".join(text.split())`) and returns it in title case, or in uppercase if `uppercase=True`. Test both modes with `"  hello    agentic   world "`.
8. **`**kwargs`:** write `build_user(name, **extra)` that returns a dictionary with `"name"` plus all the extra keyword arguments. For example, `build_user("Asha", age=25, city="Pune")` returns `{'name': 'Asha', 'age': 25, 'city': 'Pune'}`. *Hint: start with `user = {"name": name}`, then use `user.update(extra)`.*
9. **Mini tool-runner (agent preview):** given the functions and dictionary below, call the right function using `**`:
   ```python
   def add(a, b):
       return a + b

   def multiply(a, b):
       return a * b

   tools = {"add": add, "multiply": multiply}

   request = {"tool": "multiply", "arguments": {"a": 6, "b": 7}}
   ```
   Write code that looks up the function in `tools` using `request["tool"]`, calls it with `**request["arguments"]`, and prints `42`. Then change the request to use `"add"` and confirm it prints the sum. *(Yes, functions can be stored in dictionaries. This is exactly how agents choose tools.)*

---

## Recap

- `def name(params):` defines a function, and `name(args)` calls it. Nothing runs until you call it.
- `return` hands a value back (and ends the function). No `return` means `None`.
- **Default args** (`timeout=10`) make parameters optional. Never use `[]` or `{}` as a default; use `None`.
- `*args` collects extra positional arguments into a **tuple**. `**kwargs` collects extra keyword arguments into a **dict**.
- `f(*list)` and `f(**dict)` spread values into arguments when calling.
- Keep functions small, named with verbs, and focused on one job.

**Why this matters for agents:** an agent's "tools" are functions. The model replies with a tool name and a dictionary of arguments, and your code does `tools[name](**arguments)`. You'll do exactly that in Q9.
