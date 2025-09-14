import csv
import os

# ==============================
# クラス：RestaurantManager
# ==============================
class RestaurantManager:
    def __init__(self, folder='好きなレストラン'):
        self.folder = folder
        self.log_path = os.path.join(folder, 'restaurant_log.csv')
        self.summary_path = os.path.join(folder, 'restaurant_summary.csv')
        os.makedirs(self.folder, exist_ok=True)

    def add_vote(self, restaurant_name):
        data = {}
        if os.path.exists(self.summary_path):
            with open(self.summary_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    data[row['レストラン']] = int(row['票数'])

        data[restaurant_name] = data.get(restaurant_name, 0) + 1

        with open(self.summary_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['レストラン', '票数'])
            for name, count in data.items():
                writer.writerow([name, count])

    def log_vote(self, user_name, restaurant):
        write_header = not os.path.exists(self.log_path)
        with open(self.log_path, 'a', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            if write_header:
                writer.writerow(['名前', 'レストラン'])
            writer.writerow([user_name, restaurant])

    def get_unique_restaurants(self):
        restaurants = []
        seen = set()
        if os.path.exists(self.log_path):
            with open(self.log_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    r = row['レストラン']
                    if r not in seen:
                        seen.add(r)
                        restaurants.append(r)
        return restaurants

    def show_summary(self):
        print("\n🍽 人気レストランランキング")
        if not os.path.exists(self.summary_path):
            print("（まだ投票はありません）")
            return
        with open(self.summary_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                print(f"{row['レストラン']}: {row['票数']}票")

# ==============================
# クラス：RestaurantApp
# ==============================
class RestaurantApp:
    def __init__(self):
        self.manager = RestaurantManager()
        self.user_name = ""

    def run(self):
        print("こんにちは！おすすめレストラン投票アプリです🍽")
        self.user_name = input("まず、お名前を教えてください：").strip()

        unique_restaurants = self.manager.get_unique_restaurants()
        liked = False

        for rec in unique_restaurants:
            while True:
                print(f"\n{self.user_name}さん、私のオススメのレストランは「{rec}」です。")
                answer = input("このレストランは好きですか？ [Yes/No]：").strip().lower()

                if answer in ['yes', 'y']:
                    self.manager.add_vote(rec)
                    self.manager.log_vote(self.user_name, rec)
                    print("✅ 投票を記録しました！ありがとうございます！")
                    liked = True
                    break
                elif answer in ['no', 'n']:
                    print("😌 そっか、じゃあ他のレストランも見てみましょ！")
                    break
                else:
                    print("⚠️ Yes か No（または Y/N）で答えてください")

            if liked:
                break

        if not liked:
            fav = input(f"\n{self.user_name}さんの好きなレストランをぜひ教えてください！：").strip()
            self.manager.add_vote(fav)
            self.manager.log_vote(self.user_name, fav)
            print(f"✅ 「{fav}」に投票しました！教えてくれてありがとう✨")
        else:
            print(f"\n{self.user_name}さん、また投票しに来てね！😊")

        self.manager.show_summary()

# ==============================
# 実行
# ==============================
if __name__ == '__main__':
    app = RestaurantApp()
    app.run()
