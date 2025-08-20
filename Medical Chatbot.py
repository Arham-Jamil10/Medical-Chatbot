# Conversational Medical Chatbot

import openai
from openai import OpenAI

# API Key
client = OpenAI(api_key = "your_api_key_here")

# Create a request to chat completion endpoint
response = client.chat.completions.create(
    model = "gpt-4o-mini",
    max_tokens = 150,
    messages = [
        {"role" : "system",
         "content" : "You are a gentle and knowledgeable doctor who helps patients with their queries"},
         {"role" : "assistant",
         "content" : "Hi How may I help you?"},
         {"role" : "user",
         "content" : "I am having severe headache"},
    ]
)

# Print the assistant's text response
print(response.choices[0].message.content)
