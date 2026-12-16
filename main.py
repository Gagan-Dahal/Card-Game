from rules import check_pure_sequence, check_tunella
from classes import CardType, Card, Rank, Suit, Player
from utils import create_deck, distribute_cards, sort_hand, shuffle
from terminal import render_hand, render_card
from game_class import Game

from rich.console import Console
from rich.console import Group
from rich.live import Live
from rich.layout import Layout
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich.align import Align
from rich import box


from readchar import readkey, key

import sys

def enter_fullscreen() -> None:
    sys.stdout.write("\033[?1049h\033[?25l\033[?7l\033[2J\033[H")
    sys.stdout.flush()

def exit_fullscreen() -> None:
    sys.stdout.write("\033[?7h\033[?25h\033[?1049l")
    sys.stdout.flush()

DEFAULT_PROMPT = "[light_blue]Input p to pick up a card; d to draw card from the deck;Input n to go to next hand; q to exit"

if __name__ == "__main__":
    player1 = Player("Ram")
    player2 = Player("Shyam")
    player3 = Player("Hari")
    player4 = Player("Krishna")

    game = Game([player1, player2, player3, player4])
    game.initialize_game()

    console = Console()
    layout = Layout()

    layout.split_column(
        Layout(name="main", ratio=1),
        Layout(name="floor", size=5),
        Layout(name="bottom", size=5),
        Layout(name="prompt", size=3)
    )

    players = [player1, player2, player3, player4]

    num_players = len(players)

    current_prompt = DEFAULT_PROMPT
    to_throw_card = False
    deck_card_drawn = False

    current_card_index = 0
    current_num_cards = 21

    current_player_index = game.cur_player_index
    current_player_display = game.current_player

    try:
        with Live(layout, console=console, screen=True, refresh_per_second=10):
            enter_fullscreen()
            while True:
                
                current_player_game = game.current_player
                current_player_display = players[current_player_index]

                if current_player_display != current_player_game:
                    current_prompt = f"[red] Turn of {current_player_game.name}. Your turn after {players[(current_player_index + num_players - 1 ) % num_players].name}"
                else:
                    current_prompt = DEFAULT_PROMPT
                
                layout["main"].update(f"[bold green]{current_player_display.name}[/bold green]")
                
                floor_table = Table.grid(expand=False, padding=(0,2))
                floor_table.add_column()
                floor_table.add_row(Group(Text("Card on the Floor"), Align.center(render_card(game.card_on_floor))))

                layout["floor"].update(Align.center(floor_table))

                layout["bottom"].update(Group(Text("Your Hand"), Align.center(render_hand(current_player_display.hand, *[current_card_index if to_throw_card else None]))))
                layout["prompt"].update(current_prompt)

                x = readkey()
                if x == "q":
                    break
                if x == "n":
                    current_player_index = (current_player_index + 1) % num_players
                    continue

                if current_player_display == current_player_game:

                    if x == "p":
                        current_prompt = "[light_green]Select a card to throw with arrow keys; Enter to confirm"
                        to_throw_card = True

                    elif x == key.RIGHT and to_throw_card:
                        current_card_index = (current_card_index + 1) % current_num_cards
                    elif x == key.LEFT and to_throw_card:
                        current_card_index = ((current_card_index + (current_num_cards - 1)) % current_num_cards)
                    elif x == key.ENTER and to_throw_card:
                        thrown_card = game.throw_card(current_card_index)
                        game.draw_card_from_floor()
                        game.place_card_on_floor(thrown_card)

                        game.next_player()
                        to_throw_card = False
                        current_prompt = DEFAULT_PROMPT
                        current_card_index = 0
                        deck_card_drawn = False

                    elif x == "d" and not deck_card_drawn:
                        game.discard_card_thrown()
                        game.draw_card_from_deck()
                        deck_card_drawn = True

                    elif x == "d" and deck_card_drawn:
                        deck_card_drawn = False
                        current_prompt = DEFAULT_PROMPT
                        game.next_player() 


    finally:
        exit_fullscreen()
