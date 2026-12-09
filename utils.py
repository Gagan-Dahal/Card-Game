import random
from collections import defaultdict
from classes import Suit, Rank, Card, Player, CardType

def create_deck() -> list[Card]:
    no_decks = 3
    deck = [Card(card_type=CardType.Normal, suit = s, rank = r) for s in Suit for r in Rank] * no_decks
    joker1 = Card(card_type=CardType.Joker)
    joker2 = Card(card_type=CardType.Joker)
    joker3 = Card(card_type=CardType.Joker)
    master = Card(card_type=CardType.Master)
    deck.append(joker1)
    deck.append(joker2)
    deck.append(joker3)
    deck.append(master)
    return deck

#Fisher-Yates shuffle
def shuffle(deck:list[Card]) -> None:
    '''In-Place deck shuffling'''
    for i in range(len(deck) - 1, 0, -1):
        pos = random.randint(0, i)
        deck[i], deck[pos] = deck[pos], deck[i]

def distribute_cards(players:list[Player], deck:list[Card], no_cards_each:int) -> None:
    
    n = no_cards_each * len(players)
    i = 0
    if n > len(deck):
        raise Exception("Insufficient cards in the deck")
    while i<n:
        for player in players:
            cur_car = deck.pop()
            if cur_car.card_type == CardType.Joker:
                print("Dealt Joker")
            elif cur_car.card_type == CardType.Master:
                print("Dealt Master")
            player.assign_card(cur_car)
            i += 1

#The sort method uses Timsort
def sort_hand(hand:list[Card]) -> None:
    '''In-Place Sorting'''
    hand.sort(key=lambda x: (x.suit.value, x.rank.value) if x.card_type == CardType.Normal else (0, x.card_type.value))

# def draw_card(deck:list[Card]) -> Card:
#     return deck.pop()