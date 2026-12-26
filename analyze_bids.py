
import csv

bids = {}
wins = {}
totals = {"Higher": 0, "Lower": 0, "Equal": 0}

with open("merged_data.csv") as file:
    reader = csv.DictReader(file)

    for row in reader:

        if not row["team1_level"] or not row["team2_level"]:
            continue

        if row["bidder_team"] not in ["t1", "t2"]:
            continue

        if row["winner_team"] not in ["t1", "t2"]:
            continue

        if not row["selected_bid"]:
            continue

        team1 = float(row["team1_level"])
        team2 = float(row["team2_level"])

        if row["bidder_team"] == "t1":
            gap = team1 - team2
        else:
            gap = team2 - team1

        if gap > 0:
            group = "Higher"
        elif gap < 0:
            group = "Lower"
        else:
            group = "Equal"

        bid = row["selected_bid"]
        key = (group, bid)

        if key not in bids:
            bids[key] = 0
            wins[key] = 0

        bids[key] += 1
        totals[group] += 1

        if row["bidder_team"] == row["winner_team"]:
            wins[key] += 1

with open("bid_analysis.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Experience", "Bid", "Count",
        "Selection Rate (%)", "Win Rate (%)"
    ])

    for key in bids:
        group, bid = key

        selection_rate = bids[key] / totals[group] * 100
        win_rate = wins[key] / bids[key] * 100

        writer.writerow([
            group, bid, bids[key],
            round(selection_rate, 2),
            round(win_rate, 2)
        ])

print("Bid analysis complete!")