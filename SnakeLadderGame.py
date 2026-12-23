import random

BOARD_SIZE = 100

SNAKES = {
    99: 54,
    95: 75,
    92: 88,
    74: 53,
    64: 60,
    62: 19,
    49: 11,
    46: 25,
    16: 6,
}

LADDERS = {
    2: 38,
    7: 14,
    8: 31,
    15: 26,
    21: 42,
    28: 84,
    36: 44,
    51: 67,
    71: 91,
    78: 98,
    87: 94,
}


def roll_dice():
    return random.randint(1, 6)


def move_player(name, position, roll):
    target = position + roll
    if target > BOARD_SIZE:
        print(f"  {name} needs {BOARD_SIZE - position} to win and stays on {position}.")
        return position

    print(f"  {name} moves from {position} to {target}.")

    if target in LADDERS:
        destination = LADDERS[target]
        print(f"  Ladder! {name} climbs from {target} up to {destination}.")
        return destination

    if target in SNAKES:
        destination = SNAKES[target]
        print(f"  Snake! {name} slides from {target} down to {destination}.")
        return destination

    return target


def play_game():
    players = ["Player 1", "Player 2"]
    positions = {player: 0 for player in players}
    turn = 0

    print("=== Snake and Ladder ===")
    print("First player to land exactly on 100 wins.\n")

    while True:
        current = players[turn]
        input(f"{current}'s turn (position {positions[current]}). Press Enter to roll...")
        roll = roll_dice()
        print(f"  {current} rolled a {roll}.")

        positions[current] = move_player(current, positions[current], roll)
        print()

        if positions[current] == BOARD_SIZE:
            print(f"{current} wins the game!")
            break

        turn = (turn + 1) % len(players)


if __name__ == "__main__":
    play_game()
