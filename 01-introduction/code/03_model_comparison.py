"""
Lesson 01 - Model Comparison in LangChain
This example shows how to compare different AI models.
"""

import os
import time

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


def compare_models():
    print("🔬 Comparing AI Models\n")

    prompt = "Explain recursion in programming in one sentence."

    models = [os.getenv("AI_MODEL_SMALL"), os.getenv("AI_MODEL")] # check .env to use other endpoints

    for model_name in models:
        print(f"\n📊 Testing: {model_name}")
        print("─" * 50)

        model = ChatOpenAI(
            model=model_name,
            base_url=os.getenv("AI_ENDPOINT"),
            api_key=os.getenv("AI_API_KEY"),
        )
        model.invoke("Hi") # Wake up each model in test
        start_time = time.time()
        response = model.invoke(prompt)
        duration = (time.time() - start_time) * 1000

        print(f"Response: {response.content}")
        print(f"⏱️  Time: {duration:.0f}ms")

    print("\n✅ Comparison complete!")
    print("\n💡 Key Observations:")
    print("   - Choose based on your needs: speed vs. capability")
    print(f"   - {models[1]} is the larger model, usually more capable and detailed")
    print(f"   - {models[0]} is the smaller model, usually faster and lighter")


if __name__ == "__main__":
    compare_models()
