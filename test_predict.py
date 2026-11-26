import csv, requests

URL = "https://neuroinsight-voicemodel.onrender.com/predict"
CSV_PATH = "PARK-22_PD.csv"

row = next(csv.DictReader(open(CSV_PATH)))
features = {}
for k, v in row.items():
    try:
        features[k.strip()] = float(v)
    except ValueError:
        pass

r = requests.post(URL, json={"features": features}, timeout=90)
print(r.status_code, r.url)
print(r.headers.get("content-type"))
print(repr(r.text[:300]))