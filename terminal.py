from rich.console import Console
from rich.live import Live
from rich.layout import Layout
from rich.table import Table
from rich import box
from rich.text import Text

from classes import CardType, Card, Rank, Suit, Player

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

SUIT_STYLES = {
    Suit.SPADES: "white on green",
    Suit.CLUBS: "white on green",
    Suit.HEARTS: "white on dark_red",
    Suit.DIAMONDS: "white on dark_red",
}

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
            style = SUIT_STYLES.get(card.suit, "white")

            ranks.append(Text(RANK_SYMBOLS.get(card.rank, str(card.rank.value)), style=style, justify="center"))
            suits.append(Text(SUIT_SYMBOLS[card.suit], style=style, justify="center"))
            # ranks.append(
            #     RANK_SYMBOLS.get(card.rank, str(card.rank.value))
            # )
            # suits.append(SUIT_SYMBOLS[card.suit])

    table.add_row(*ranks)
    table.add_row(*suits)

    return table
