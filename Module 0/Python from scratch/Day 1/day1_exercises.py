# Easy

# 1: Create variables for your name, age, and city. Print: My name is ___, I am ___ years old and I live in ___. using an f-string.
name = "Anjan"
age = 30
city = "Kolkata"

print(f"My name is {name}, I am {age} years old and I live in {city}.")

# 2: Ask the user for two numbers using input(), then print their sum, difference, product, and division result.
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print (f"The sum of {num1} and {num2} is {num1 + num2}.")
print (f"The difference of {num1} and {num2} is {num1 - num2}.")
print (f"The product of {num1} and {num2} is {num1 * num2}.")
print (f"The division of {num1} and {num2} is {num1 / num2}.")

# 3: Print type() of: 42, 4.2, "42", True, None.
print (type(42))
print (type(4.2))
print (type("42"))
print(type(True))
print(type(None))


# medium

# 4: Tip calculator: ask for a bill amount and a tip percentage (like 15). Print the tip and the total, both to 2 decimal places.
bill_amount = float(input("Enter the bill amount: "))
tip_percentage = float(input("Enter the tip percentage: "))
tip_amount = bill_amount * (tip_percentage / 100)
total = bill_amount + tip_amount
print(f"The tip amount is: {tip_amount:.2f}")
print(f"The total amount to be paid is: {total:.2f}")

# 5: Name formatter: ask for a full name in any messy format, such as "  aSHA   sharma ". Print it cleaned up in title case (Asha Sharma) with no extra outer spaces. Also print how many characters the cleaned name has.
name = input("Enter your name in any messy format: ")
clean_name = " ".join(name.split()).title()
print(f"Your good name is {clean_name}")
print(f"Your name has {len(clean_name)} characters")

# 6: Email checker: given email = "  Asha.Sharma@Example.COM ", print the cleaned lowercase version, the username part (before @), and the domain part (after @). Hint: .strip(), .lower(), .split("@").
email = input("Enter your email in any messy format: ")
print(f"The clened lowered version of of your mail id is {email.strip().lower()}")
partsOfEmail = email.strip().lower().split("@")
print(f"Your username part of the email is: {partsOfEmail[0]}")
print(f"Your domain name of the email is: {partsOfEmail[-1]}")

# or,

email = input("Enter your email in any messy format: ")
clean_email = email.strip().lower()
username, domain = clean_email.split("@")

print(f"Cleaned email: {clean_email}")
print(f"Username: {username}")
print(f"Domain: {domain}")


# Stretch

# 7: Palindrome check: ask for a word and print True or False depending on whether it reads the same backwards (ignore upper/lowercase). "Level" → True. Hint: slicing with [::-1].
word = input("Enter a word to check if it is palindrome or not: ")
print(word.lower() == word[::-1].lower())

# 8: Mini report: ask for a user's name, age, and favorite programming language, then print a neat multi-line profile using a triple-quoted f-string, with the name in uppercase and the year they were born (approximate, based on 2026).
name = input('Enter your name: ')
age = input('Enter your age: ')
favLangauge = input('Enter your favourite Programming Language: ')

print (f"""{'=='*15}
         USER PROFILE    
{'=='*15}
Name          : {name.upper()}
Age           : {age}
Born in       : ~{2026-int(age)}
Language      : {favLangauge}
{'=='*15}
""")
