import csv
import json
import zipfile

columns = ["uId", "order", "team", "lvl", "vip", "afk", "abandoned", "afkCount", "crt", "abandonedInfo"]

with zipfile.ZipFile("room_finished.zip") as z:
    lines = z.read("room_finished.csv").decode().splitlines()

with open("cleaned_data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["room_id"] + columns)

    for line in lines[1:] :
        room, data = line.split(",", 1)
        players = json.loads(data.replace('\\ "', '\\"'))

        for player in players:
            player = {k.strip(): v for k, v in player.items()}
            writer.writerow([room] + [player.get(c) for c in columns])

print("Data cleaned successfully!")