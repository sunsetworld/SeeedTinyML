from ollama import chat
from ollama import ChatResponse

r = open("reasons.txt")
prompt = """
    Our programming friend here (I, the person who made this) is not doing his work. 
    Read through the .json file and generate reasons why he might want to lock in and work on his programming in the moment.
    Keep the response to 2 short sentences long. Encourage this person to work on their stuff.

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