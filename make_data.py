import pandas as pd

places = ["near the bus stand", "in our colony", "beside the school",
          "on the main road", "near my house"]

samples = {
    "Road": ["big pothole", "road is badly damaged", "tar road broken",
             "speed breaker is damaged", "road surface is cracked",
             "gravel and stones scattered on road", "footpath tiles are broken",
             "road not laid after digging"],
    "Garbage": ["garbage not collected", "dustbin is overflowing",
                "waste dumped openly", "trash pile smells bad",
                "plastic waste everywhere", "garbage truck has not come",
                "dead animal lying with rubbish", "people burning waste"],
    "Drainage": ["drain is blocked", "sewage water overflowing",
                 "drainage water on the street", "open manhole",
                 "rain water is stagnant", "gutter is clogged",
                 "bad smell from the sewer", "drain pipe is leaking"],
    "Streetlight": ["streetlight not working", "street lamp is broken",
                    "light pole is damaged", "lights are off at night",
                    "bulb is flickering", "dark street because lamp is dead",
                    "electric wire hanging from light pole",
                    "streetlight stays on during day"],
}

extra = {
    "Road": ["road has deep holes", "vehicles skidding on damaged road",
             "road is full of mud", "road divider is broken",
             "new road already cracking", "uneven road hurting bike riders",
             "road caved in", "potholes filled road"],
    "Garbage": ["garbage heap not cleared", "rubbish lying for many days",
                "sweeper not cleaning waste", "dustbin is broken and trash spilling",
                "rotten food waste dumped", "no dustbin so people throw garbage",
                "construction waste dumped", "stray dogs spreading trash"],
    "Drainage": ["sewage entering houses", "drain cover is missing",
                 "water logging after rain", "drainage is choked with mud",
                 "dirty water not flowing", "mosquitoes breeding in open drain",
                 "manhole overflowing", "sewer line has burst"],
    "Streetlight": ["no streetlight in the lane", "street light not glowing",
                    "lamp post fell down", "streetlight bulb is fused",
                    "very dark at night no lights", "light pole is bent",
                    "street lamps not switched on", "streetlight blinking all night"],
}
for category in extra:
    samples[category] += extra[category]

rows = []
for category, problems in samples.items():
    for problem in problems:
        for place in places:
            rows.append((problem + " " + place, category))

df = pd.DataFrame(rows, columns=["text", "category"])
df.to_csv("complaints.csv", index=False)
print("Total complaints:", len(df))
print(df["category"].value_counts())