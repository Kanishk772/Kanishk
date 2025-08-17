import colorama
from colorama import Fore,Style
from textblob import TextBKlob
colorama.init()
print(f"{Fore.CYAN}Welcome to sentiment detection {Style.RESET_ALL}")
user = input(f"{Fore.RED}Please enter your name : {Style.RESET_ALL}")
if not user : 
    user = "Missing"
a = []
while True : 
    user_input = input(f"{Fore.GREEN}>>{Style.RESET_ALL}").strip()
    if not user_input :
        print(f"{Fore.RED}Please enter some text or a valid command{Style.RESET_ALL}")
        continue 
    if user_input.lower() == "exit" :
        print(f"\n{Fore.RED}Exitting sentiment{user}{Style.RESET_ALL}") 
        break
    elif user_input.lower() == "reset" :
        a.clear()
        print(f"\n{Fore.RED}All clear{Style.RESET_ALL}") 
        continue
    elif user_input.lower() == "history":
         if not a : 
            print(f"{Fore.YELLOW}No history{Style.RESET_ALL}")
         else :
            print(f"{Fore.GREEN}Conversation history{Stlye.RESET_ALL}")
            for idx,(text,polarity,sentiment_type)in enumerate (a,start=1):
                if sentiment_type == "positive":
                    color = Fore.GREEN
                elif sentiment_type == "negative":
                    color = Fore.RED
                else :
                    color = Fore.YELLOW
                print(f"{idx}.{color}{text}"f"(Polarity:{polarity:.2f},{sentiment_type}){Style.RESET_ALL}")
         continue
    polarity = Textblock(user_input).sentiment.polarity
    if polarity > 0.25:

        sentiment_type = "Positive"

        color = Fore.GREEN

        

    elif polarity < -0.25:

         sentiment_type = "Negative"

         color = Fore.RED



    else:

         sentiment_type = "Neutral"

         color = Fore.YELLOW



# Store in history

    conversation_history.append((user_input, polarity, sentiment_type))

# Print result with color, emojis, and polarity

    print(f"{color}{emoji} {sentiment_type} sentiment detected! "

    f"(Polarity: {polarity:.2f}){Style.RESET_ALL}")

