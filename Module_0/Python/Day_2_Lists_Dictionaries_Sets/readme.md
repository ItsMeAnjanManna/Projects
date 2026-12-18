# Day 2: Lists, Dictionaries, Sets

**Today's goal:** learn how Python holds *collections* of data. API responses are made of exactly these structures, so today is a big one. Time: about 1.5 to 2 hours.

Create `day2.py` and type out each example.

---

## Part 1: Lists

A **list** is an ordered collection of items, like a shopping list. Items go inside `[]`, separated by commas.

```python
fruits = ["apple", "banana", "cherry"]
numbers = [10, 20, 30, 40]
mixed = ["Asha", 25, True, 3.5]   # lists can hold different types
empty = []

print(fruits)
print(len(fruits))   # 3
```

### Indexing and slicing (same as strings)

```python
fruits = ["apple", "banana", "cherry", "date"]

print(fruits[0])      # apple
print(fruits[-1])     # date
print(fruits[1:3])    # ['banana', 'cherry']
print(fruits[:2])     # ['apple', 'banana']
print(fruits[::-1])   # ['date', 'cherry', 'banana', 'apple']
```

### Lists are changeable (strings weren't)

```python
fruits = ["apple", "banana", "cherry"]

fruits[1] = "blueberry"
print(fruits)   # ['apple', 'blueberry', 'cherry']
```

### Adding and removing items

```python
tasks = ["email", "gym"]

tasks.append("study")           # add to the end
print(tasks)                    # ['email', 'gym', 'study']

tasks.insert(0, "wake up")      # add at a position
print(tasks)                    # ['wake up', 'email', 'gym', 'study']

tasks.remove("gym")             # remove by value
print(tasks)                    # ['wake up', 'email', 'study']

last = tasks.pop()              # remove and return the last item
print(last)                     # study
print(tasks)                    # ['wake up', 'email']

del tasks[0]                    # remove by position
print(tasks)                    # ['email']
```

### Other handy tools

```python
nums = [5, 2, 9, 1]

print(len(nums))       # 4
print(sum(nums))       # 17
print(min(nums), max(nums))   # 1 9
print(9 in nums)       # True
print(nums.index(9))   # 2  (position of 9)

nums.sort()            # sorts the list itself
print(nums)            # [1, 2, 5, 9]

print(sorted([3, 1, 2]))   # [1, 2, 3]  (returns a NEW list)

nums.reverse()
print(nums)            # [9, 5, 2, 1]

words = ["Python", "is", "fun"]
print(" ".join(words))   # Python is fun
```

### Looping preview

You'll learn loops properly tomorrow, but here's a taste:

```python
for fruit in ["apple", "banana", "cherry"]:
    print(fruit)
```

### Gotcha: copying a list

```python
a = [1, 2, 3]
b = a            # NOT a copy! Both names point to the same list
b.append(4)
print(a)         # [1, 2, 3, 4]  <- a changed too!

c = a.copy()     # a real copy
c.append(5)
print(a)         # [1, 2, 3, 4]  (unchanged)
print(c)         # [1, 2, 3, 4, 5]
```

Remember Day 1, when `b = a` with numbers kept them independent? That works for numbers and strings, but **lists are shared, not copied**. Use `.copy()` when you want a separate list.

**Predict the output:**

```python
items = ["a", "b", "c", "d"]
items.append("e")
items.pop(0)
print(items[1:3])
print(len(items))
```

*Answer: `['c', 'd']` and `4`. After the append and pop, the list is `['b', 'c', 'd', 'e']`.*

---

## Part 2: Dictionaries

A **dictionary** (`dict`) stores **key: value** pairs, like a real dictionary where the word is the key and the definition is the value. You look things up by key, not by position.

```python
person = {
    "name": "Asha",
    "age": 25,
    "city": "Pune"
}

print(person["name"])   # Asha
print(person["age"])    # 25
```

### Adding, changing, deleting

```python
person = {"name": "Asha", "age": 25}

person["city"] = "Pune"      # add a new key
person["age"] = 26           # change an existing value
print(person)                # {'name': 'Asha', 'age': 26, 'city': 'Pune'}

del person["city"]           # delete a key
print(person)                # {'name': 'Asha', 'age': 26}
```

### Safe lookups with `.get()`

Asking for a key that doesn't exist crashes your program:

```python
person = {"name": "Asha"}

# print(person["email"])        # KeyError!
print(person.get("email"))      # None  (no crash)
print(person.get("email", "not provided"))   # not provided  (custom default)
```

