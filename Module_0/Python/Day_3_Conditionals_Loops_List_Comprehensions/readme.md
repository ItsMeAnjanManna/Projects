# Day 3: Conditionals, Loops, List Comprehensions

**Today's goal:** make your programs *decide* (conditionals) and *repeat* (loops). Your Day 2 dry-run skill pays off here, because every loop today can be traced the same way. Time: about 1.5 to 2 hours.

Create `day3.py` and type out each example.

*(Your Day 2 confidence-check answers are still welcome. Send them whenever you like and I'll check them alongside today's work.)*

---

## Part 1: Conditionals (`if` / `elif` / `else`)

A conditional runs code **only if** something is true, like "if it's raining, take an umbrella."

```python
age = 20

if age >= 18:
    print("You can vote.")
else:
    print("Too young to vote.")
```

Two rules matter here:
- The line ends with a **colon** `:`
- The code that belongs to the `if` is **indented** (4 spaces). Python uses indentation to know which lines belong together.

### Multiple branches with `elif`

Python checks from the top and runs the **first** branch that's true, then skips the rest.

```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Score {score} -> Grade {grade}")   # Score 85 -> Grade B
```

### Combining conditions: `and`, `or`, `not`

```python
age = 25
has_ticket = True

print(age >= 18 and has_ticket)   # True  (both must be true)
print(age < 18 or has_ticket)     # True  (at least one must be true)
print(not has_ticket)             # False (flips it)

# Python lets you chain comparisons
x = 7
print(5 < x < 10)   # True
```

### The `in` operator

```python
email = "asha@example.com"
allowed_roles = ["admin", "editor"]

if "@" in email:
    print("Looks like an email.")

role = "viewer"
if role not in allowed_roles:
    print("Access denied.")
```

### Truthy and falsy (important for API work)

Python treats some values as "false" inside an `if`, even though they aren't the boolean `False`:

| Falsy (counts as False) | Truthy (counts as True) |
|---|---|
| `0`, `0.0` | any other number |
| `""` (empty string) | any non-empty string |
| `[]`, `{}`, `set()` | any non-empty collection |
| `None` | everything else |

```python
results = []

if results:
    print("Got results.")
else:
    print("No results found.")   # this runs, because [] is falsy
```

Checking `if results:` is how you'll test whether an API returned any data.

### Checking for `None`

Use `is None` rather than `== None`:

```python
data = None
if data is None:
    print("Nothing came back.")
```

**Predict the output:**

```python
n = 15

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)
```

*Answer: `FizzBuzz`. The first condition is true, so the others are skipped. If you put the `n % 3` check first, you'd get `Fizz` instead, because **order matters** in `elif` chains.*

---

## Part 2: Loops

### `for` loops

A `for` loop repeats code once for each item in a collection. You saw it in Day 2's word counter.

```python
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(f"I like {fruit}")
```

Output:
```
I like apple
I like banana
I like cherry
```

Strings are loopable too:

```python
for letter in "cat":
    print(letter)   # c, then a, then t
```

### `range()`: looping a set number of times

```python
for i in range(5):
    print(i)          # 0 1 2 3 4  (starts at 0, stops BEFORE 5)

for i in range(1, 6):
    print(i)          # 1 2 3 4 5

for i in range(0, 10, 2):
    print(i)          # 0 2 4 6 8  (step of 2)
```

Same rule as slicing: the stop value is **excluded**.

### The accumulator pattern

You start with an empty "container" and build it up each round. You already did this in Day 2 Q7.

```python
total = 0
for n in range(1, 5):
    total += n
print(total)   # 10
```

**Dry run it** (play the computer):

| Round | `n` | `total` after |
|---|---|---|
| start | | 0 |
| 1 | 1 | 1 |
| 2 | 2 | 3 |
| 3 | 3 | 6 |
| 4 | 4 | 10 |

Another example builds a list instead of a number:

```python
names = ["asha", "ravi", "meera"]
capitalized = []

for name in names:
    capitalized.append(name.title())

print(capitalized)   # ['Asha', 'Ravi', 'Meera']
```

### `enumerate()`: when you need the position too

```python
fruits = ["apple", "banana", "cherry"]

for position, fruit in enumerate(fruits, start=1):
    print(f"{position}. {fruit}")
```

Output:
```
1. apple
2. banana
3. cherry
```

This is how you'll print numbered notes in your Notes app.

### Looping over dictionaries

