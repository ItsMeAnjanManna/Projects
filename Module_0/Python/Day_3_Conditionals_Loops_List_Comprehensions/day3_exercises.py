# Easy

# 1: Ask the user for a number. Print whether it is positive, negative, or zero.

num = int(input('Enter a number: '))

if num == 0:
    print("Your number is zero.")
elif num>0:
    print("Your number is positive.")
else:
    print("Your number is negative.")

# 2: Print all numbers from 1 to 20, one per line, using a for loop and range().

for n in range(1,21):
    print(n)

# 3: Given fruits = ["apple", "banana", "cherry"], print them numbered starting at 1 using enumerate, like 1. apple.

fruits = ["apple", "banana", "cherry"]

for position, fruit in enumerate(fruits, start=1):
    print(f"{position}. {fruit}")


# 4: Even/odd sorter: given nums = [12, 7, 3, 8, 21, 14, 5], build two lists, evens and odds, using one for loop and an if/else. Print both.

nums = [12, 7, 3, 8, 21, 14, 5]

even_list = []
odd_list = []

for num in nums:
    if num%2==0:
        even_list.append(num)
    else:
        odd_list.append(num)

print(f"Even List: {even_list}\nOdd List: {odd_list}")


# 5: Grade report: given the dictionary below, loop through it and print each student's name, score, and grade using the A/B/C/F rules from Part 1.
# scores = {"Asha": 92, "Ravi": 76, "Meera": 58, "Karan": 85}

scores = {"Asha": 92, "Ravi": 76, "Meera": 58, "Karan": 85}

for key, value in scores.items():
    if value >= 90:
        print(f"{key},{value},A")
    elif value >= 80:
        print(f"{key},{value},B")
    elif value >= 70:
        print(f"{key},{value},C")
    else:
        print(f"{key},{value},F")

# or (with one print statement)

scores = {"Asha": 92, "Ravi": 76, "Meera": 58, "Karan": 85}

for name, score in scores.items():
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "F"
    print(f"{name}: {score} (Grade {grade})")


# 6: List comprehensions: given nums = [3, 8, 12, 5, 20, 1], write one comprehension each to get:
# the squares of all numbers
# only the numbers greater than 5
# the doubled values of only the even numbers

nums = [3, 8, 12, 5, 20, 1]

print([n ** 2 for n in nums])
print([n for n in nums if n > 5])
print([n * 2 for n in nums if n % 2 == 0])

# Challenging

# 7: Number guessing game: the secret number is 7 (hardcode it). Use a while True loop to keep asking the user to guess. 
# Print "Too high" or "Too low" after each wrong guess, count the attempts, and when they're right, print "Correct! You took N attempts." and break. 
# (Don't worry about crashes if the user types letters. We fix that on Day 5.)

secret_number = 7

count = 1

guess_value = int(input('Guess the number: '))

while guess_value != 7:
    if guess_value>7:
        print("Too high!!")
    elif guess_value<7:
        print("Too low!!")
    else:
        print("You guessed it!")
    count += 1
    guess_value = int(input('Guess the number: '))

print(f"You took {count} attempts to guess the number.")

# or (a better version below)

secret_number = 7
attempts = 0

while True:
    guess = int(input('Guess the number: '))
    attempts += 1

    if guess > secret_number:
        print("Too high!")
    elif guess < secret_number:
        print("Too low!")
    else:
        print(f"Correct! You took {attempts} attempts.")
        break


# 8: Vowel counter: ask for a sentence and count how many vowels it has (a, e, i, o, u, upper or lower case). Print the count. Hint: lowercase the sentence, loop over each character, and use in "aeiou".

sentence = input("Enter a sentence: ")

count = 0

for char in sentence.lower():
    if char in "aeiou":
        count += 1

print(f"Your sentence has {count} vowels")


# 9: Dry-run + data extraction: given the data below, use a list comprehension to get the titles of posts with more than 100 likes. Then use a normal loop to compute the total likes of all posts. Before running, write a trace table for the loop on paper.
# posts = [
#     {"title": "Intro to Python", "likes": 150},
#     {"title": "Agents 101", "likes": 90},
#     {"title": "APIs Explained", "likes": 210},
#     {"title": "Git Tips", "likes": 40},
# ]

posts = [
    {"title": "Intro to Python", "likes": 150},
    {"title": "Agents 101", "likes": 90},
    {"title": "APIs Explained", "likes": 210},
    {"title": "Git Tips", "likes": 40},
]

print([post["title"] for post in posts if post["likes"]>100 ])

total_likes = 0

for allpost in posts:
    total_likes = total_likes + allpost["likes"]

print(f"Total likes of all posts: {total_likes}")
