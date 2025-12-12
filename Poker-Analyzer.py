import random
import itertools

# Deck setup
suits = ['♠', '♣', '♦', '♥']
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
deck = [rank + suit for rank in ranks for suit in suits]
random.shuffle(deck)

# Deal hole cards
def deal_hand():
    return [deck.pop(), deck.pop()]

player1_hand = deal_hand()
player2_hand = deal_hand()

# Deal community cards (flop, turn, river)
def deal_community_cards(num):
    return [deck.pop() for _ in range(num)]

community_cards = deal_community_cards(5)

# Display hands
print(f"Player 1 hand: {' '.join(player1_hand)}")
print(f"Player 2 hand: {' '.join(player2_hand)}")
print(f"Community cards: {' '.join(community_cards)}")

# Helper function to get the rank value
def rank_value(card):
    rank = card[:-1]
    if rank == 'A':
        return 14
    if rank == 'K':
        return 13
    if rank == 'Q':
        return 12
    if rank == 'J':
        return 11
    return int(rank)

# Check for straight
def is_straight(ranks):
    sorted_ranks = sorted(set(ranks))
    for i in range(len(sorted_ranks) - 4):
        if sorted_ranks[i:i + 5] == list(range(sorted_ranks[i], sorted_ranks[i] + 5)):
            return sorted_ranks[i + 4]  # High card of the straight
    # Special case for A2345 straight
    if set([14, 2, 3, 4, 5]).issubset(sorted_ranks):
        return 5
    return None

# Check for flush
def is_flush(cards):
    suits = [card[-1] for card in cards]
    for suit in suits:
        flush_cards = [card for card in cards if card[-1] == suit]
        if len(flush_cards) >= 5:
            return sorted([rank_value(card) for card in flush_cards], 
                          reverse=True)
    return None

# Rank a hand (returns tuple of rank and kickers)
def rank_hand(hand):
    ranks = sorted([rank_value(card) for card in hand], reverse=True)
    rank_counts = {rank: ranks.count(rank) for rank in set(ranks)}

    # Check for flush
    flush = is_flush(hand)
    if flush:
        straight_high = is_straight(flush)
        if straight_high:
            return (9, [straight_high])  # Straight Flush
        return (6, flush[:5])  # Flush

    # Check for straight
    straight_high = is_straight(ranks)
    if straight_high:
        return (5, [straight_high])

    # Check for four of a kind
    for rank, count in rank_counts.items():
        if count == 4:
            kickers = [r for r in ranks if r != rank]
            return (8, [rank] * 4 + kickers[:1])

    # Check for full house
    three_of_a_kind = [rank for rank, count in rank_counts.items() 
                       if count == 3]
    pairs = [rank for rank, count in rank_counts.items() if count == 2]
    if three_of_a_kind and pairs:
        return (7, [three_of_a_kind[0]] * 3 + [pairs[0]] * 2)

    # Check for three of a kind
    if three_of_a_kind:
        kickers = [r for r in ranks if r != three_of_a_kind[0]]
        return (4, [three_of_a_kind[0]] * 3 + kickers[:2])

    # Check for two pair
    if len(pairs) >= 2:
        top_two_pairs = sorted(pairs, reverse=True)[:2]
        kickers = [r for r in ranks if r not in top_two_pairs]
        return (3, top_two_pairs * 2 + kickers[:1])

    # Check for one pair
    if pairs:
        kickers = [r for r in ranks if r != pairs[0]]
        return (2, [pairs[0]] * 2 + kickers[:3])

    # High card
    return (1, ranks[:5])

# Evaluate best hand from 7 cards
def evaluate_best_hand(hole_cards, community_cards):
    all_cards = hole_cards + community_cards
    best_hand = max(itertools.combinations(all_cards, 5), key=rank_hand)
    best_hand_rank = rank_hand(best_hand)
    return best_hand, best_hand_rank

# Evaluate both players
player1_best_hand, player1_best_hand_rank = evaluate_best_hand(player1_hand, 
                                                               community_cards)
player2_best_hand, player2_best_hand_rank = evaluate_best_hand(player2_hand, 
                                                               community_cards)

# Display results
print(f"Player 1 best hand: {' '.join(player1_best_hand)} with rank {player1_best_hand_rank[0]}")
print(f"Player 2 best hand: {' '.join(player2_best_hand)} with rank {player2_best_hand_rank[0]}")

# Determine winner
if player1_best_hand_rank > player2_best_hand_rank:
    print("Player 1 wins!")
elif player2_best_hand_rank > player1_best_hand_rank:
    print("Player 2 wins!")
else:
    print("It's a tie!")