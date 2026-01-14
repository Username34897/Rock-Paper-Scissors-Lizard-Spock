#This makes random numbers possible
import random
#This makes it able for you to imput a hand
hand = input("Which do you pick? (Rock, Paper, Scissors, Lizard, Spock) ")
print(hand)
#This is what the bot can choose
botList = ['Rock', 'Paper', 'Scissors', 'Lizard', 'Spock']
#This makes a bot choose a random hand
botHand = random.choice(botList)
print(botHand)
#All this code makes sure that either you or the bot win depending on both of your choices
if botHand == "Rock" and hand == "Rock":
    print("Tie")
elif botHand == "Paper" and hand == "Paper":
    print("Tie")
elif botHand == "Scissors" and hand == "Scissors":
    print("Tie")
elif botHand == "Scissors" and hand == "Paper":
    print("Bot wins!")
elif botHand == "Rock" and hand == "Paper":
    print("Player wins!")
elif botHand == "Paper" and hand == "Scissors":
    print("Player wins!")
elif botHand == "Paper" and hand == "Rock":
    print("Bot wins!")
elif botHand == "Scissors" and hand == "Rock":
    print("Player wins!")
elif botHand == "Rock" and hand == "Scissors":
    print("Bot wins!")
elif botHand == "Spock" and hand == "Spock":
    print("Tie")
elif botHand == "Lizard" and hand == "Lizard":
    print("Tie")
elif botHand == "Scissors" and hand == "Lizard":
    print("Bot wins!")
elif botHand == "Spock" and hand == "Scissors":
    print("Bot wins!")
elif botHand == "Spock" and hand == "Rock":
    print("Bot wins!")
elif botHand == "Lizard" and hand == "Spock":
    print("Bot wins!")
elif botHand == "Lizard" and hand == "Paper":
    print("Bot wins!")
elif botHand == "Paper" and hand == "Spock":
    print("Bot wins!")
elif botHand == "Rock" and hand == "Lizard":
    print("Bot wins!")
elif botHand == "Lizard" and hand == "Scissors":
    print("Player wins!")
elif botHand == "Scissors" and hand == "Spock":
    print("Player wins!")
elif botHand == "Rock" and hand == "Spock":
    print("Player wins!")
elif botHand == "Spock" and hand == "Lizard":
    print("Player wins!")
elif botHand == "Paper" and hand == "Lizard":
    print("Player wins!")
elif botHand == "Spock" and hand == "Paper":
    print("Player wins!")
elif botHand == "Lizard" and hand == "Rock":
    print("Player wins!")




