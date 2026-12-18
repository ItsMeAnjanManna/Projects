# Easy

# 1: Create a list of 5 of your favorite movies. Print the first, the last, and the first three. Then add one more movie and print the list length.

movies = ["Iron Man", "Dark Knight", "A Beautiful Life", "12 Angry Men", "3 Idiots"]
print (movies[0])
print(movies[-1])
print(movies[:3])
movies.append("Rear Window")
print(f"Length of the movies list is: {len(movies)}")

# 2: Create a dictionary for yourself with keys name, age, city, skills (a list of 3 skills). Print your second skill and the whole dictionary.

details = {
    "name": "Anjan",
    "age": 30,
    "city": "Kolkata",
    "skills": ["DevOps", "Cricket", "Python"],
}

print(f"My second skill is: {details['skills'][1]}")

print(f"The entire details is below:\n{details}")


# 3: Given nums = [4, 8, 15, 16, 23, 42], print the sum, the min, the max, and the average (sum divided by length).

nums = [4, 8, 15, 16, 23, 42]
print(f"The sum of the list is: {sum(nums)}")
print(f"The minimum number of the given list is: {min(nums)}")
print(f"The maximum number of the given list is: {max(nums)}")
print(f"The average of the given list is: {sum(nums)/len(nums)}")


# Medium

# 4: Shopping list: start with cart = ["milk", "eggs"]. Add "bread", insert "butter" at the front, remove "eggs", then print the final cart and its length.

cart = ["milk","eggs"]
cart.append("bread")
cart.insert(0, "butter")
cart.remove("eggs")
print(f"The final cart is {cart}\nLength of the cart is {len(cart)}")


# 5: Duplicate remover: given emails = ["a@x.com", "b@x.com", "a@x.com", "c@x.com", "b@x.com"], print how many unique emails there are and print them in alphabetical order. Hint: set() then sorted().

emails = ["a@x.com", "b@x.com", "a@x.com", "c@x.com", "b@x.com"]

print(f"The number of unique emails is: {len(set(emails))}")
print(f"Unique emails of the list are: {sorted(set(emails))}")


# 6: Dictionary lookup: given the dictionary below, print each student's name and score, then print the one that doesn't exist safely using .get() with the default "Not found":
# scores = {"Asha": 88, "Ravi": 72, "Meera": 95}
# Look up "Karan" safely. Then add "Karan": 80 and update "Ravi" to 75.

scores = {"Asha": 88, "Ravi": 72, "Meera": 95}

for key, value in scores.items():
    print(f"{key} got {value} marks.")

print(scores.get("Karan", "Not found"))  # Not found  <- what was asked

scores["Karan"] = 80

scores["Ravi"] = 75

for key, value in scores.items():
    print(f"{key} got {value} marks.")


# Challenging

# 7: Nested data: given the data below, print the name of the second user, then the wind speed, then the number of total skills across all users (use len() on each skills list and add them).
# data = {
#     "users": [
#         {"name": "Asha", "skills": ["python", "sql"]},
#         {"name": "Ravi", "skills": ["js", "html", "css"]},
#     ],
#     "meta": {"wind": {"speed": 12}}
# }

data = {
    "users": [
        {"name": "Asha", "skills": ["python", "sql"]},
        {"name": "Ravi", "skills": ["js", "html", "css"]},
    ],
    "meta": {"wind": {"speed": 12}}
}

print(f"Second user is: {data["users"][1]["name"]}")
print(f"Wind speed is: {data["meta"]["wind"]["speed"]}")

total_skills = 0

for i in data["users"]:
    total_skills = total_skills + len(i["skills"])

print(f"The total number of skills is: {total_skills}")


# 8: Word tracker: given words = ["ai", "python", "ai", "web", "python", "ai"], build a dictionary that counts each word, so the result is {"ai": 3, "python": 2, "web": 1}. You haven't learned loops yet, so here's the pattern to use (type it and make sure you understand it):
# counts = {}
# for word in words:
#     counts[word] = counts.get(word, 0) + 1
# print(counts)
# Then explain, in a code comment, what counts.get(word, 0) + 1 does for a word it has never seen before versus one it has seen.

words = ["ai", "python", "ai", "web", "python", "ai"]

word_count = {}

for word in words:
    # .get(word, 0) looks up the current count for this word.
    # - Never seen before: the key doesn't exist, so .get returns the default 0,
    #   and 0 + 1 = 1 starts the count.
    # - Seen before: .get returns the stored count (say 2), and 2 + 1 = 3
    #   updates it.
    word_count[word] = word_count.get(word, 0) + 1
print(word_count)


# 9: Set math: given python_users = {"Asha", "Ravi", "Meera"} and js_users = {"Ravi", "Karan", "Meera"}, print who knows both, who knows only Python, and the total number of unique people.

python_users = {"Asha", "Ravi", "Meera"}

js_users = {"Ravi", "Karan", "Meera"}

print(f"People who know both are: {python_users & js_users}")
print(f"People who know only Python are: {python_users - js_users}")
print(f"The total number of unique people is: {len(python_users | js_users)}") 
