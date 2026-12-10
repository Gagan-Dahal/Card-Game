from rich.table import Table
from rich import box
from rich.text import Text
from rich.panel import Panel
from rich.columns import Columns
from rich.padding import Padding
from rich.console import Group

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

def render_card(card, selected=False):

    type = card.card_type

    if type == CardType.Joker:
        rank = "J"
        suit = ""
        style = "black on white"
    elif type == CardType.Master:
        rank = "M"
        suit = ""
        style  = "black on white"
    else:
        rank = RANK_SYMBOLS.get(card.rank, str(card.rank.value))
        suit = SUIT_SYMBOLS[card.suit]
        style = SUIT_STYLES[card.suit]

    # Set minimum card width of 4
    face = Text(f"{rank:^4}\n{suit:^4}\n", style=style)
    gap = Text("   ")
    # Raise the selected card
    return Group(face, gap) if selected else Group(gap, face)


def render_hand(hand, selected_index=None):

    cards = [render_card(card, selected=(i == selected_index)) for i, card in enumerate(hand)]

    # return Columns(cards, expand=True)
    grid = Table.grid(expand=False, padding=(0, 1))

    for _ in hand:
        grid.add_column()

    grid.add_row(*cards)

    return grid