```python
scores = {"Asha": 88, "Ravi": 72}

for name, score in scores.items():
    print(f"{name}: {score}")
```

And over a list of dictionaries (the shape of most API data):

```python
users = [
    {"name": "Asha", "age": 25},
    {"name": "Ravi", "age": 17},
    {"name": "Meera", "age": 30},
]

for user in users:
    if user["age"] >= 18:
        print(f"{user['name']} is an adult")
    else:
        print(f"{user['name']} is a minor")
```

Here a conditional sits **inside** a loop. Notice the second level of indentation.

### `while` loops: repeat until something changes

A `for` loop runs once per item. A `while` loop runs **as long as a condition is true**.

```python
count = 3

while count > 0:
    print(count)
    count -= 1

print("Liftoff!")
```

Output: `3`, `2`, `1`, `Liftoff!`

Dry run:

| Check | `count` | `count > 0`? | Action |
|---|---|---|---|
| 1 | 3 | True | print 3, count becomes 2 |
| 2 | 2 | True | print 2, count becomes 1 |
| 3 | 1 | True | print 1, count becomes 0 |
| 4 | 0 | False | loop ends |

**Danger:** if nothing inside the loop changes the condition, it runs **forever**. If that happens, press `Ctrl + C` in the terminal to stop it.

```python
# DON'T run this: count never changes, so it never ends
# count = 3
# while count > 0:
#     print(count)
```

### `break` and `continue`

- `break` exits the loop immediately.
- `continue` skips to the next round.

```python
for n in range(1, 10):
    if n == 3:
        continue      # skip 3
    if n == 6:
        break         # stop completely at 6
    print(n)          # prints 1 2 4 5
```

### A realistic `while` pattern: validating input

```python
while True:
    answer = input("Type 'yes' or 'no': ").lower().strip()
    if answer in ["yes", "no"]:
        break
    print("Invalid input, try again.")

print(f"You chose: {answer}")
```

`while True` loops forever **until** `break` runs. This is a very common pattern for menus. Your Notes app will use it.

**Why agents care:** an AI agent is, at its heart, a `while` loop: "keep going until the task is done." You'll also use loops to **retry** failed API calls:

```python
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    attempts += 1
    print(f"Attempt {attempts}...")
    success = (attempts == 3)   # pretend it works on the 3rd try
    if success:
        print("Worked!")
        break
else:
    print("Gave up.")
```

(A `while` loop can have an `else` that runs only if the loop finished *without* hitting `break`. Don't worry if it feels odd, since it's rarely needed.)

**Predict the output:**

```python
for i in range(1, 6):
    if i % 2 == 0:
        continue
    print(i, end=" ")
```

*Answer: `1 3 5`. Even numbers are skipped by `continue`. The `end=" "` keeps everything on one line separated by spaces.*

---

## Part 3: List Comprehensions

A list comprehension is a **one-line shortcut for building a list with a loop**.

The long way (you already know this):

```python
squares = []
for n in range(1, 6):
    squares.append(n ** 2)
print(squares)   # [1, 4, 9, 16, 25]
```

The comprehension way:

```python
squares = [n ** 2 for n in range(1, 6)]
print(squares)   # [1, 4, 9, 16, 25]
```

### How to read it

```python
[  n ** 2   for n in range(1, 6)  ]
#  ^ what to put in the list   ^ the loop
```

Read it as: *"give me `n ** 2` for each `n` in `range(1, 6)`."*

### Adding a filter with `if`

```python
evens = [n for n in range(1, 11) if n % 2 == 0]
print(evens)   # [2, 4, 6, 8, 10]
```

Pattern: `[what for item in collection if condition]`

### More examples

```python
names = ["asha", "ravi", "meera"]

print([name.upper() for name in names])        # ['ASHA', 'RAVI', 'MEERA']
print([len(name) for name in names])           # [4, 4, 5]
print([name for name in names if "a" in name]) # ['asha', 'ravi', 'meera']
```

**With a list of dictionaries (very common with APIs):**

```python
users = [
    {"name": "Asha", "age": 25},
    {"name": "Ravi", "age": 17},
    {"name": "Meera", "age": 30},
]

all_names = [user["name"] for user in users]
print(all_names)    # ['Asha', 'Ravi', 'Meera']

adult_names = [user["name"] for user in users if user["age"] >= 18]
print(adult_names)  # ['Asha', 'Meera']
```

### Dictionary comprehensions (a quick bonus)

