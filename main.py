from rules import check_pure_sequence, check_tunella
from classes import CardType, Card, Rank, Suit, Player
from utils import create_deck, distribute_cards, sort_hand, shuffle
from terminal import render_hand, render_card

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

if __name__ == "__main__":
    player1 = Player("Ram")
    player2 = Player("Shyam")
    player3 = Player("Hari")
    player4 = Player("Krishna")

    deck = create_deck()
    shuffle(deck)
    distribute_cards([player1, player2, player3, player4], deck, 21)
    card_on_floor = deck.pop()
    card_drawn_from_deck = None
    discard_pile = []

    sort_hand(player1.hand)
    sort_hand(player2.hand)
    sort_hand(player3.hand)
    sort_hand(player4.hand)

    console = Console()
    layout = Layout()

    layout.split_column(
        Layout(name="main", ratio=1),
        Layout(name="floor", size=5),
        Layout(name="bottom", size=5),
        Layout(name="prompt", size=3)
    )


    # Clear screen and display live layout
    players = [player1, player2, player3, player4]

    DEFAULT_PROMPT = "[light_blue]Input p to pick up a card; d to draw card from the deck;Input n to go to next hand; q to exit"

    current_prompt = DEFAULT_PROMPT
    to_throw_card = False

    current_player_index = 0
    current_card_index = 0
    try:
        with Live(layout, console=console, screen=True, refresh_per_second=10):
            enter_fullscreen()
            while True:
                current_player = players[current_player_index]
                layout["main"].update(f"[bold green]{current_player.name}[/bold green]")
                
                floor_table = Table.grid(expand=False, padding=(0,2))
                floor_table.add_column()
                floor_table.add_column()
                floor_table.add_row(Group(Text("Card on the Floor"), Align.center(render_card(card_on_floor))), Group(Text("Card from deck"), Align.center(render_card(card_drawn_from_deck) if card_drawn_from_deck else "")))

                layout["floor"].update(Align.center(floor_table))

                layout["bottom"].update(Group(Text("Your Hand"), Align.center(render_hand(current_player.hand, *[current_card_index if to_throw_card else None]))))
                layout["prompt"].update(current_prompt)

                x = readkey()
                if x == "q":
                    break
                elif x == "p":
                    current_prompt = "[light_green]Select a card to throw with arrow keys; Enter to confirm"
                    to_throw_card = True
                elif x == key.RIGHT and to_throw_card:
                    current_card_index = (current_card_index + 1) % 21
                elif x == key.LEFT and to_throw_card:
                    current_card_index = ((current_card_index + 20) % 21)

                elif x == "d":
                    discard_pile.append(card_on_floor)
                    card_drawn_from_deck = deck.pop()
                    to_throw_card = True

                elif x == key.ENTER and to_throw_card:
                    thrown_card = current_player.remove_card(current_card_index)
                    current_player.assign_card(card_drawn_from_deck if card_drawn_from_deck else card_on_floor)
                    card_on_floor = thrown_card
                    card_drawn_from_deck = None
                    sort_hand(current_player.hand)

                    to_throw_card = False
                    current_prompt = DEFAULT_PROMPT
                    current_card_index = 0
                
                else:
                    current_player_index = (current_player_index + 1) % 4            
    finally:
        exit_fullscreen()
