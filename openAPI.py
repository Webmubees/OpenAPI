from google import genai

# Initialize the client
client = genai.Client(api_key="AIzaSyDgSmzjeOf2FNHDSJdqahou3CZCTMuloVQ")

# Create a chat session
chat = client.chats.create(model="gemini-2.5-pro")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting chat. Goodbye! 👋")
        break

    # Send message to Gemini Pro
    response = chat.send_message(user_input)

    # Latest SDK: response.text contains the AI reply
    print("AI:", response.text)
