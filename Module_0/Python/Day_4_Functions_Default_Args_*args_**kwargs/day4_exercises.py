# Easy

# 1: Write say_hello(name) that returns "Hello, <name>!". Call it with two names and print the results.

def say_hello(name):
    return (f"Hello, {name}!")

print(say_hello("Anjan"))
print(say_hello("Manna"))

# 2: Write is_even(n) that returns True if n is even, else False. Test it with 4 and 7.

def is_even(n):
    return n%2==0

print(is_even(4))
print(is_even(7))

# 3: Write rectangle_area(width, height) that returns the area. Print the area for 5, 3.

def rectangle_area(width,height):
    return width*height

print(rectangle_area(5,3))


# Medium

# 4: Default arg: write power(base, exponent=2) that returns base ** exponent. Test power(5), power(2, 10), and power(exponent=3, base=4).

def power(base, exponent=2):
    return base ** exponent

print(power(5))
print(power(2, 10))
print(power(exponent=3, base=4))

# 5: Grade function: turn your Day 3 grade logic into get_grade(score) that returns "A", "B", "C", or "F". Then loop over {"Asha": 92, "Ravi": 76, "Meera": 58, "Karan": 85} and print Asha: 92 (Grade A) using your function.

def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
       return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

students = {"Asha": 92, "Ravi": 76, "Meera": 58, "Karan": 85}

# to print all the student's evaluation
for key,value in students.items():
    grade = get_grade(value)
    print(f"{key}: {value} (Grade {grade})")
# to print only first student's evaluation
for key,value in students.items():
    grade = get_grade(value)
    print(f"{key}: {value} (Grade {grade})")
    break

# 6: *args: write average(*numbers) that returns the average, or 0 if no numbers are given. Test average(2, 4, 6) and average()

def average(*numbers):
    if not numbers:
        return 0
    return sum(numbers)/len(numbers)

print(average(2,4,6))
print(average(0))


# Challenging

# 7: Text cleaner: write clean_text(text, uppercase=False) that strips extra spaces (use " ".join(text.split())) and returns it in title case,
# or in uppercase if uppercase=True. Test both modes with "  hello    agentic   world ".


def clean_text(text, uppercase=False):
    if uppercase:
        return " ".join(text.split()).title()
    else:
        return " ".join(text.split()).upper()

print(clean_text("  hello    agentic   world ",False))
print(clean_text("  hello    agentic   world ",True))

# or,

def clean_text(text, uppercase=False):
    cleaned = " ".join(text.split())
    if uppercase:
        return cleaned.upper()
    return cleaned.title()

print(clean_text("  hello    agentic   world ",False))
print(clean_text("  hello    agentic   world ",True))


# 8: **kwargs: write build_user(name, **extra) that returns a dictionary with "name" plus all the extra keyword arguments. 
# For example, build_user("Asha", age=25, city="Pune") returns {'name': 'Asha', 'age': 25, 'city': 'Pune'}. 
# Hint: start with user = {"name": name}, then use user.update(extra)

def build_user(name, **extra):
    user = {"name": name}
    user.update(extra)
    return user

print(build_user("Asha", age=25, city="Pune"))

# 9: Mini tool-runner (agent preview): given the functions and dictionary below, call the right function using **:
# def add(a, b):
#     return a + b

# def multiply(a, b):
#     return a * b

# tools = {"add": add, "multiply": multiply}

# request = {"tool": "multiply", "arguments": {"a": 6, "b": 7}}
# Write code that looks up the function in tools using request["tool"], calls it with **request["arguments"], and prints 42. 
# Then change the request to use "add" and confirm it prints the sum. (Yes, functions can be stored in dictionaries. This is exactly how agents choose tools.)

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

tools = {"add": add, "multiply": multiply}

request = {"tool": "multiply", "arguments": {"a": 6, "b": 7}}

def run_tool(request):
    tool_function = tools[request["tool"]]
    return tool_function(**request["arguments"])

print(run_tool({"tool": "multiply", "arguments": {"a": 6, "b": 7}}))   # 42
print(run_tool({"tool": "add", "arguments": {"a": 6, "b": 7}}))        # 13


  
