dic={}
with open("C:\\Users\\Leader Tech\\OneDrive\\Desktop\\ChatBot\\AIChatbot.txt","r") as data:
      for line in data:
         line=line.strip()
         parts=line.split(":",1)
         if len(parts) < 2:   
            continue
         parts[0]=parts[0].strip()
         parts[1]=parts[1].strip()
         dic[parts[0]]=parts[1]

while(True):
    input_user=input("You: ")
    input_user=input_user.lower()
    if input_user=="bye" :
        respone="Goodbye"
        print("Bot: Goodbye")
        break
        
    elif input_user in dic:
        respone=dic[input_user]
        print("Bot:",respone)
    else:
        respone=" Sorry, I don't understand that yet."
        print("Bot:",respone)
    with open("C:\\Users\\Leader Tech\\OneDrive\\Desktop\\ChatBot\\Answer.txt","a") as history:
        history.write("You: "+input_user+"\n")
        history.write("Bot: "+respone+"\n")

