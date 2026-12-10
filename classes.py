from enum import Enum
from dataclasses import dataclass, field
from uuid import uuid4

class Rank(Enum):
    ACE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13

class Suit(Enum):
    SPADES = 1
    HEARTS = 2
    CLUBS = 3
    DIAMONDS = 4

class CardType(Enum):
    Normal = 0
    Joker = 1
    Master = 2

#frozen means the fields become immutable
@dataclass(frozen=True) 
class Card:
    """Represents a single card of the game"""
    card_type: CardType = field()
    suit:Suit | None = field(default=None)
    rank:Rank | None = field(default=None)
    id:str = field(default_factory=lambda:str(uuid4()), compare=False)
    def __repr__(self):
        if self.card_type == CardType.Normal:
            return f"{self.rank.name} of {self.suit.name}"
        return f"{self.card_type.name}"

class Player:
    def __init__(self, name:str):
        self.name = name
        self.hand: list[Card] = []
    def __repr__(self):
        return f"{self.name}: {self.hand}"
    def assign_card(self, card:Card):
        self.hand.append(card)
    def remove_card(self, card_index:int)->Card:
        return self.hand.pop(card_index)
    def show_hand(self):
        print(self.hand)


    