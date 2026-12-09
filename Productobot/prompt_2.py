from ollama import chat
from ollama import ChatResponse

r = open("reasons.txt")
prompt = """
    Our programming friend here (I, the person who made this) is doing his work. 
    Read through the .json file and generate reasons why he should continue onwards.
    Keep the response to 2 sentences long. Encourage this person to work on their stuff.

    Reasons:

    Response:
"""
response: ChatResponse = chat(
  model='gemma3:4b',
  messages=[
    {
      'role': 'user',
      'content': prompt + r.read(),

    },
  ],
)
# or access fields directly from the response object
print(response.message.content)