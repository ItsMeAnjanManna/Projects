# Day 5: Error Handling (`try/except`) + Checkpoint Review

**Today's goal:** stop your programs from crashing, and recover gracefully when something goes wrong. You've already hit `ZeroDivisionError`, `ValueError`, `KeyError` and `TypeError`. Today you learn to handle them. Then we'll review Days 1 to 5. Time: about 2 hours.

Create `day5.py` and type out each example.

---

## Part 1: What is an exception?

When Python can't do what you asked, it **raises an exception** and stops the program.

```python
number = int("abc")
print("This line never runs")
```

Output:
```
Traceback (most recent call last):
  File "day5.py", line 1, in <module>
    number = int("abc")
ValueError: invalid literal for int() with base 10: 'abc'
```

This is a **traceback**. Read it **bottom to top**:
1. The **last line** gives the error type (`ValueError`) and the reason.
2. The lines above show **where** it happened (file and line number).

---

## Part 2: `try` / `except`

"Try this code. If it fails, do this instead of crashing."

```python
try:
    number = int("abc")
    print(f"You entered {number}")
except ValueError:
    print("That's not a valid number.")

print("Program continues...")
```

Output:
```
That's not a valid number.
Program continues...
```

**Dry run:** the moment an error happens inside `try`, Python **jumps** to the matching `except` and skips the rest of the `try` block.

```python
try:
    print("A")
    x = 1 / 0
    print("B")
except ZeroDivisionError:
    print("C")
print("D")
```

| Step | What happens |
|---|---|
| 1 | prints `A` |
| 2 | `1 / 0` raises `ZeroDivisionError`, so Python jumps out of `try` |
| 3 | `print("B")` is **skipped** |
| 4 | the `except` matches, so it prints `C` |
| 5 | the program continues and prints `D` |

Output: `A`, `C`, `D`.

---

## Part 3: Catching specific errors

Always catch the **specific** error you expect.

```python
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

print(safe_divide(10, 2))   # 5.0
print(safe_divide(10, 0))   # None
```

### Multiple `except` blocks

```python
def read_number(text):
    try:
        return 100 / int(text)
    except ValueError:
        return "Not a number"
    except ZeroDivisionError:
        return "Can't divide by zero"

print(read_number("4"))     # 25.0
print(read_number("abc"))   # Not a number
print(read_number("0"))     # Can't divide by zero
```

### Catching several in one line, and `as e`

`as e` stores the error so you can see its message:

```python
try:
    int("abc")
except (ValueError, TypeError) as e:
    print(f"Problem: {e}")
```

### Common exceptions you'll meet

| Exception | When it happens | Example |
|---|---|---|
| `ValueError` | right type, bad value | `int("abc")` |
| `TypeError` | wrong type or wrong arguments | `"5" + 3`, `square(n=1, extra=2)` |
| `KeyError` | missing dictionary key | `{"a": 1}["b"]` |
| `IndexError` | list position too big | `[1, 2][5]` |
| `ZeroDivisionError` | dividing by zero | `5 / 0` |
| `FileNotFoundError` | file doesn't exist (Day 6) | `open("nope.txt")` |

---

## Part 4: `else` and `finally`

```python
def parse_age(text):
    try:
        age = int(text)
    except ValueError:
        print("Invalid age")
    else:
        print(f"Age accepted: {age}")   # runs ONLY if no error happened
    finally:
        print("Done checking")          # runs ALWAYS
```

- `else` runs only if `try` succeeded.
- `finally` runs no matter what. It's used for cleanup, like closing files or connections.

**Predict the output:**

```python
def f(v):
    try:
        return int(v)
    except ValueError:
        return -1
    finally:
        print("done")

print(f("5"))
print(f("x"))
```

*Answer: `done`, `5`, `done`, `-1`. `finally` runs just before the function returns, so `done` prints before the result does.*

---

## Part 5: Raising your own errors

Your own functions can raise errors when they get bad input:

```python
def get_grade(score):
    if not 0 <= score <= 100:
        raise ValueError(f"Score must be between 0 and 100, got {score}")
    if score >= 90:
        return "A"
    return "B or lower"

try:
    print(get_grade(150))
except ValueError as e:
    print(f"Error: {e}")
```

