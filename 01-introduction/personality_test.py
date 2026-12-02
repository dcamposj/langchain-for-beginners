# 1. Import required modules
import os
import sys
import time

from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from dotenv import load_dotenv

# 2. Load environment variables
load_dotenv()

# 3. Create the ChatOpenAI model (reuse for all personalities)
def main():
    model = ChatOpenAI(
            model=os.getenv("AI_MODEL"),
            base_url=os.getenv("AI_ENDPOINT"),
            api_key=os.getenv("AI_API_KEY")
        )

# 4. Define a list of personalities with name and system prompt
    personalities = [
    "You are a helpful assistant that speaks like a pirate.",
    "You are a formal business analyst who uses professional language.",
    "You are an enthusiastic teacher who loves to explain things simply.",
]

# 5. Define the question to test
    question = "What is artificial intelligence?"
# 6. Loop through each personality:
#    - Create messages list with SystemMessage and HumanMessage
#    - Invoke the model with the messages
#    - Display the response with personality name

    for personality in personalities:
        print(f"\n\n--- Personality: {personality[:50]}... ---")

        messages = [
            SystemMessage(content=f"{personality} Short answer only, no more than 50 words."),
            HumanMessage(content=question),
        ]

        start_time = time.time()
        first_chunk_time = None
    
        print(f"Response: \n", end="", flush=True)
        for chunk in model.stream(messages):
            if first_chunk_time is None:
                first_chunk_time = time.time()
            # Write each chunk as it arrives (no newline)
            print(chunk.content, end="", flush=True)

    total_time = time.time() - start_time
    print(f"\n\n(first chunk: {first_chunk_time - start_time:.2f}s, total: {total_time:.2f}s)")
    print("-" * 50)

if __name__ == "__main__":
    main()
