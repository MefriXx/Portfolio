
from random import shuffle
from time import sleep

#Dawid Białogłowicz Nr albumu 60301

cardCategories = ["Hearts", "Diamonds", "Clubs", "Spades"]
cardScores = ["2", "3", "4", "5", "6", "7","8", "9", "10", "Jack", "Queen", "King", "Ace"]
deck = [(card, category) for category in cardCategories for card in cardScores]

userDeck = []
dealerDeck = []
hiddenCard = "Hidden"
tempCard = ""

shuffle(deck)

#funkcja by zmienic karty na ich odpowiednie wartości 
def card_score(card):
    if card[0] in ["Jack", "Queen", "King"]:
        return 10
    elif card[0] == "Ace":
        return 11
    else:
        return int(card[0])

            


#rozdanie kart
    #gracz dostaje 2 pierwsze karty
userDeck.append(deck.pop())
userDeck.append(deck.pop())
    #Krupier dostaje 2 karty niewidoczne dla gracza
dealerDeck.append(deck.pop())
dealerDeck.append(deck.pop())

# Pętla w której gracz podejmuje decyzje czy gra dalej czy nie i gdy przekroczy 21 to przegrywa
while True:
    print("Current Player cards are: ", userDeck)  
    userDeckSum = sum(card_score(card) for card in userDeck)
    print("Current Player sum is: ", userDeckSum, "\n")
    sleep(1)

    print("Current Dealer cards are: ", "Hidden")  
    dealerDeckSum = sum(card_score(card) for card in dealerDeck)
    print("Current Dealer sum is: ", "Hidden",  "\n")
    sleep(1)

    # Podjęcie decyzji gracza
    play = input("Do you want to pull another card or no, (write Pull to take another card and Stand to stop.)").upper()
    if play == "PULL":
        userDeck.append(deck.pop())
        userDeckSum = sum(card_score(card) for card in userDeck)
    elif play == "STAND":
        break
    else:
        print("Wrong word, use only Pull or Stand to command.", "\n")

    # Program sprawdza czy gracz posiada Asa i jeśli jego wynik wyszedl ponad 21 to usuwa 10 czyli zamienia asa na wartośc 1
    if "Ace" in userDeck:
        if userDeckSum > 21:
            userDeckSum = userDeckSum - 10



    if userDeckSum > 21:
        print("Current Player cards are: ", userDeck)
        print("Current Player sum is: ", userDeckSum, "\n")
        sleep(1)
        print("Curren Dealer cards are: ", dealerDeck)
        print("Current Dealer sum is: ", dealerDeckSum, "\n")
        sleep(1)
        print("Player Cards have exceeded 21, Player has lost.")
        break


if userDeckSum <= 21:

    print("Dealer hand is: ", dealerDeck, "and is equal to the score of: ", dealerDeckSum, "\n")
    sleep(1)
    
    #Dobieranie kart krupiera
    if dealerDeckSum < 17:
        print("Dealer is pulling cards...")
        sleep(1)

    while dealerDeckSum < 17:
        pulled_card = deck.pop()
        dealerDeck.append(pulled_card)
        print("Dealer has pulled", pulled_card)
        sleep(1)
        
        # Program sprawdza czy krupier posiada Asa i jeśli jego wynik wyszedl ponad 21 to usuwa 10 czyli zamienia asa na wartośc 1
        if "Ace" in dealerDeck:
            if dealerDeckSum > 21:
                dealerDeckSum = dealerDeckSum - 10
        
        dealerDeckSum = sum(card_score(card) for card in dealerDeck)

    print("New Dealer hand is: ", dealerDeck, "and is equal to the score of: ", dealerDeckSum, "\n")
    sleep(1)

    #Program sprawdza który wynik jest prawdziwy i go zwraca
    if dealerDeckSum > 21:
        print("Player has won because Dealer's hand Exceeded a value of 21")
    elif userDeckSum > dealerDeckSum:
        print("Player has won by exceeding the value of his hand over Dealers hand.")
        sleep(1)
        print("Final Player Hand: ", userDeck)
        print("Final Player Value: ", userDeckSum)
        sleep(1)
        print("Final Dealer Hand: ", dealerDeck)
        print("Final Dealer Value: ", dealerDeckSum)
    elif dealerDeckSum > userDeckSum:
        print("Dealer has won by exceeding the value of his hand over Player's hand")
        sleep(1)
        print("Final Player Hand: ", userDeck)
        print("Final Player Value: ", userDeckSum)
        sleep(1)
        print("Final Dealer Hand: ", dealerDeck)
        print("Final Dealer Value: ", dealerDeckSum)
    else:
        print("The game is a tie")
        sleep(1)
        print("Final Player Hand: ", userDeck)
        print("Final Player Value: ", userDeckSum)
        sleep(1)
        print("Final Dealer Hand: ", dealerDeck)
        print("Final Dealer Value: ", dealerDeckSum)

sleep(2)