Output: `Error: Score must be between 0 and 100, got 150`

**Division of labor:** the function **raises** the error when it detects a problem. The caller **decides** what to do about it.

---

## Part 6: Useful patterns

### Pattern 1: Keep asking until valid input

This fixes your Day 3 guessing game and Day 1 division crash:

```python
def ask_number(prompt):
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print("Please type a whole number.")

age = ask_number("How old are you? ")
print(f"Next year you'll be {age + 1}")
```

### Pattern 2: Safe dictionary access

```python
user = {"name": "Asha"}

try:
    print(user["email"])
except KeyError:
    print("No email on file")

# For simple cases, .get() is shorter:
print(user.get("email", "No email on file"))
```

### Pattern 3: Retry (agent behavior!)

Network calls fail randomly, so agents retry. Here a fake function fails twice, then works:

```python
calls = 0

def flaky_service():
    global calls
    calls += 1
    if calls < 3:
        raise ConnectionError("Server busy")
    return "Success!"

max_attempts = 5
for attempt in range(1, max_attempts + 1):
    try:
        result = flaky_service()
        print(f"Attempt {attempt}: {result}")
        break
    except ConnectionError as e:
        print(f"Attempt {attempt} failed: {e}")
else:
    print("Gave up after all attempts.")
```

Output:
```
Attempt 1 failed: Server busy
Attempt 2 failed: Server busy
Attempt 3: Success!
```

(`global` lets a function change an outside variable. It's only used here to simulate failures, so don't worry about it for now.)

### Pattern 4: A safe tool-runner (finishing Day 4's job)

Remember the two crashes from your tool-runner: unknown tool (`KeyError`) and bad arguments (`TypeError`). Now you can handle both:

```python
def add(a, b):
    return a + b

tools = {"add": add}

def safe_run_tool(request):
    try:
        tool_function = tools[request["tool"]]
        result = tool_function(**request["arguments"])
    except KeyError as e:
        return {"ok": False, "error": f"Unknown tool or missing field: {e}"}
    except TypeError as e:
        return {"ok": False, "error": f"Bad arguments: {e}"}
    return {"ok": True, "result": result}

print(safe_run_tool({"tool": "add", "arguments": {"a": 1, "b": 2}}))
print(safe_run_tool({"tool": "divide", "arguments": {"a": 1, "b": 2}}))
print(safe_run_tool({"tool": "add", "arguments": {"a": 1}}))
```

The program never crashes. It **reports** what went wrong in a consistent shape. Agents do this so the AI model can read the error and fix its next attempt.

---

## Part 7: Bad habits to avoid

```python
# 1. Bare except: hides EVERY error, even typos in your own code
try:
    risky()
except:
    pass

# 2. Silent failure: swallowing errors makes bugs invisible
try:
    value = int(text)
except ValueError:
    pass          # now what is value? Nobody knows.

# 3. Giant try blocks: wrap only the risky lines, not 50 lines
```

**Rules:**
- Catch the **specific** exception.
- Do something useful in `except`: print a message, return a default, or retry.
- Keep the `try` block **small**.

---

## Exercises

Create `day5_exercises.py`. Same habits: read the question twice, test the edge cases it mentions, snake_case, spaces around operators, single quotes inside f-strings.

### Warm-up (easy)

1. Write `to_int(text)` that returns `int(text)`, or `None` if it isn't a valid number. Test with `"42"`, `"abc"`, and `""`.
2. Redo Day 1 Q2: ask for two numbers, and print their **division**. Handle both `ValueError` (letters) and `ZeroDivisionError` with friendly messages.
3. Given `scores = {"Asha": 88}`, look up `"Ravi"` using `try/except KeyError` and print `"Ravi has no score"`.

### Practice (medium)

4. **`ask_number(prompt)`:** keep asking until the user types a valid **integer**, then return it. Use it to ask for two numbers and print their sum.
5. **`safe_average(numbers)`:** return the average of a list. If the list is empty, **raise** `ValueError("Cannot average an empty list")`. Then call it twice in a `try/except`, once with `[2, 4, 6]` and once with `[]`, printing either the result or the error message.
6. **`safe_run_tool(request)`:** use the Pattern 4 idea with your three tools from Take 2 (`greet`, `square`, `join_words`). Test: a valid request, an unknown tool, and a request with a wrong argument name. Each should print a dictionary and never crash.

