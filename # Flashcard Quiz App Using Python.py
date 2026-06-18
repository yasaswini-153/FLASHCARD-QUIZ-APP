# Flashcard Quiz App Using Python

flashcards = {
    "What is the capital of India?": "Delhi",
    "Who invented Python?": "Guido van Rossum",
    "What does CPU stand for?": "Central Processing Unit",
    "What is 5 + 5?": "10",
    "Which language is used for Python programming?": "Python"
}

score = 0

print("=" * 40)
print("      FLASHCARD QUIZ APP")
print("=" * 40)

for question, answer in flashcards.items():
    user_answer = input(f"\n{question}\nAnswer: ")

    if user_answer.strip().lower() == answer.lower():
        print("✅ Correct!")
        score += 1
    else:
        print("❌ Wrong!")
        print("Correct Answer:", answer)

print("\n" + "=" * 40)
print("Quiz Completed!")
print(f"Your Score: {score}/{len(flashcards)}")

percentage = (score / len(flashcards)) * 100
print(f"Percentage: {percentage:.2f}%")

if percentage >= 80:
    print("Excellent Performance!")
elif percentage >= 60:
    print("Good Job!")
else:
    print("Keep Practicing!")