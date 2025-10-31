#///////////////////////////////////////////////////

#This is on the Spotify.cvt file, all from the link in the task

# import pandas as pd


# df = pd.read_csv("spotify.csv")  

# upbeat = df[df["tempo"] > 120]

# popular = df[df["popularity"] > 80]

# dance = df[df["danceability"] > 0.7]

# upbeat.to_excel("upbeat_playlist.xlsx", index=False)
# popular.to_excel("popular_playlist.xlsx", index=False)
# dance.to_excel("dance_playlist.xlsx", index=False)

#/////////////////////////////////////////////////////


#This is about Michael Jackson songs, but from the Spotify.cvt file in the link in the task

# import pandas as pd

# df = pd.read_csv("spotify.csv")

# mj_songs = df[df["artist"] == "Michael Jackson"]

# mj_playlist = mj_songs[(mj_songs["tempo"] > 120) & (mj_songs["popularity"] > 80)]

# mj_playlist.to_excel("michael_jackson_playlist.xlsx", index=False)

#///////////////////////////////////////////////////////


#This is on a Michael Jackson file, but I made it (this is what the code works on)

import pandas as pd

df = pd.read_csv("spotify.csv")

fast = df[df["tempo"] > 120]

popular = df[df["popularity"] > 80]

fast.to_excel("fast.xlsx", index=False)
popular.to_excel("popular.xlsx", index=False)

print(fast.head())
print()
print("///////////////////////////////////\n")
print(popular.head())
