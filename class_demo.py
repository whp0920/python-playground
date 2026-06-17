class Record:
    def __init__(self, category, duration):
        self.category = category
        self.duration = duration
all_records = [
    Record("background", 20),
    Record("foreground", 30),
    Record("background", 20),
    Record("foreground", 10),
]

map = {}
for record in all_records:
    cat = record.category
    map[cat] = map.get(cat, 0) + record.duration

a = sorted(map.items(), key=lambda x: x[1], reverse=True)
for k, v in a:
    print(f"{k}: {v} 分钟")
