from crewai import Crew
from agents import multi_purpose_agent
from tasks import hate_speech_task, book_review_task, word_meaning_task

def show_menu():
    print("\nSelect Task:")
    print("1. Hate Speech Detection")
    print("2. Book Review")
    print("3. Word Meaning + Usage + Synonyms")

def get_task(choice):
    if choice == "1":
        return hate_speech_task
    elif choice == "2":
        return book_review_task
    elif choice == "3":
        return word_meaning_task
    else:
        return None

if __name__ == "__main__":
    show_menu()
    choice = input("Enter task number: ")

    selected_task = get_task(choice)

    if not selected_task:
        print("Invalid choice.")
        exit()

# customised user input for each task
    if selected_task == hate_speech_task:
        user_input = input("Enter your text: ")
    elif selected_task == book_review_task:
        user_input = input("Enter your book name: ")
    elif selected_task == word_meaning_task:
        user_input = input("Enter your word: ")

    crew = Crew(
        agents=[multi_purpose_agent],
        tasks=[selected_task],
        memory=False,
        verbose=True,
    )

    result = crew.kickoff(inputs={"input_text": user_input})

    print("\nResult:\n")
    print(result)