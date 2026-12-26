
import csv

rounds = {"Higher": 0, "Lower": 0, "Equal": 0}
wins = {"Higher": 0, "Lower": 0, "Equal": 0}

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
            bidder_level = team1
            opponent_level = team2
        else:
            bidder_level = team2
            opponent_level = team1

        if bidder_level > opponent_level:
            group = "Higher"
        elif bidder_level < opponent_level:
            group = "Lower"
        else:
            group = "Equal"

        rounds[group] += 1

        if row["bidder_team"] == row["winner_team"]:
            wins[group] += 1

with open("experience_analysis.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Experience", "Rounds", "Wins", "Win Rate (%)"])

    for group in rounds:
        if rounds[group] > 0:
            win_rate = wins[group] / rounds[group] * 100

            print(group, rounds[group], wins[group], round(win_rate, 2))

            writer.writerow([
                group, rounds[group], wins[group], round(win_rate, 2)
            ])