Same idea, with `{key: value for ...}`:

```python
names = ["asha", "ravi", "meera"]
name_lengths = {name: len(name) for name in names}
print(name_lengths)   # {'asha': 4, 'ravi': 4, 'meera': 5}
```

### When NOT to use a comprehension

If it gets long or confusing, use a normal loop. Readable beats clever.

```python
# Too clever. Use a regular loop instead.
# result = [x.strip().lower() for x in data if x and len(x) > 3 and "@" in x]
```

**Predict the output:**

```python
words = ["python", "ai", "web", "agent"]
print([w.upper() for w in words if len(w) > 2])
```

*Answer: `['PYTHON', 'WEB', 'AGENT']`. `"ai"` has 2 letters, so the filter drops it.*

---

## Part 4: Common beginner mistakes

```python
# 1. = instead of == in a condition
# if age = 18:        # SyntaxError. Use ==

# 2. Forgetting the colon
# if age > 18         # SyntaxError. Needs :

# 3. Wrong indentation
# for n in range(3):
# print(n)            # IndentationError. The body must be indented.

# 4. Off-by-one with range
print(list(range(5)))   # [0, 1, 2, 3, 4]. 5 is NOT included.

# 5. Changing a list while looping over it (skips items!)
nums = [1, 2, 3, 4]
# for n in nums:
#     if n % 2 == 0:
#         nums.remove(n)    # risky. Build a new list instead:
odds = [n for n in nums if n % 2 != 0]

# 6. Infinite while loop: forgetting to update the variable
```

---

## Exercises

Create `day3_exercises.py`. Use single quotes inside f-strings (Day 2 review), snake_case names, and proofread your output messages.

### Warm-up (easy)

1. Ask the user for a number. Print whether it is **positive**, **negative**, or **zero**.
2. Print all numbers from 1 to 20, one per line, using a `for` loop and `range()`.
3. Given `fruits = ["apple", "banana", "cherry"]`, print them numbered starting at 1 using `enumerate`, like `1. apple`.

### Practice (medium)

4. **Even/odd sorter:** given `nums = [12, 7, 3, 8, 21, 14, 5]`, build two lists, `evens` and `odds`, using one `for` loop and an `if/else`. Print both.
5. **Grade report:** given the dictionary below, loop through it and print each student's name, score, and grade using the A/B/C/F rules from Part 1.
   ```python
   scores = {"Asha": 92, "Ravi": 76, "Meera": 58, "Karan": 85}
   ```
6. **List comprehensions:** given `nums = [3, 8, 12, 5, 20, 1]`, write **one comprehension each** to get:
   - the squares of all numbers
   - only the numbers greater than 5
   - the doubled values of only the even numbers

### Challenge (stretch)

7. **Number guessing game:** the secret number is `7` (hardcode it). Use a `while True` loop to keep asking the user to guess. Print `"Too high"` or `"Too low"` after each wrong guess, count the attempts, and when they're right, print `"Correct! You took N attempts."` and `break`. *(Don't worry about crashes if the user types letters. We fix that on Day 5.)*
8. **Vowel counter:** ask for a sentence and count how many vowels it has (`a, e, i, o, u`, upper or lower case). Print the count. *Hint: lowercase the sentence, loop over each character, and use `in "aeiou"`.*
9. **Dry-run + data extraction:** given the data below, use a **list comprehension** to get the titles of posts with more than 100 likes. Then use a **normal loop** to compute the total likes of all posts. Before running, **write a trace table** for the loop on paper.
   ```python
   posts = [
       {"title": "Intro to Python", "likes": 150},
       {"title": "Agents 101", "likes": 90},
       {"title": "APIs Explained", "likes": 210},
       {"title": "Git Tips", "likes": 40},
   ]
   ```

---

## Recap

- `if / elif / else` pick one path. **Order matters**, and indentation defines what's inside.
- Combine conditions with `and`, `or`, `not`. Empty collections, `0`, `""`, and `None` are falsy.
- `for` loops go through each item. `range(start, stop, step)` excludes the stop value, and `enumerate()` gives positions.
- `while` loops run until a condition fails, so always make sure something inside can end it. `break` exits and `continue` skips a round.
- List comprehension: `[expression for item in collection if condition]`. It's a shortcut, so use a normal loop when it gets hard to read.

**Why this matters for agents:** an agent is a loop that checks conditions: "Did the API call succeed? Is the task done? Do I need to try again?" You've now built every piece of that logic.
