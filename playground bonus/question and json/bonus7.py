import json
with open("questions.json", 'r') as file:
    content = file.read()

data = json.loads(content)


for question in data:
    print(question["question_text"])
    for index, alternative in enumerate(question["alternatives"], start = 1):
        print(index, "-", alternative)
    user_choice = int(input("Enter your answer: "))
    question["user_choice"] = user_choice

score = 0

for index, question in enumerate(data, start = 1):
    if question["user_choice"] == question["correct_answer"]:
        score = score + 1
        result = "Correct Answer"
    else:
        result = "Wrong Answer"

    message = f"{index} {result} - Your answer: {question['user_choice']}, " \
              f"Correct Answer: {question['correct_answer']}"
    print(message)
print("Score: ", score, "/", len(data))