`.get()` is a lifesaver with APIs, because responses don't always include every field.

### Checking, listing keys and values

```python
person = {"name": "Asha", "age": 25, "city": "Pune"}

print("name" in person)       # True  (checks KEYS)
print("email" in person)      # False

print(person.keys())          # dict_keys(['name', 'age', 'city'])
print(person.values())        # dict_values(['Asha', 25, 'Pune'])
print(person.items())         # dict_items([('name', 'Asha'), ('age', 25), ('city', 'Pune')])
print(len(person))            # 3
```

### Looping through a dictionary

```python
person = {"name": "Asha", "age": 25, "city": "Pune"}

for key, value in person.items():
    print(f"{key} -> {value}")
```

Output:
```
name -> Asha
age -> 25
city -> Pune
```

### Updating with another dictionary

```python
defaults = {"theme": "dark", "language": "en"}
defaults.update({"language": "fr", "font_size": 14})
print(defaults)   # {'theme': 'dark', 'language': 'fr', 'font_size': 14}
```

**Predict the output:**

```python
d = {"x": 1, "y": 2}
d["z"] = 3
d["x"] = 100
print(d.get("w", 0))
print(list(d.keys()))
```

*Answer: `0` and `['x', 'y', 'z']`.*

---

## Part 3: Nested structures (this is what APIs return)

Real data nests lists inside dictionaries and dictionaries inside lists. Read this part carefully.

```python
weather = {
    "city": "Kolkata",
    "temperature": 31.5,
    "conditions": ["humid", "cloudy"],
    "wind": {
        "speed": 12,
        "direction": "SW"
    }
}

print(weather["city"])                 # Kolkata
print(weather["conditions"][0])        # humid
print(weather["wind"]["speed"])        # 12
```

Read `weather["wind"]["speed"]` left to right: "from `weather`, get `wind`; from that, get `speed`."

A **list of dictionaries** is the most common shape you'll see:

```python
users = [
    {"name": "Asha", "age": 25},
    {"name": "Ravi", "age": 30},
    {"name": "Meera", "age": 28},
]

print(users[1])            # {'name': 'Ravi', 'age': 30}
print(users[1]["name"])    # Ravi
print(len(users))          # 3

for user in users:
    print(f"{user['name']} is {user['age']}")
```

Notice `user['name']` uses **single quotes inside a double-quoted f-string**. Mixing the two avoids a syntax error.

Changing nested data works the same way:

```python
users[0]["age"] = 26
users.append({"name": "Karan", "age": 22})
print(users[0])   # {'name': 'Asha', 'age': 26}
```

**Predict the output:**

```python
data = {
    "results": [
        {"title": "Post A", "tags": ["python", "ai"]},
        {"title": "Post B", "tags": ["web"]},
    ]
}
print(data["results"][0]["tags"][1])
print(len(data["results"]))
```

*Answer: `ai` and `2`. Trace it step by step: `results` → first item → `tags` → second tag.*

---

## Part 4: Sets

A **set** is an unordered collection of **unique** items. Think of a bag of stickers where duplicates don't count.

```python
colors = {"red", "green", "blue", "red", "green"}
print(colors)        # {'red', 'green', 'blue'}  (duplicates gone; order may vary)
print(len(colors))   # 3
```

Sets use `{}` like dictionaries, but without key-value pairs. An **empty** set must be written `set()`, because `{}` creates an empty dictionary:

```python
empty_set = set()
empty_dict = {}
```

### The most common use: removing duplicates

```python
tags = ["ai", "python", "ai", "web", "python"]
unique_tags = set(tags)
print(unique_tags)        # {'ai', 'python', 'web'}
print(list(unique_tags))  # convert back to a list if needed
```

### Adding, removing, checking

```python
s = {1, 2, 3}

s.add(4)
s.add(2)          # already there, nothing happens
print(s)          # {1, 2, 3, 4}

s.discard(1)      # remove (no error if missing)
print(s)          # {2, 3, 4}

print(3 in s)     # True  (very fast, even for huge sets)
```

