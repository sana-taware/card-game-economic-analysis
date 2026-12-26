
import csv
import json
import zipfile
from itertools import islice

with zipfile.ZipFile("room_round_log.zip") as z:
    with z.open("room_round_log.csv") as data:
        next(data)

        with open("cleaned_rounds.csv", "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "round_id", "room_id", "winner_team",
                "bidder_team", "selected_bid", "bidder",
                "suit", "team1_points", "team2_points", "bids"
            ])

            for line in data:
                round_id, room_id, results = line.decode().split(",", 2)

                for result in json.loads(results):
                    bid = result.get("bidInfo") or {}

                    writer.writerow([
                        round_id,
                        room_id,
                        result.get("winnerTeam"),
                        result.get("bidderTeam"),
                        bid.get("selectedBid"),
                        bid.get("selectedBidBy"),
                        bid.get("selectedSuit"),
                        (result.get("t1") or {}).get("points"),
                        (result.get("t2") or {}).get("points"),
                        json.dumps(bid.get("bids"))
                    ])

print("Round data cleaned successfully!")