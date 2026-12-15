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
        self.current_player: Player = None

    def initialize_game(self):
        self.deck = create_deck()
        shuffle(self.deck)
        distribute_cards(self.players, self.deck, 21)
        for player in self.players:
            sort_hand(player.hand)

        self.card_on_floor = self.deck.pop()
        self.discard_pile = []
        
        self.cur_player_index = randint(0, self.num_players - 1)
        self.current_player = self.players[self.cur_player_index]

        current_card_index = 0    

    def discard_card_thrown(self)->None:
        self.discard_pile.append(self.card_on_floor)
    
    def discard_card(self, card:Card)->None:
        self.discard_pile.append(card)

    def throw_card(self, card_index:int)->Card:
        return self.players[self.cur_player_index].remove_card(card_index)

    def place_card_on_floor(self, card:Card)->None:
        self.card_on_floor = card

    #Currently this invokes sorting immediately after the card has been drawn
    def draw_card_from_floor(self)->None:
        self.players[self.cur_player_index].assign_card(self.card_on_floor)
        sort_hand(self.players[self.cur_player_index].hand)

    def draw_card_from_deck(self)->None:
        self.card_on_floor = self.deck.pop()

    def next_player(self)->None:
        self.cur_player_index = (self.cur_player_index + 1) % self.num_players
        self.current_player = self.players[self.cur_player_index]

