from ollama import chat
from ollama import ChatResponse
import shutil
import datetime
import os
def generate_prompt():
  r = input("Enter the task that you want to do. \n")
  prompt = """
  I am autistic and potentially have ADHD too, and I struggle with getting tasks done. I want to use this program to help.
  Your task is to generate a set of step-by-step instructions based on a given task. I give you instructions, you break 'em down.
  Keep these instructions clear and concise, the SMART method basically. Ideally not too long so that it can be done simply.
  Format the step by step instructions like this: 1:, 2:, 3:, 4:.... This will make it easier to format later on.
  NO CODE EXAMPLES. Provide the step-by-step instructions ONLY. DO NOT ASK A REPLY PROMPT.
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
  print(response.message.content)
  # Get the current date & time
  dt = datetime.datetime.now()
  dday = dt.strftime("%d")
  dmonth = dt.strftime("%m")
  dyear = dt.strftime("%y")
  dhour = dt.strftime("%H")
  dminute = dt.strftime("%M")
  dsecond = dt.strftime("%S")
  datefile = f"prompt-{dday}-{dmonth}-{dyear}-{dhour}-{dminute}-{dsecond}"
  print(datefile)
  # Create Prompt Folder if it doesn't exist
  if not os.path.isdir("Prompts/"):
     os.makedirs("Prompts/")
  # Get File Path
  promptpath = "Prompts/"
  datefile = os.path.join(promptpath, datefile)
  print(datefile)
  # Generate a new file
  with open(datefile + ".txt", "a+", encoding="utf-8") as f:
      f.write(str(response.message.content))
  # Convert created file to .md
  shutil.copyfile(datefile + ".txt", datefile + ".md")
generate_prompt()
