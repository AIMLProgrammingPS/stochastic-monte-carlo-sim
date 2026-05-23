# Decision Codes: H=Hit, S=Stand, D=Double, P=Split
# Dealer Upcards: 2, 3, 4, 5, 6, 7, 8, 9, 10, A

BASIC_STRATEGY = {
    "hard": {
        20: ["S"] * 10,
        19: ["S"] * 10,
        18: ["S"] * 10,
        17: ["S"] * 10,
        16: ["S", "S", "S", "S", "S", "H", "H", "H", "H", "H"],
        15: ["S", "S", "S", "S", "S", "H", "H", "H", "H", "H"],
        14: ["S", "S", "S", "S", "S", "H", "H", "H", "H", "H"],
        13: ["S", "S", "S", "S", "S", "H", "H", "H", "H", "H"],
        12: ["H", "H", "S", "S", "S", "H", "H", "H", "H", "H"],
        11: ["D"] * 10,
        10: ["D", "D", "D", "D", "D", "D", "D", "D", "H", "H"],
        9:  ["H", "D", "D", "D", "D", "H", "H", "H", "H", "H"],
        8:  ["H"] * 10,
        7:  ["H"] * 10,
        6:  ["H"] * 10,
        5:  ["H"] * 10,
    },
    "soft": {
        # Soft totals (hands with an Ace counted as 11)
        # 19+ is always Stand. Here is Soft 18 as an example:
        18: ["S", "D", "D", "D", "D", "S", "S", "H", "H", "H"]
        # You can fill in Soft 13-17 based on standard strategy charts.
    }
}