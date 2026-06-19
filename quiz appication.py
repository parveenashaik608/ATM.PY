quiz = [
    {
        "question":
        "What is the capital of India?",
        "options":
        [
            "A. Delhi",
            "B. Mumbai",
            "C. Chennai",
            "D. Kolkata"
        ],
        "answer": "A"
    },
    {
        "question":
        "Which language is used for AI?",
        "options":
        [
            "A. Python",
            "B. HTML",
            "C. CSS",
            "D. XML"
        ],
        "answer": "A"
    },
    {
        "question":
        "Who developed Python?",
        "options":
        [
            "A. Dennis Ritchie",
            "B. Guido van Rossum",
            "C. James Gosling",
            "D. Elon Musk"
        ],
        "answer": "B"
    }
]
score = 0
for q in quiz:
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)
    answer = input("Enter Answer: ").upper()
    if answer == q["answer"]:
        print("Correct")
        score += 1
    else:
        print("Wrong. Correct Answer:",q["answer"])
total = len(quiz)
percentage = (score / total) * 100
print("\n===== RESULT =====")
print("Score:", score, "/", total)
print("Percentage:", percentage)