print("===================================")
print("WELCOME TO MUHAMMAD LAWAL'S QUIZ GAME")
print("===================================")

name = input("Enter your name: ")
print("Welcome,", name)
print("Answer the following questions.\n")

score = 0

# Question 1
answer = input("1. What is 5 + 5? ")
if answer == "10":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is 10.\n")

# Question 2
answer = input("2. What is the capital of Nigeria? ")
if answer.lower() == "abuja":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Abuja.\n")

# Question 3
answer = input("3. How many days are there in a week? ")
if answer == "7":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is 7.\n")

# Question 4
answer = input("4. Which programming language is this game written in? ")
if answer.lower() == "python":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Python.\n")

# Question 5
answer = input("5. What is 12 × 5? ")
if answer == "60":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is 60.\n")

# Question 6
answer = input("6. Who created this game? ")
if answer.lower() == "muhammad lawal":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Muhammad Lawal.\n")

print("===================================")
print("Quiz Completed!")
print("Player:", name)
print("Your final score is", score, "out of 6.")

if score == 6:
    print("Excellent! You got all the answers correct.")
elif score >= 4:
    print("Very Good! Keep it up.")
elif score >= 2:
    print("Good effort. Keep practicing.")
else:
    print("Don't give up. Try again!")
print("===================================")
