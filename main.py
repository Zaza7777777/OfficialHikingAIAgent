from agent import chat, reset_history


def main() -> None:
    print("=" * 60) # just styling things over here
    print("  HikePlanner AI")
    print("  Type 'quit' to exit  |  'reset' to start over")
    print("=" * 60)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye — hike safe!")
            break

        if not user_input:
            continue

        match user_input.lower():
            case "quit" | "exit":
                print("Goodbye — hike safe!")
                break
            case "reset":
                reset_history()
                print("Conversation reset. Let's plan a new hike!")
            case _:
                reply = chat(user_input)
                print(f"\nAssistant: {reply}")


if __name__ == "__main__":
    main()