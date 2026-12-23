# Easy

# 1: Write to_int(text) that returns int(text), or None if it isn't a valid number. Test with "42", "abc", and "".

def to_int(text):
    try:
        return int(text)
    except ValueError:
        return None

print(to_int("42"))      # 42
print(to_int("abc"))     # None
print(to_int(""))        # None

# 2: Redo Day 1 Q2: ask for two numbers, and print their division. Handle both ValueError (letters) and ZeroDivisionError with friendly messages.

try:
    divident = int(input("Enter divident: "))
    divisor = int(input("Enter divisor: "))
    print(divident/divisor)
except ValueError:
    print("Error: You didn't give valid divident or divisor.")
except ZeroDivisionError:
    print("Error: Divisor cannot be zero.")


# 3: Given scores = {"Asha": 88}, look up "Ravi" using try/except KeyError and print "Ravi has no score".

scores = {"Asha": 88}

try:
    score = scores["Ravi"]
    print(f"Score of Ravi is: {score}")
except KeyError:
    print("Ravi has no score")


# Medium

# 4: ask_number(prompt): keep asking until the user types a valid integer, then return it. Use it to ask for two numbers and print their sum.

def ask_number(prompt):
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print("Please type a whole number.")
          
num1=ask_number("Enter the first number: ")
num2=ask_number("Enter the second number: ")
print(f"The sum of {num1} and {num2} is {num1+num2}")

# 5: safe_average(numbers): return the average of a list. If the list is empty, raise ValueError("Cannot average an empty list"). 
# Then call it twice in a try/except, once with [2, 4, 6] and once with [], printing either the result or the error message.

def safe_average(numbers):
    if len(numbers) == 0:
        raise ValueError("Cannot average an empty list")
    else:
        return (sum(numbers)/len(numbers))

try:
    print(safe_average([2,4,6]))     # 4
    print(safe_average([]))          # Error: Cannot average an empty list
except ValueError as e:
    print(f"Error: {e}")


# 6: safe_run_tool(request): use the Pattern 4 idea with your three tools from Take 2 (greet, square, join_words). 
# Test: a valid request, an unknown tool, and a request with a wrong argument name. Each should print a dictionary and never crash.

def greet(name, greeting="Hello"):
    """Return a greeting for the given name."""
    return f"{greeting}, {name}!"


def square(n):
    """Return n squared."""
    return n ** 2


def join_words(words, separator=" "):
    """Join a list of words using the given separator."""
    return separator.join(words)


tools = {
    "greet": greet,
    "square": square,
    "join_words": join_words,
}


def safe_run_tool(request):
    """Run the requested tool and return a dictionary describing the outcome.

    Success: {"ok": True, "result": ...}
    Failure: {"ok": False, "error": "..."}
    """
    try:
        tool_function = tools[request["tool"]]
        result = tool_function(**request["arguments"])
    except KeyError as e:
        return {"ok": False, "error": f"Unknown tool or missing field: {e}"}
    except TypeError as e:
        return {"ok": False, "error": f"Bad arguments: {e}"}
    return {"ok": True, "result": result}


print(safe_run_tool({"tool": "greet", "arguments": {"name": "Asha"}}))
print(safe_run_tool({"tool": "divide", "arguments": {"a": 1, "b": 2}}))
print(safe_run_tool({"tool": "square", "arguments": {"x": 5}}))
print(safe_run_tool({"arguments": {"name": "Asha"}}))
