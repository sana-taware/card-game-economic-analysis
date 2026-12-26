
import pandas as pd

players = pd.read_csv("cleaned_data.csv", dtype={"uId": str})

players["team"] = players["team"].str.strip()

teams = players.groupby(["room_id", "team"])["lvl"].mean().unstack()

teams = teams.rename(columns={
    "t1": "team1_level",
    "t2": "team2_level"
})

for i, rounds in enumerate(pd.read_csv("cleaned_rounds.csv", chunksize=100000)):

    merged = rounds.merge(teams, on="room_id", how="left",
                          validate="many_to_one")

    merged.to_csv(
        "merged_data.csv",
        mode="w" if i == 0 else "a",
        header=(i == 0),
        index=False
    )

print("Datasets merged successfully!")