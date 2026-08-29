
from enum import IntEnum
import random

def main():
    # one side is 11 long, we use 9 to not double count
    # 11 + 11 + 9 + 9 = 40 squares on a monopoly board
    squares = [0] * 40
    pos: int = 0

    # simple simulation to see the most popular squares
    for i in range(10**7):
        pos += random.randint(1, 4) + random.randint(1, 4)
        pos %= 40
        pos = final_pos(pos)
        squares[pos] += 1

    for idx, freq in enumerate(squares):
        print(f"squares[{idx}] = {freq}")

class Pos(IntEnum):
    CHANCE_1: int = 7
    CHANCE_2: int = 22
    CHEST: int = 17
    GO_TO_JAIL: int = 30

    GO: int = 0
    JAIL: int = 10

    C1: int = 11
    E3: int = 24
    H2: int = 39
    R1: int = 5
    R2: int = 15
    R3: int = 25

    U1: int = 12
    U2: int = 28

# necessary to use in match statement
class Card(IntEnum):
    GO: int = 0
    JAIL: int = 1
    C1: int = 2
    E3: int = 3
    H2: int = 4
    R1: int = 5
    NEXT_R_1: int = 6
    NEXT_R_2: int = 7
    NEXT_U: int = 8
    BACK_3: int = 9

def community_chest(pos: int) -> int:
    chosen_card = random.randint(0, 15)

    match chosen_card:
        case Card.GO:
            return Pos.GO
        case Card.JAIL:
            return Pos.JAIL
        case _:
            return pos

def chance_card(pos: int) -> int: 
    chosen_card = random.randint(0, 15)

    match chosen_card:
        case Card.GO:
            return Pos.GO
        case Card.JAIL:
            return Pos.JAIL
        case Card.C1:
            return Pos.C1
        case Card.E3:
            return Pos.E3
        case Card.H2:
            return Pos.H2
        case Card.R1:
            return Pos.R1
        case Card.NEXT_R_1 | Card.NEXT_R_2:
            return Pos.R2 if pos == Pos.CHANCE_1 else Pos.R3
        case Card.NEXT_U:
            return Pos.U1 if pos == Pos.CHANCE_1 else Pos.U2
        case Card.BACK_3:
            return pos - 3
        case _:
            return pos

def final_pos(pos: int) -> int:
    match pos:
        case Pos.CHANCE_1:
            return chance_card(Pos.CHANCE_1)
        case Pos.CHANCE_2:
            return chance_card(Pos.CHANCE_2)
        case Pos.CHEST:
            return community_chest(Pos.CHEST)
        case Pos.GO_TO_JAIL:
            return Pos.JAIL
        case _:
            return pos

if __name__ == "__main__":
    main()

