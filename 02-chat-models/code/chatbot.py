# 1. Import required modules
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv
import os

# 2. Load environment variables
load_dotenv()

# 3. Create the ChatOpenAI model
model = ChatOpenAI(
        model=os.getenv("AI_MODEL"),
        base_url=os.getenv("AI_ENDPOINT"),
        api_key=os.getenv("AI_API_KEY")
    )

# 4. Initialize conversation history list with a SystemMessage for personality
messages = [
    SystemMessage(content="You are a helpful assistant. Give a short answer when not explicitly said otherwise.")
]
# 5. Loop
def chat():
    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if user_input.lower() in ("quit", "exit"):
            print(f"\nSee you soon! {len(messages)} messages in this conversation.")
            break
        if not user_input:
            continue

        messages.append(HumanMessage(content=user_input))

        try:
            response = model.invoke(messages)
            print(f"\nChatbot 🤖: {response.content}")

            messages.append(AIMessage(content=str(response.content)))

            if os.environ.get("CI") == "true":
                break

        except Exception as error:
            print(f"\nUnknown Error: {error}")
            messages.pop()

def main():
    print("🤖 Chatbot: What can I help you today?")
    print('(Type "quit" or "exit" to leave)\n')

    chat()

if __name__ == "__main__":
    main()
