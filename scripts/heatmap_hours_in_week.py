# Create heatmap detailing when I listen to music in a day

import glob
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# load data
files = glob.glob("data/processed/Streaming_History_Audio_*.json")
df = pd.concat((pd.read_json(f) for f in files), ignore_index=True)
print("Files Found:", len(files)) # should return 7

# clean up
df["ts"] = pd.to_datetime(df["ts"], utc=True).dt.tz_convert("America/New_York") # convert UTC to my personal time zone
df = df[df["ms_played"] > 30000] # remove skiped songs (played for under 30 seconds)
df["minutes"] = df["ms_played"] / 60000 # create new minute column

# create weekday and hour column
df["weekday"] = df["ts"].dt.day_name()
df["hour"] = df["ts"].dt.hour

# create grid
order = ["Monday", "Tuesday", "Wednesday", "Thursday",
         "Friday", "Saturday", "Sunday"]

grid = (df.pivot_table(index="weekday", columns="hour", 
                       values="minutes", aggfunc="sum", fill_value=0)
                       .reindex(index=order, columns=range(24), fill_value=0)) # order weekdays in week order insted of alphabetical

# plot the heat map
plt.figure(figsize=(14, 5))
sns.heatmap(grid, cmap="Blues", linewidths=0.5, linecolor="white", cbar_kws={"label": "Minutes Listened"})
plt.title("When I listen to music")
plt.xlabel("Hour of the day")
plt.ylabel("")
plt.tight_layout()
plt.savefig("Images/heatmap_hours_in_week.png", dpi= 200)
plt.show()