"""import pandas as pd

print(pd.__version__)"""

"""import pandas as pd
import hashlib
data = {
    "Name": ["Tanuja", "Rahul", "Sneha"],
    "Age": [21, 22, 20],
    "City": ["Baramati", "Pune", "Mumbai"]
}

df = pd.DataFrame(data)

print(df)

import hashlib
print("hi")"""

print("Hello! I am Mini AI 🤖")
print("Type 'okay...bye' to exit")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("AI: Hello! How are you?")

    elif user == "I am fine!😊":
        print("AI:Okay")

    elif user == "what is your name and where you're live":
        print("AI: My name is Mini AI from a computer...and yours??")

    elif user== "I am Tanuja from Baramati":
        print("nice to meet you tanuja...")   

    elif user == "okay...bye":
        print("AI: Goodbye! 👋")
        break

    else:
        print("AI: Sorry, I don't understand.")