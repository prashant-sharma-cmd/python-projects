import json

with open("questions.json",'r') as file:
    content = file.read()

data = json.loads(content)

score = 0
for question in data:
    print(question['question_text'])
    for index, options in enumerate(question['options']):
        print(index + 1, ".", options)
    user_answer = int(input("Enter your answer number: "))
    question['user_answer'] = user_answer
    if question['user_answer'] == question['correct_answer']:
        score = score + 1

score = 0

for index, question in enumerate(data):
    if question['user_answer'] == question['correct_answer']:
        score = score + 1
        result = "Correct Answer!"
    else :
        result = "Wrong Answer!"
    message = (f"{index + 1} {result} - Your answer: {question['user_answer']}, "
               f"Correct Answer: {question['correct_answer']}")
    print(message)


print(score, "/", len(data))