### Challenge (stretch)

7. **Retry with a limit:** write `fetch_with_retry(func, max_attempts=3)` that calls `func()` and returns its result. If `func` raises `ConnectionError`, retry up to `max_attempts` times. If all attempts fail, **raise** `ConnectionError("All attempts failed")`. Test it with the `flaky_service` above.
8. **Bulletproof guessing game:** rewrite your Day 3 Q7 guessing game so typing letters doesn't crash it. It should print `"Please enter a number"` and not count that as an attempt.
9. **Calculator tool-runner (checkpoint build):** combine Days 1 to 5. Create tools `add`, `subtract`, `multiply`, and `divide`, stored in a `tools` dictionary. Write `run_tool(request)` that returns `{"ok": ..., ...}` like Pattern 4. Then run these requests in a loop and print the results:
   ```python
   requests_list = [
       {"tool": "add", "arguments": {"a": 5, "b": 3}},
       {"tool": "divide", "arguments": {"a": 10, "b": 0}},
       {"tool": "power", "arguments": {"a": 2, "b": 3}},
       {"tool": "multiply", "arguments": {"a": 4}},
   ]
   ```
   All four must complete without crashing. `divide` by zero should return a clear error, `power` doesn't exist, and `multiply` is missing an argument.

---

## Checkpoint Review: Days 1 to 5

You've now covered the "logic" half of Python. Check yourself honestly:

| Skill | Can you do it without looking? |
|---|---|
| f-strings, `.strip()`, `.split()`, `.lower()` | ☐ |
| Index and slice a list or string | ☐ |
| Build a nested dictionary and read `data["a"][0]["b"]` | ☐ |
| Use `.get()` with a default | ☐ |
| Write a `for` loop with `if` inside | ☐ |
| Write a list comprehension with a filter | ☐ |
| Write a function with a default argument and `return` | ☐ |
| Explain `*args` vs `**kwargs` | ☐ |
| Wrap risky code in `try/except` with a **specific** exception | ☐ |
| Dry run a loop or function call with a trace table | ☐ |

Any unchecked box means a topic to revisit. Tell me which, and I'll make extra practice for it.

### Five quick questions (answer on paper)

1. What does `print(nums.sort())` print, and why?
2. What's the difference between `b = a` and `b = a.copy()` for lists?
3. Why is `def f(x, items=[])` dangerous?
4. What does `f(**{"a": 1, "b": 2})` do?
5. Which exception does `{"a": 1}["b"]` raise, and what are two ways to avoid the crash?

*(Answers: 1. `None`, because `.sort()` changes the list in place and returns nothing. 2. `b = a` shares the same list; `.copy()` makes an independent one. 3. The default list is created once and shared across calls; use `None` instead. 4. Calls `f(a=1, b=2)`. 5. `KeyError`; use `.get()` or `try/except KeyError`.)*

### Still open from earlier days

- Day 2: the word-counter confidence check (4 questions)
- Day 3: fixes for Q1, Q6 (third comprehension) and Q7, plus the `continue` trace-table question (answer: 22)
- Day 4: fix for `average()` with no arguments (Day 5 Q5 practices the same idea)

You don't need to send all of them, but the **Day 3 fixes** are worth redoing, because Q1 and Q6 were misreading-the-question errors that cost marks in real work too.

---

## Recap

- An **exception** stops the program. Read tracebacks **bottom to top**.
- `try` runs risky code. A matching `except` handles the error, and the rest of `try` is skipped.
- Catch **specific** exceptions (`ValueError`, `KeyError`, `ZeroDivisionError`). Avoid bare `except:` and `pass`.
- `else` runs on success, and `finally` runs always.
- `raise ValueError("message")` lets your own functions reject bad input.
- Useful patterns: validation loops, safe lookups, retries, and a safe tool-runner that returns `{"ok": ..., ...}`.

**Why this matters for agents:** the real world is unreliable. APIs time out, return bad data, or reject your request. An agent that can't handle errors dies on the first failure, and one that can **catch, report, and retry** keeps working. That's the difference between a script and an agent.
