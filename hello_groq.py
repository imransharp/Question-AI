# Ask user to type any question
# Send that question to Groq AI
# Print the AI answer

from groq import Groq


question = input("What you want to research ?   ")

api_key = ""

client = Groq(api_key=api_key,)

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": question,
        }
    ],
    model = "llama-3.3-70b-versatile",
)

print(chat_completion.choices[0].message.content)
