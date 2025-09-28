from textblob import TextBlob
from colorama import Fore, Style, init
from datetime import datetime

init(autoreset=True)
def get_sentiment_type(polarity):
    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"
def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    return polarity, get_sentiment_type(polarity)
def display_response(text,sentiment_type):
    print(f"{Fore.CYAN}You said: {text}")
    print(f"{Fore.GREEN}Sentiment: {sentiment_type}")
def show_history(history):
    print(f"{Fore.YELLOW}\nConversation History:")
    for i,entry in enumerate(history,1):
        timestamp, text, sentiment = entry
        print(f"{i}. [{timestamp}] {text} - {sentiment}")
    print()
def run_chatbot():
    conversation_history=[]
    print(f"{Fore.MAGENTA}Sentiment Chatbot is running. Type 'history' to view past messages or 'exit' to quit. \n")
    while True:
        user_input=input("You: ").strip().lower()
        if user_input == "exit":
           print(f"{Fore.MAGENTA}Goodbye!")
           break
        elif user_input == "history":
            show_history(conversation_history)
            continue
        polarity,sentiment=analyze_sentiment(user_input)
        display_response(user_input,sentiment)
        timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        conversation_history.append((timestamp,user_input,sentiment))
run_chatbot()