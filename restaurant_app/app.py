from manager import RestaurantManager

class RestaurantApp:
    def __init__(self):
        self.manager = RestaurantManager()
        self.user_name = ''
        self.liked = False

    def greet(self):
        print("こんにちは！おすすめレストラン投票アプリです🍽")
        self.user_name = input("まず、お名前を教えてください：").strip().title()

    def recommend_and_vote(self):
        restaurants = self.manager.get_unique_restaurants()
        for rec in restaurants:
            while True:
                print(f"\n{self.user_name}さん、私のオススメのレストランは「{rec}」です。")
                answer = input("このレストランは好きですか？ [Yes/No]：").strip().lower()
                if answer in ['yes', 'y']:
                    self.manager.add_vote(rec)
                    self.manager.log_vote(self.user_name, rec)
                    print("✅ 投票を記録しました！ありがとうございます！")
                    self.liked = True
                    return  # 1つYESがあれば終了
                elif answer in ['no', 'n']:
                    print("😌 そっか、じゃあ他のレストランも見てみましょ！")
                    break
                else:
                    print("⚠️ Yes か No（または Y/N）で答えてください")

    def ask_favorite(self):
        fav = input(f"\n{self.user_name}さんの好きなレストランをぜひ教えてください！：").strip()
        self.manager.add_vote(fav)
        self.manager.log_vote(self.user_name, fav)
        print(f"✅ 「{fav}」に投票しました！教えてくれてありがとう✨")

    def run(self):
        self.greet()
        self.recommend_and_vote()
        if not self.liked:
            self.ask_favorite()
        else:
            print(f"\n{self.user_name}さん、また投票しに来てね！😊")
        self.manager.show_summary()