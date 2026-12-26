
import csv

groups = [
    "10+ levels lower",
    "5-10 levels lower",
    "Less than 5 levels lower",
    "Equal level",
    "Less than 5 levels higher",
    "5-10 levels higher",
    "10+ levels higher"
]

rounds = {}
wins = {}

for group in groups:
    rounds[group] = 0
    wins[group] = 0

with open("merged_data.csv") as file:
    reader = csv.DictReader(file)

    for row in reader:

        if not row["team1_level"] or not row["team2_level"]:
            continue

        if row["bidder_team"] not in ["t1", "t2"]:
            continue

        if row["winner_team"] not in ["t1", "t2"]:
            continue

        team1 = float(row["team1_level"])
        team2 = float(row["team2_level"])

        if row["bidder_team"] == "t1":
            gap = team1 - team2
        else:
            gap = team2 - team1

        if gap <= -10:
            group = groups[0]
        elif gap <= -5:
            group = groups[1]
        elif gap < 0:
            group = groups[2]
        elif gap == 0:
            group = groups[3]
        elif gap < 5:
            group = groups[4]
        elif gap < 10:
            group = groups[5]
        else:
            group = groups[6]

        rounds[group] += 1

        if row["bidder_team"] == row["winner_team"]:
            wins[group] += 1

with open("experience_gap_analysis.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Experience Gap", "Rounds", "Wins", "Win Rate (%)"])

    for group in groups:
        if rounds[group] > 0:
            rate = wins[group] / rounds[group] * 100
            writer.writerow([group, rounds[group], wins[group], round(rate, 2)])

print("Experience gap analysis complete!")