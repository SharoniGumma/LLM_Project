import openai
openai.api_key = your_APIkey
openai.api_base = "https://api.groq.com/openaiv1"
response = openai.ChatCompletion.create(
    model="llama3-8b-8192",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Tell me about the solar System."}
    ]

)
print(response['choices'][0]['message']['content'])