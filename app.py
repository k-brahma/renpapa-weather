"""
tkinter シンプル天気アプリ
"""
from datetime import datetime
import json
import tkinter as tk
from tkinter import messagebox
import urllib.parse
import urllib.request


class WeatherApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("天気予報アプリ")
        self.geometry("340x280")
        self.resizable(False, False)

        # 日本語名 -> API用の都市名
        self.cities = {
            "広島市": "Hiroshima",
            "山口市": "Yamaguchi",
            "大阪市": "Osaka",
            "横浜市": "Yokohama",
        }

        self.selected_city = tk.StringVar(value="広島市")
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self, text="都市を選択してください", font=("Arial", 12, "bold")).pack(pady=10)

        radio_frame = tk.Frame(self)
        radio_frame.pack(pady=4)

        for city in self.cities:
            tk.Radiobutton(
                radio_frame,
                text=city,
                variable=self.selected_city,
                value=city,
                font=("Arial", 11),
                anchor="w",
                width=12,
            ).pack(anchor="w", padx=10, pady=2)

        tk.Button(
            self,
            text="天気を取得",
            command=self.get_weather,
            font=("Arial", 12),
            bg="lightblue",
            padx=16,
            pady=4,
        ).pack(pady=16)

    def get_weather(self):
        city_ja = self.selected_city.get()
        city_en = self.cities[city_ja]

        # クエリパラメータとして都市名をエンコード
        encoded_city = urllib.parse.quote(city_en)
        url = f"https://wttr.in/{encoded_city}?format=j1"

        try:
            with urllib.request.urlopen(url, timeout=8) as response:
                data = json.loads(response.read().decode("utf-8"))

            current = data["current_condition"][0]
            today = data["weather"][0]
            now = datetime.now().strftime("%Y年%m月%d日 %H:%M")

            weather_info = (
                f"{city_ja}の天気情報\n\n"
                f"日時: {now}\n"
                f"天気: {current['weatherDesc'][0]['value']}\n"
                f"気温: {current['temp_C']}℃\n"
                f"最高/最低: {today['maxtempC']}℃ / {today['mintempC']}℃\n"
                f"湿度: {current['humidity']}%\n"
                f"風速: {current['windspeedKmph']} km/h"
            )

            messagebox.showinfo(f"{city_ja}の天気", weather_info)

        except Exception as e:
            messagebox.showerror(
                "エラー",
                "天気情報の取得に失敗しました。\n\n"
                f"エラー内容: {e}\n\n"
                "・インターネット接続を確認してください\n"
                "・しばらく時間をおいて再試行してください",
            )


if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()
