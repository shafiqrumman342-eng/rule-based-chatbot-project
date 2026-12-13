import random
import re

from colorama import Fore, init

init(autoreset=True)

subjects = {
    "mathematics": [
        "Practice algebra equations for 20 minutes.",
        "Solve three word problems without looking at the solution.",
        "Review fractions and percentages.",
    ],
    "science": [
        "Create a diagram of the water cycle.",
        "Review Newton's three laws of motion.",
        "Write a short summary of the process of photosynthesis.",
    ],
    "programming": [
        "Write a small Python program using a loop.",
        "Review variables, conditions, and functions.",
        "Fix or explain a short piece of code.",
    ],
    "history": [
        "Create a timeline of an important historical period.",
        "Compare two causes of a historical event.",
        "Summarize a primary source in your own words.",
    ],
}

jokes = [
    "Why was the math book sad? It had too many problems!",
    "Why did the student eat their homework? The teacher said it was a piece of cake!",
    "Why are computers good at school? They have a lot of memory!",
]

quiz_questions = [
    {
        "question": "What is 12 x 8?",
        "answer": "96",
    },
    {
        "question": "What process do plants use to turn sunlight into energy?",
        "answer": "photosynthesis",
    },
    {
        "question": "Which programming language is commonly used for data science and AI?",
        "answer": "python",
    },
]


def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())


def recommend_topic():
    print(Fore.CYAN + "EducationalBot: Choose Mathematics, Science, Programming, or History.")
    preference = normalize_input(input(Fore.YELLOW + "You: "))

    if preference in subjects:
        suggestion = random.choice(subjects[preference])
        print(Fore.GREEN + f"EducationalBot: {suggestion}")
        print(Fore.CYAN + "EducationalBot: Would you like another topic? (yes/no)")
        answer = normalize_input(input(Fore.YELLOW + "You: "))

        if answer == "yes":
            recommend_topic()
        elif answer != "no":
            print(Fore.RED + "EducationalBot: Please answer yes or no.")
            recommend_topic()
    else:
        print(Fore.RED + "EducationalBot: Sorry, I do not have study resources for that subject.")
        recommend_topic()


def study_tips():
    print(Fore.CYAN + "EducationalBot: How much time do you have to study, in minutes?")
    minutes = normalize_input(input(Fore.YELLOW + "You: "))

    if minutes.isdigit():
        print(Fore.GREEN + f"EducationalBot: For a {minutes}-minute study session:")
        print(Fore.GREEN + "- Review one clear learning goal.")
        print(Fore.GREEN + "- Study actively: take notes and do practice problems.")
        print(Fore.GREEN + "- Take a short break before reviewing what you learned.")
    else:
        print(Fore.RED + "EducationalBot: Please enter a number of minutes.")


def ask_quiz():
    question = random.choice(quiz_questions)
    print(Fore.CYAN + f"EducationalBot: {question['question']}")
    answer = normalize_input(input(Fore.YELLOW + "You: "))

    if answer == question["answer"]:
        print(Fore.GREEN + "EducationalBot: Correct! Great work.")
    else:
        print(Fore.RED + f"EducationalBot: Not quite. The answer is {question['answer']}.")


def tell_joke():
    print(Fore.YELLOW + f"EducationalBot: {random.choice(jokes)}")


def show_help():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + "- Recommend a study topic (say 'recommend')")
    print(Fore.GREEN + "- Create a study plan (say 'study')")
    print(Fore.GREEN + "- Ask a quiz question (say 'quiz')")
    print(Fore.GREEN + "- Tell an educational joke (say 'joke')")
    print(Fore.CYAN + "Type 'exit' or 'bye' to end.\n")


def chat():
    print(Fore.CYAN + "Hello! I'm EducationalBot.")
    name = input(Fore.YELLOW + "Your name? ").strip()
    if not name:
        name = "Student"
    print(Fore.GREEN + f"Nice to meet you, {name}! Ready to learn?")

    show_help()

    while True:
        user_input = normalize_input(input(Fore.YELLOW + f"{name}: "))

        if "recommend" in user_input or "suggest" in user_input:
            recommend_topic()
        elif "study" in user_input or "tip" in user_input:
            study_tips()
        elif "quiz" in user_input or "question" in user_input:
            ask_quiz()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "EducationalBot: Keep learning. Goodbye!")
            break
        else:
            print(Fore.RED + "EducationalBot: Could you rephrase? Type 'help' to see what I can do.")


if __name__ == "__main__":
    chat()