### Set math

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)    # {1, 2, 3, 4, 5, 6}  union (everything)
print(a & b)    # {3, 4}              intersection (in both)
print(a - b)    # {1, 2}              difference (in a, not b)
print(a ^ b)    # {1, 2, 5, 6}        in one but not both
```

**Predict the output:**

```python
x = {"a", "b", "c"}
y = {"b", "c", "d"}
print(x & y)
print(len(x | y))
```

*Answer: `{'b', 'c'}` (order may vary) and `4`.*

---

## Part 5: Which one should I use?

| Structure | Syntax | Ordered? | Duplicates? | Use it when... |
|---|---|---|---|---|
| **list** | `[1, 2, 3]` | Yes | Yes | You have a sequence of items |
| **dict** | `{"a": 1}` | Yes (by insertion) | Keys unique | You look things up by a label |
| **set** | `{1, 2, 3}` | No | No | You need uniqueness or fast "is it in here?" checks |

There's also a fourth, called a **tuple**: `(1, 2)`. It's like a list that can't be changed. You've already used one without knowing it: `username, domain = email.split("@")` unpacks a list the same way.

```python
point = (10, 20)
x, y = point
print(x, y)   # 10 20
```

---

## Part 6: Common beginner mistakes

```python
# 1. KeyError: using [] on a missing key. Use .get() when unsure.
person = {"name": "Asha"}
# person["age"]               # KeyError

# 2. IndexError: going past the end of a list
nums = [1, 2, 3]
# nums[3]                     # IndexError (valid indexes: 0, 1, 2)

# 3. Expecting sets to keep order or allow indexing
s = {1, 2, 3}
# s[0]                        # TypeError: sets have no positions

# 4. Forgetting that .sort() and .append() return None
nums = [3, 1, 2]
nums = nums.sort()            # nums is now None!  Just write nums.sort()
print(nums)                   # None
```

---

## Exercises

Create `day2_exercises.py`. Try each one yourself first.

### Warm-up (easy)

1. Create a list of 5 of your favorite movies. Print the first, the last, and the first three. Then add one more movie and print the list length.
2. Create a dictionary for yourself with keys `name`, `age`, `city`, `skills` (a list of 3 skills). Print your second skill and the whole dictionary.
3. Given `nums = [4, 8, 15, 16, 23, 42]`, print the sum, the min, the max, and the average (sum divided by length).

### Practice (medium)

4. **Shopping list:** start with `cart = ["milk", "eggs"]`. Add `"bread"`, insert `"butter"` at the front, remove `"eggs"`, then print the final cart and its length.
5. **Duplicate remover:** given `emails = ["a@x.com", "b@x.com", "a@x.com", "c@x.com", "b@x.com"]`, print how many unique emails there are and print them in alphabetical order. *Hint: `set()` then `sorted()`.*
6. **Dictionary lookup:** given the dictionary below, print each student's name and score, then print the one that doesn't exist safely using `.get()` with the default `"Not found"`:
   ```python
   scores = {"Asha": 88, "Ravi": 72, "Meera": 95}
   ```
   Look up `"Karan"` safely. Then add `"Karan": 80` and update `"Ravi"` to `75`.

### Challenge (stretch)

7. **Nested data:** given the data below, print the name of the second user, then the wind speed, then the number of total skills across all users (use `len()` on each skills list and add them).
   ```python
   data = {
       "users": [
           {"name": "Asha", "skills": ["python", "sql"]},
           {"name": "Ravi", "skills": ["js", "html", "css"]},
       ],
       "meta": {"wind": {"speed": 12}}
   }
   ```
8. **Word tracker:** given `words = ["ai", "python", "ai", "web", "python", "ai"]`, build a dictionary that counts each word, so the result is `{"ai": 3, "python": 2, "web": 1}`. You haven't learned loops yet, so here's the pattern to use (type it and make sure you understand it):
   ```python
   counts = {}
   for word in words:
       counts[word] = counts.get(word, 0) + 1
   print(counts)
   ```
   Then explain, in a code comment, what `counts.get(word, 0) + 1` does for a word it has *never seen before* versus one it *has* seen.
9. **Set math:** given `python_users = {"Asha", "Ravi", "Meera"}` and `js_users = {"Ravi", "Karan", "Meera"}`, print who knows both, who knows only Python, and the total number of unique people.

---

## Recap

- **Lists** `[]`: ordered, changeable. Key tools: `append`, `insert`, `remove`, `pop`, `sort`, slicing, `len`.
- **Dictionaries** `{key: value}`: look up by key. Use `.get()` for safe access, and `.items()` to loop.
- **Nested structures** (dicts in lists in dicts) are what API responses look like. Read them one `[...]` at a time, left to right.
- **Sets** `{}`: unique items only, fast membership checks, and math with `| & - ^`.
- `b = a` shares a list; `.copy()` makes a real copy.

**Why this matters for agents:** an API response is a dictionary. The tool calls an AI agent makes are dictionaries. Your Notes app on Day 12 will be a list of dictionaries saved to a file. After today, you can read all of it.
