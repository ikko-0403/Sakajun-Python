import os
import csv
from collections import Counter

class RestaurantManager:
    def __init__(self, folder='好きなレストラン'):
        self.folder = folder
        self.log_path = os.path.join(folder, 'restaurant_log.csv')
        self.summary_path = os.path.join(folder, 'restaurant_summary.csv')
        os.makedirs(folder, exist_ok=True)

    def add_vote(self, restaurant_name):
        data = self._load_summary()
        data[restaurant_name] = data.get(restaurant_name, 0) + 1
        self._save_summary(data)

    def log_vote(self, name, restaurant):
        write_header = not os.path.exists(self.log_path)
        with open(self.log_path, 'a', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            if write_header:
                writer.writerow(['名前', 'レストラン'])
            writer.writerow([name, restaurant])

    def get_logged_restaurants(self):
        if not os.path.exists(self.log_path):
            return []
        restaurants = []
        seen = set()
        with open(self.log_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                r = row['レストラン']
                if r not in seen:
                    seen.add(r)
                    restaurants.append(r)
        return restaurants

    def _load_summary(self):
        data = {}
        if os.path.exists(self.summary_path):
            with open(self.summary_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    data[row['レストラン']] = int(row['票数'])
        return data

    def _save_summary(self, data):
        with open(self.summary_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['レストラン', '票数'])
            for name, count in data.items():
                writer.writerow([name, count])

    def show_summary(self):
        data = self._load_summary()
        if not data:
            print("まだ投票はありません。")
        else:
            print("\n🍽 人気レストランランキング")
            sorted_data = sorted(data.items(), key=lambda x: x[1], reverse=True)
            for name, count in sorted_data:
                print(f"{name}: {count}票")
