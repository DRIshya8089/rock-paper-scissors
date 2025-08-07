import random as r

# Choices with emojis
selector = ["ROCK 🪨", "PAPER 📄", "SCISSORS ✂️"]

# Strip emojis to get clean names for comparison
clean_selector = [x.split()[0] for x in selector]

player_choice = input("ROCK, PAPER, or SCISSORS?: ").strip().upper()

# Outcome matrix: Player vs Machine
r_matrix = [
    ["Draw", "Win", "Lose"],
    ["Lose", "Draw", "Win"],
    ["Win", "Lose", "Draw"]
]

if player_choice not in clean_selector:
    print("❌ Invalid Choice")
else:
    machine_index = r.randint(0, 2)
    machine_choice = selector[machine_index]

    player_index = clean_selector.index(player_choice)

    result = r_matrix[player_index][machine_index]

    print(f"🤖 Machine Selected: {machine_choice}")
    print(f"🧍 Player Selected: {selector[player_index]}")
    print(f"🎉 Player {result} This Round")
