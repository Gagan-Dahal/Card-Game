from random import randint
from classes import Player, Card, CardType, Rank, Suit
from rules import check_pure_sequence, check_tunella
from utils import create_deck, shuffle, sort_hand, distribute_cards
class Game:
    def __init__(self, players:list[Player]):
        self.players = players
        self.num_players = len(players)
        self.deck: list[Card] = []
        self.discard_pile: list[Card] = []

    def initialize_game(self):
        self.deck = create_deck()
        shuffle(self.deck)
        distribute_cards(self.players, self.deck, 21)
        self.card_on_floor = self.deck.pop()
        
        self.cur_player_no = randint(0, self.num_players - 1)


    def play(self):
        while True:
            self.current_player = self.players[self.cur_player_no]
            
            print(f"Card on floor: {self.card_on_floor}")

