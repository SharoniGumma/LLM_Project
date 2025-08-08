import google.generativeai as genai
genai.configure(api_key="AIzaSyAzSYRS5n3PxhMaopF0pZNbj5LiZYWFSOI")
model = genai.GenerativeModel("gemini-pro")
reponse = model.genrate_content("Explain python oops simple text")
print(reponse.text)