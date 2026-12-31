#this will contain the main working loop for the project

def run():
    print("MERA is running, Type 'quit' to exit.")
    while True:
        user_input = input("> ").strip()
        if user_input.lower() == "quit":
            print("Goodbye!")
            break
        print(f"You said: {user_input}")