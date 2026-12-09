from rules import check_pure_sequence, check_tunella
from classes import CardType, Card, Rank, Suit, Player
from utils import create_deck, distribute_cards, sort_hand, shuffle

from rich.console import Console
from rich.live import Live
from rich.layout import Layout
from rich.table import Table
from rich import box

def render_hand(hand):
    table = Table(
        box=box.HEAVY_EDGE,
        show_header=False,
        show_lines=False,
        expand=True,
        padding=0
    )

    for _ in hand:
        table.add_column(ratio=1, justify="center", min_width=2)

    ranks = []
    suits = []

    for card in hand:
        if card.card_type == CardType.Joker:
            ranks.append("J")
            suits.append("")
        elif card.card_type == CardType.Master:
            ranks.append("M")
            suits.append("")
        else:
            ranks.append(
                RANK_SYMBOLS.get(card.rank, str(card.rank.value))
            )
            suits.append(SUIT_SYMBOLS[card.suit])

    table.add_row(*ranks)
    table.add_row(*suits)

    return table

SUIT_SYMBOLS = {
    Suit.SPADES: "♠",
    Suit.CLUBS: "♣",
    Suit.HEARTS: "♥",
    Suit.DIAMONDS: "♦"
}

RANK_SYMBOLS = {
    Rank.ACE: "A",
    Rank.JACK: "J",
    Rank.QUEEN: "Q",
    Rank.KING: "K"
}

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

    print(player1.hand)
    print(player2.hand)
    print(player3.hand)
    print(player4.hand)

    console = Console()

    layout = Layout()

    layout.split_column(
        Layout(name="main", ratio=1),
        Layout(name="bottom", size=5)
    )

    layout["main"].update("[bold green]Your application[/bold green]")
    layout["bottom"].update(render_hand(player1.hand))

    # Clear screen and display live layout
    with Live(
        layout,
        console=console,
        screen=True,
        refresh_per_second=10
    ):
        import time
        while True:
            time.sleep(0.1)

    # card1 = Card(card_type=CardType.Normal, suit = Suit.SPADES, rank = Rank.ACE)
    # card2 = Card(card_type=CardType.Normal, suit = Suit.SPADES, rank = Rank.KING)
    # card3 = Card(card_type=CardType.Normal, suit = Suit.SPADES, rank = Rank.QUEEN)
    # card4 = Card(card_type=CardType.Master)
    # print(check_pure_sequence(card4, card3, card1))