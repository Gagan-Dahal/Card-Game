from scipy.stats import binomtest
from classes import CardType
import random
from scipy.stats import chisquare, kstest
from utils import create_deck, shuffle
from math import comb

if __name__  == "__main__":
    # deck = create_deck()
    # shuffle(deck)

    # players = [Player("Ram"), Player("Shyam"), Player("Hari"), Player("Krishna")]

    # distribute_cards(players, deck, 21)
    # for player in players:
    #     print(player)



    N = 100_000
    players_count = 4
    cards_each = 21

    cards_dealt = players_count * cards_each

    master_count = 0
    any_joker_count = 0
    joker_card_count = 0

    p_special = cards_dealt / 160
    p_any_joker = 1 - (comb(156, 84) / comb(160, 84))

    for _ in range(N):
        deck = create_deck()
        shuffle(deck)
        dealt = deck[-cards_dealt:]

        jokers = sum(
            card.card_type == CardType.Joker
            for card in dealt
        )
        masters = sum(
            card.card_type == CardType.Master
            for card in dealt
        )

        joker_card_count += jokers
        any_joker_count += jokers > 0
        any_joker_count += masters > 0
        master_count += masters > 0

    print(f"Trials: {N}")
    print(f"Expected special-card probability: {p_special:.4%}")
    print(f"Master dealt: {master_count / N:.4%}")
    print(f"Expected Joker card probability: {p_any_joker:.4%}")
    print(f"Any Joker dealt: {any_joker_count / N:.4%}")
    print(f"Average Jokers dealt per round: {joker_card_count / N:.4f}")

    print(
        "Master binomial test p-value:",
        binomtest(master_count, N, p=p_special).pvalue
    )

    print(
        "Any-Joker binomial test p-value:",
        binomtest(any_joker_count, N, p=p_any_joker).pvalue
    )