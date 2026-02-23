#making a mini chatbot

import datetime
import time

name=input("WELCOME,Please enter your name:):")
presenthour= datetime.datetime.now().hour

if 4<= presenthour<=11:
    print("GOOD MORNING,",name)

elif 11<= presenthour<=17:
    print("GOOD AFTERNOON,",name)

elif 17<= presenthour<=21:
    print("GOOD EVENING,",name)

else:
    print("GOOD NIGHT,",name)

print('WELCOME to our mini chatbot:)')
print("you can ask me any basic question, type 'bye' to exit" )

#adding dictionary of responses for mini chatbot

responses={
    "hello":"Hi, How may i help you?",
    "how are you":"I am fine,thankyou, How are you?",
    "Who are you": "I am you friend you can call me by anyname you want:)",
    "motivate me": "keep going, you can do it, don't feel demotivated,you are able to achieve anything you want:), i am here you can talk to me anytime",
    "I am feeling happy": "GOOD TO HEAR:)",
}

#function

def getresponseofbot(userquestion):
    userquestion= userquestion.lower()
    for eachkey in responses:
        if eachkey in userquestion:
            return responses[eachkey]
        
            return "i am not able to answer that question,i am in learning mode"
        
#take user input
while True:
    userinput=input("please ask your question")
    reply= getresponseofbot(userinput)
    print("bot response:",reply)

    if "bye" in userinput.lower():
        print("BYE,TAKE CARE:)")
        break
