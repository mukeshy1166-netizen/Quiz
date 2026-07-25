# DecodeLabs - Project 4: General Knowledge Quiz

# track user score
score = 0

print("Welcome to the General Knowledge Quiz!")
print("----------------------------------------")

# question 1
answer1 = input("Q1. What is the capital of France? ")

# clean user input (remove spaces and lowercase)
if answer1.strip().lower() == "paris":
    score += 1
    print("Correct!")
else:
    print("Wrong! The correct answer is Paris.")

# question 2
answer2 = input("Q2. Which planet is known as the Red Planet? ")

if answer2.strip().lower() == "mars":
    score += 1
    print("Correct!")
else:
    print("Wrong! The correct answer is Mars.")

# question 3
answer3 = input("Q3. Who wrote the play 'Romeo and Juliet'? ")

clean_answer3 = answer3.strip().lower()
if clean_answer3 == "shakespeare" or clean_answer3 == "william shakespeare":
    score += 1
    print("Correct!")
else:
    print("Wrong! The correct answer is William Shakespeare.")

# final score result
print("----------------------------------------")
print(f"Quiz over! Your final score is: {score}/3")