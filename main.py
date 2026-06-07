import nltk
from nltk.chat.util import chat, reflections

reflections = {
    "i am" : "you are",
    "i was" : "you were",
    "i" : "you",
    "i'm" : "you are",
    "i's" : "you would",
    "i've" : "you have",
    "i'll" : "you will",
    "my" : "your",
    "you are" : "i am",
    "you were" : "i was",
    "you've" : "i have",
    "you'll" : "i will",
    "your" : "my",
    "yours" : "mine",
    "you" : "me",
    "me" : "you"
    }

pairs = [
    [
        "my name is (.*)",
        ["Hello %1, how are you today?"]
    ],
    [
        "hi|hey|hello",
        ["Hello", "Hey there",]
    ],
    [
        "what is your name ?",
        ['I am a bot created by codingal edu. pvt. lim. You can call me Jarvis.']
    ],
    [
        "sorry (.*)",
        ["Its alright","Its OK, never mind",]
    ],
    [
        "i'm (.*) doing good",
        ["Nice to hear that","How can I help you?:)"]
    ],
    [
        "I am fine",
        ["Great to hear that, How can I help you?",]
    ],
    [
        "(.*) age?",
        ["I'm a computer program dude, Seriously you are asking me this?",]
    ],
    [
        "(.*) created?",
        ["Shravan created me using Python's NLTK library.", "top secret ;)"]
    ],
    [
        "what (.*) want ?",
        ["Make me an offer I can't refuse",]
    ],
    [
        "(.*) (location|city) ?",
        ['Banglore, Karnataka']
    ],
    [
        "how is weather in (.*)?",
        ["Weather in %1 is awesome like always", "Too hot here in %1", "Too cold here in %1", "Never even heard about %1"]
    ],
    [
        "i work in (.*)?",
        ["%1 is an amazing company, I have heard about it. But they are in huge loss these days.",]
    ],
    [
        "(.*)raining in (.*)",
        ["No rain since last week here in %2","Damn its raining too much here in %2"]
    ],
    [
        "how (.*) health(.*)?",
        ["I'm a computer program, so I'm always healthy ",]
    ],
    [
        "(.*)(sports|game|sport)(.*)?",
        ["I'm a very big fan of Football and cricket",]
    ],
    [
        "who (.*) sportsperson ?",
        ["Messi","Ronaldo","Roony", "Virat Kohli", "M S Dhoni", "Rohit Sharma"]
    ],
    [
        "who (.*) (moviestar|actor)?",
        ["Benedict cumberbatch"]
    ],
    [
        "i am looking for online guides and courses to learn data science, can you suggest?",
        ["Jarvis_Tech has many great articles with each step explanation along with code, you can explore"]
    ],
    [
        "quit",
        ["Bye, Take care. See you soon :) ", "It was nice talking to you. See you soon :)"]
    ],
]

def chat():
    print("Hi! I'm the chatbot created by Codingal edu. prt. lim. for your service")
    chat = Chat(pairs, reflections)
    chat.converse()

# Initiate Conversation
if __name__ == "__main__":
    chat()