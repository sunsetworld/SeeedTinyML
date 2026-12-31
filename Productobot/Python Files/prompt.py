from ollama import chat
from ollama import ChatResponse

r = input("Enter the task that you want to do. \n")
prompt = """
I am autistic and potentially have ADHD too, and I struggle with getting tasks done. I want to use this program to help.
Your task is to generate a set of step-by-step instructions based on a given task. I give you instructions, you break 'em down.
Keep these instructions clear and concise, the SMART method basically. Ideally not too long so that it can be done simply.
Format the step by step instructions like this: 1:, 2:, 3:, 4:.... This will make it easier to format later on.
NO CODE EXAMPLES. Provide the step-by-step instructions ONLY. Don't prompt the user for a response, since this will be displayed.
    Task:

    Response:
"""
response: ChatResponse = chat(
  model='gemma3:4b',
  messages=[
    {
      'role': 'user',
      'content': prompt + r,

    },
  ],
)
# or access fields directly from the response object
print(response.message.content)