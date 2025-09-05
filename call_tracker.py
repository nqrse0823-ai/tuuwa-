import csv
from datetime import timedelta
from collections import defaultdict

class CallBadgeSystem:
    def __init__(self):
        self.total_seconds = 0

    def add_call(self, hours, minutes, seconds):
        """1回の通話を秒に変換して累計"""
        call_seconds = hours * 3600 + minutes * 60 + seconds
        self.total_seconds += call_seconds
        return call_seconds

    def total_time_hms(self):
        """累計時間を 時間・分・秒 で返す"""
        total_hours = self.total_seconds // 3600
        total_minutes = (self.total_seconds % 3600) // 60
        total_seconds = self.total_seconds % 60
        return f"{total_hours}時間 {total_minutes}分 {total_seconds}秒"

    def check_badge(self):
        """累計時間に応じたバッジ判定"""
        hours = self.total_seconds // 3600
        badges = {
            10: "🐣 お互いを知るとき",
            50: "🌙 だいぶ好き",
            100: "👑 通話王",
            200: "🔥 それなりに知ってきた",
            500: "💎 天才",
            1000:"💍 結婚しよう"
        }
        unlocked = [badge for h, badge in badges.items() if hours >= h]
        return unlocked if unlocked else ["まだバッジはなし"]

def main():
    system = CallBadgeSystem()
    daily_totals = defaultdict(int)

    # CSVからデータを読み込む
    with open("calls.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        # 列名を正規化（余計な空白を削除）
        reader.fieldnames = [name.strip() for name in reader.fieldnames]

        for row in reader:
            h = int(row["h"].strip())
            m = int(row["m"].strip())
            s = int(row["s"].strip())
            date = row["date"].strip()

            call_seconds = system.add_call(h, m, s)
            daily_totals[date] += call_seconds

    # 累計結果
    print("📊 累計通話時間:", system.total_time_hms())
    print("🏅 獲得バッジ:", ", ".join(system.check_badge()))

    # 日別の結果
    print("\n🗓 日別の通話時間")
    for date, secs in daily_totals.items():
        print(date, ":", str(timedelta(seconds=secs)))

if __name__ == "__main__":
    main()
