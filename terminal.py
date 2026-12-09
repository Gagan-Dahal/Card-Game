from rich.console import Console
from rich.live import Live
from rich.layout import Layout
from rich.table import Table
from rich import box

console = Console()

def render_hand(hand):
    table = Table(
        box=box.SQUARE,
        show_header=False,
        show_lines=False,
        expand=True,
        padding=0
    )

    for _ in hand:
        table.add_column(ratio=1, justify="center", min_width=2)

    table.add_row(*[str(card.rank) for card in hand])
    table.add_row(*[str(card.suit) for card in hand])

    return table

def create_boxes():
    table = Table(
        expand=True,
        show_header=False,
        box=box.SQUARE,
        padding=0
    )

    # Create 21 equally sized columns
    for i in range(21):
        table.add_column(ratio=1, min_width=2,justify="center")

    # Add 21 boxes
    table.add_row(*[str(i + 1) for i in range(21)])

    return table
    # grid = Table.grid(expand=True, box=box.SQUARE, padding=0)
    # for i in range(21):
    #     grid.add_column()
    # grid.add_row(*[str(i+1) for i in range(21)])
    # return grid


# Divide the screen into two sections
# layout = Layout()

# layout.split_column(
#     Layout(name="main", ratio=1),
#     Layout(name="bottom", size=3)
# )

# layout["main"].update("[bold green]Your application[/bold green]")
# layout["bottom"].update(create_boxes())

# # Clear screen and display live layout
# with Live(
#     layout,
#     console=console,
#     screen=True,
#     refresh_per_second=10
# ):
#     import time
#     while True:
#         time.sleep(0.1)