from flask import Flask, render_template
import csv
from datetime import timedelta
from collections import defaultdict

app = Flask(__name__)

class CallBadgeSystem:
    def __init__(self):
        self.total_seconds = 0

    def add_call(self, h, m, s):
        call_seconds = h * 3600 + m * 60 + s
        self.total_seconds += call_seconds
        return call_seconds

    def total_time_hms(self):
        hours = self.total_seconds // 3600
        minutes = (self.total_seconds % 3600) // 60
        seconds = self.total_seconds % 60
        return f"{hours}時間 {minutes}分 {seconds}秒"

    def check_badge(self):
        hours = self.total_seconds // 3600
        badges = {
            10: ("お互いを知るとき", "beginner.png"),
            50: ("だいぶ好き", "master.png"),
            100: ("通話王", "king.png"),
            200: ("それなりに知ってきた", "legend.png"),
            500: ("天才", "eternal.png"),
        }
        unlocked = [(name, img) for h, (name, img) in badges.items() if hours >= h]
        return unlocked if unlocked else []

@app.route("/")
def index():
    system = CallBadgeSystem()
    daily_totals = defaultdict(int)

    with open("calls.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = [name.strip() for name in reader.fieldnames]
        for row in reader:
            h = int(row["h"].strip())
            m = int(row["m"].strip())
            s = int(row["s"].strip())
            date = row["date"].strip()
            call_seconds = system.add_call(h, m, s)
            daily_totals[date] += call_seconds

    return render_template("index.html",
                           total_time=system.total_time_hms(),
                           badges=system.check_badge(),
                           daily_totals=daily_totals)

if __name__ == "__main__":
    app.run(debug=True)
