from rich.table import Table
from rich import box
from rich.text import Text
from rich.panel import Panel
from rich.columns import Columns
from rich.padding import Padding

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

    text = Text(f"{rank}\n{suit}", justify="center")
    content = Padding(text, (0, 0, 0, 0), style=style)

    return Panel(content, box=box.SQUARE, border_style="yellow" if selected else "white", width=5, padding=(0,0))
    


def render_hand(hand, selected_index=None):

    cards = [render_card(card, selected=(i == selected_index)) for i, card in enumerate(hand)]

    # return Columns(cards, expand=True)
    grid = Table.grid(expand=False, padding=0)

    for _ in hand:
        grid.add_column()

    grid.add_row(*cards)

    return grid