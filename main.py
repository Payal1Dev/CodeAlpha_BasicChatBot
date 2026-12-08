# Rule-based  Ai ChatBot
print("hello!, Welcome to rule-based chatbot")
print("Ask me basic questions,say bye to exit!")
responses= {
    "hello" :"hi welcome. how can I help u?",
    "how are you?": "i am fine ,thanks",
    "who are you?" :" I am a smart chatbot",
    "bye!" : "goodbye!,have a nice day.",
}
# User message: Mai khud likhungi kyunki mere me input nahi chalta hai ):
user_messages = ["hello","how are you?","who are you?","what is python","bye!"]
for message in user_messages:
    clean_msg = message.lower().strip()
    print("\n User message",clean_msg)
    if clean_msg=="bye!":
        print("Bot response:-",responses["bye!"])
        break      
    elif clean_msg in responses:
         print("Bot response:-", responses[clean_msg])
    else:
        print("Sorrry! Mujhe nahi pata hai mujhse mat poochho na\n" \
    "mai sikh lunga na :)")


