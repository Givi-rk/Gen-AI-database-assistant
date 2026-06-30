from chatbot import system
from translator import translate_table_name
history=[]
def show_help():
    print("=======AVAILABLE COMMANDS=======\n" \
    "/help - show available commands\n" \
    "/history - Show previous conversations\n" \
    "/clear - Clear chat history\n" \
    "/test - Run chatbot and translator tests\n" \
    "/translate - Translate description into MySQL table name\n" \
    "exit/quit - Exit the chatbot\n" \
    "====================================="
    )
def show_history():
    if not history:
        print("No chat history")
    else:
        print("\n======CHAT HISTORY======")
        for user,bot in history:
            print(f"\nYou:{user}")
            print(f"Bot:{bot}\n")
def clear_history():
    history.clear()
    print("Chat history cleared.")
def run_test():
    print("\n===== DATABASE CHATBOT TESTS =====")

    chatbot_questions = [
        "What is SQL?",
        "What is normalization?",
        "Explain indexing.",
        "What is query optimization?",
        "Write a SQL query to display all employees.",
        "What is a transaction?",
        "Tell me a joke.",
        "Who is Virat Kohli?",
        "Recommend a movie.",
        "What is the capital of India?"
    ]
    for question in chatbot_questions:
        print(f"\n You:{question}")
        reply=system(question)
        print(f"Bot:{reply}\n")
        history.append((question,reply))
    print("\n===== TABLE NAME TRANSLATOR TESTS =====")

    translator_inputs = [
        "Store employee details",
        "Customer shipping addresses",
        "Warehouse products",
        "Hospital patient information"
    ]
    for description in translator_inputs:
        table=translate_table_name(description)
        print(f"\nInput:{description}")
        print(f"Table_name:{table}")
        history.append((description,table))
    print("=================================")
print("DATABASE ENGINEER CHATBOT")
print("Type /help to see available commands.")
while True:
    user_input=input("\nYou:")
    if user_input.lower()in ["exit","quit"]:
        print("Goodbye!")
        break
    elif user_input=="/help":
        show_help()
    elif user_input=="/history":
        show_history()
    elif user_input=="/clear":
        clear_history()
    elif user_input=="/test":
        run_test()
    elif user_input=="/translate":
        description=input("Enter table description:")
        result=translate_table_name(description)
        print('Generated table name:',result)
        history.append((description,result))
    else:
        reply=system(user_input)
        print(f"Bot:{reply}\n")
        history.append((user_input,reply))