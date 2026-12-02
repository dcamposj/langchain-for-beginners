"""
Provider-Agnostic Model Initialization
Run: python 02-chat-models/code/04_init_chat_model.py

This example demonstrates init_chat_model() with OpenAI compatible endpoint adapted to a Ollama local server.

🤖 Try asking GitHub Copilot Chat (https://github.com/features/copilot):
- "What are the advantages of init_chat_model over using ChatOpenAI directly?"
- "How would I switch from this to Azure AI using init_chat_model?"
"""

import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage

# Load environment variables
load_dotenv()


def ollama_example():
    """
    Demonstrate init_chat_model() with OpenAI-compatible endpoint.
    """
    print("\n=== init_chat_model() with an OpenAI-compatible endpoint ===\n")


    endpoint = os.getenv("AI_ENDPOINT", "")
    model_name = os.getenv("AI_MODEL", "llama3.2")

    print(f"🔗 Using endpoint: {endpoint}")
    print(f"🤖 Using model: {model_name}\n")

    # Format: "<provider>:<model_name>", plus the connection details
    model = init_chat_model(
        f"openai:{model_name}",
        base_url=endpoint,
        api_key=os.getenv("AI_API_KEY"),
    )

    response = model.invoke([
        HumanMessage(content="What is LangChain in one sentence?")
    ])

    print("✅ Response:", response.content)


def switching_providers_concept():
    """Show how init_chat_model() enables easy provider switching."""
    print("\n=== Provider Switching Concepts ===\n")
    print("init_chat_model() makes switching between providers simple:\n")

    print("  # OpenAI-compatible endpoint (Ollama, Gemini, OpenAI...)")
    print('  model = init_chat_model("openai:llama3.2", base_url=..., api_key=...)')
    print()
    print("  # Azure AI")
    print('  model = init_chat_model("azure_ai:gpt-5-mini")')
    print()
    print("  # Anthropic")
    print('  model = init_chat_model("anthropic:claude-3-5-sonnet-20241022")')
    print()
    print("  # Google")
    print('  model = init_chat_model("google-genai:gemini-pro")')
    print()
    print("💡 Same interface, different providers - just change the model string!")


def main():
    print("🔌 Provider-Agnostic Initialization\n")
    print("=" * 60)

    try:
        ollama_example()
        switching_providers_concept()

        print("\n" + "=" * 60)
        print("\n📚 Key Takeaways:")
        print("  - Use '<provider>:<model>' format with init_chat_model()")
        print("  - 'openai:' works with any OpenAI-compatible endpoint, like Ollama")
        print("  - Connection details come from your .env file")
        print("  - init_chat_model() provides a unified interface across providers")
        print()
    except ImportError as error:
        print(f"⚠️  Missing dependency: {error}")
    except Exception as error:
        print(f"❌ Error: {error}")
        print("\n💡 Make sure your .env file has:")
        print("   - AI_ENDPOINT=http://localhost:11434/v1")
        print("   - AI_MODEL set to a model from 'ollama list'")
        print("   - Ollama is running ('ollama ps')")


if __name__ == "__main__":
    main()
