#Rule based AI pythone Chatbot
import datetime
import time

name=input("Aslamoalikum,enter you name: ")
presenthour=datetime.datetime.now().hour

if 5 <= presenthour <= 11:
    print("Good morning , ",name)
elif 11 <= presenthour <=17:
    print("Good afternoon, ",name)
elif 17 <= presenthour <=20:
    print("Good evening , ",name)
else:
    print("Good night,",name)


print("Asalamoalikum! Welcome to AI chatBot.")
print("You can ask me basic questions and type'BYE' to exit the project.")

#CHATBOT MEMORY CREATION , [ dictionary of responses ]

responses={
    "Hello":"Hy,How can I help you?",
    "How are you?":"I am very fine.Thank you.",
    "who are you?":"I am smart AI chatBot",
    "motivate me":"keep going .Every bug of your project makes you better developer."
}

#Method/Function to get response of chatBot

def getResponseBot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachkey in responses:
        if eachkey.lower() in userQuestion:
            return responses[eachkey]

    return "I am not able to tell you that yet."

#Take user input


while True:
    userinput=input("Please ask your question:")
    reply=getResponseBot(userinput)
    print("Bot is thinking...")
    time.sleep(2)
    print("Bot Response :",reply)

    if"bye" in userinput.lower():
        break