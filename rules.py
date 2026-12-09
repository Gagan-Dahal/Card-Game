from classes import Card, CardType, Rank, Suit

def check_pure_sequence(card1:Card, card2:Card, card3:Card)->bool:
    has_master = False
    if card1.card_type == CardType.Master or card2.card_type == CardType.Master or card3.card_type == CardType.Master:
        has_master = True
    if (not has_master or not (card1.suit == card2.suit or card2.suit == card3.suit or card3.suit == card1.suit)) and (has_master or (card1.suit != card2.suit or card1.suit != card3.suit)):
        return False
    card_values = [card1.rank.value if card1.rank is not None else 0, card2.rank.value if card2.rank is not None else 0, card3.rank.value if card3.rank is not None else 0]
    card_values.sort()
    a, b, c = card_values
    if (b - a == 1 or has_master) and (c - b == 1 or c - b == 11):
        return True
    elif a == 1 and b == 12 and c == 13:
        return True
    else:
        return False

def check_tunella(card1:Card, card2:Card, card3:Card)->bool:
    if card1.suit != card2.suit or card1.suit != card3.suit:
        return False
    if card1.rank == card2.rank == card3.rank:
        return True
    else:
        return False

