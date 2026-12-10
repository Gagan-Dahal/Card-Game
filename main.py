from rules import check_pure_sequence, check_tunella
from classes import CardType, Card, Rank, Suit, Player
from utils import create_deck, distribute_cards, sort_hand, shuffle
from terminal import render_hand

from rich.console import Console
from rich.live import Live
from rich.layout import Layout
from rich.panel import Panel
from rich import box


from readchar import readchar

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

    # print(player1.hand)
    # print(player2.hand)
    # print(player3.hand)
    # print(player4.hand)

    sort_hand(player1.hand)
    sort_hand(player2.hand)
    sort_hand(player3.hand)
    sort_hand(player4.hand)

    # print(player1.hand)
    # print(player2.hand)
    # print(player3.hand)
    # print(player4.hand)

    console = Console()
    layout = Layout()

    layout.split_column(
        Layout(name="main", ratio=1),
        # Layout(name="floor", size=3),
        Layout(name="bottom", size=3),
        Layout(name="prompt", size=3)
    )


    # Clear screen and display live layout
    players = [player1, player2, player3, player4]

    current_index = 0
    try:
        with Live(layout, console=console, screen=True, refresh_per_second=10):
            enter_fullscreen()
            while True:
                current_player = players[current_index]

                layout["main"].update(f"[bold green]{current_player.name}[/bold green]")
                # layout["floor"].update(Panel("Hello!", box=box.SQUARE))
                layout["bottom"].update(render_hand(current_player.hand))
                layout["prompt"].update("[dim red]Input n to go to next hand; q to exit[/dim red]")

                x = readchar()
                if x == "q":
                    break
                else:
                    current_index = (current_index + 1) % 4            
    finally:
        exit_fullscreen()

    # with Live(
    #     layout,
    #     console=console,
    #     screen=True,
    #     refresh_per_second=10
    # ):
    #     import time
    #     while True:
    #         time.sleep(0.1)

    # card1 = Card(card_type=CardType.Normal, suit = Suit.SPADES, rank = Rank.ACE)
    # card2 = Card(card_type=CardType.Normal, suit = Suit.SPADES, rank = Rank.KING)
    # card3 = Card(card_type=CardType.Normal, suit = Suit.SPADES, rank = Rank.QUEEN)
    # card4 = Card(card_type=CardType.Master)
    # print(check_pure_sequence(card4, card3, card1))