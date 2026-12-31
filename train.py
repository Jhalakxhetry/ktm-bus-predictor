import random 
import pandas as pd 

random.seed(42)
stops = ["Ratnapark", "Maitighar", "New Baneshwor", "Tinkune", "Koteshwor"]
km = [1.1, 2.2, 1.6, 1.0] #rough distance between stops 

rows = []
for day in range(74):
    for hour in range(6,21):
        speed = 10 if hour in (9,10,16,17,18) else 18
        for seg, d in enumerate(km):
            minutes = d /speed * 60 * random.lognormvariate(0,0.25)
            rows.append((day, hour, seg, minutes))

df = pd.DataFrame(rows, columns = ["day", "hour", "segment", "minutes"])
train, test = df[df.day < 60], df[df.day >= 60]

model = train.groupby(["segment", "hour"]).minutes.median().rename("pred").reset_index()
test = test.merge(model, on=["segment", "hour"])
test["base"] = test.segment.map(lambda s: km[s] / 15 * 60)

results = pd.concat([
    test[test.segment >= i].groupby(["day", "hour"])[["minutes", "pred", "base"]].sum()
    for i in range(len(km))])

for name in ["base", "pred"]:
    error = (results[name] - results.minutes).abs().mean()
    print(name, "average error:", round(error, 2), "minutes")

model.to_csv("model.csv", index = False)
