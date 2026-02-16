import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Get API key from environment
api_key = os.getenv("OPENAI_API_KEY")

# Create OpenAI client
client = OpenAI(api_key=api_key)


def chat():
    """
    Simple CLI chat application using the OpenAI Responses API.
    Maintains conversation history across turns.
    """

    # Conversation history stored locally (no global keyword needed)
    messages = []

    print("Chat started. Type 'exit' to quit.\n")

    while True:
        # Get user input
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        # Create properly structured user message
        user_message = {
            "role": "user",
            "content": [
                {"type": "input_text", "text": user_input}
            ]
        }

        # Add user message to history
        messages.append(user_message)

        try:
            # Send full conversation history to the model
            response = client.responses.create(
                model="gpt-5-nano",
                input=messages
            )

            # Extract clean text output
            assistant_reply = response.output_text

            print(f"Assistant: {assistant_reply}\n")

            # Assistant messages must use output_text
            messages.append({
                "role": "assistant",
                "content": [
                    {"type": "output_text", "text": assistant_reply}
                ]
            })

        except Exception as e:
            print("An error occurred:", e)


# Run chat app
if __name__ == "__main__":
    chat()
