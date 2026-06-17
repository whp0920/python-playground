all_records = [
    {"category":"background", "duration":20},
    {"category":"foreground", "duration":30},
    {"category":"background", "duration":20},
    {"category":"foreground", "duration":10},
]

map = {}
all_records = sorted(all_records,key=lambda r: r["duration"],reverse=True)
for r in all_records:
    print(r["category"],r["duration"])   