# coding: utf-8

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns # よりきれいなグラフのためにSeabornもインポート

# --- ここから追加 ---
# 日本語フォントの設定
# 利用可能なフォントに応じてパスや名前を調整してください
# Macの場合の例:
# plt.rcParams['font.family'] = 'Hiragino Sans' # 'Hiragino Sans GB' も試してみてください
# Windowsの場合の例:
plt.rcParams['font.family'] = 'MS Gothic' # 'Yu Gothic' や 'MS Gothic', 'MS UI Gothic' も試してみてください
# Linuxの場合の例:
# plt.rcParams['font.family'] = 'TakaoGothic' # または 'Noto Sans CJK JP' など

# 文字化け対策（負の符号）
plt.rcParams['axes.unicode_minus'] = False
# --- ここまで追加 ---

# 1. CSVファイルの読み込み
try:
    df = pd.read_csv('data.csv')
except FileNotFoundError:
    print("エラー: 'data.csv' ファイルが見つかりません。")
    print("サンプルCSVファイルがスクリプトと同じディレクトリにあるか確認してください。")
    exit()

# 読み込んだデータの確認 (オプション)
# print(df)

# 2. グラフの作成

# 日付データを時系列データとして認識させる
df['Date'] = pd.to_datetime(df['Date'])

# Seabornのスタイルを設定 (グラフがきれいになります)
sns.set_style("whitegrid")

# 線グラフの作成
plt.figure(figsize=(10, 6)) # グラフのサイズを設定 (幅10インチ, 高さ6インチ)
plt.plot(df['Date'], df['Sales'], label='sales', marker='o') # 売上を線グラフで描画
plt.plot(df['Date'], df['Expenses'], label='cost', marker='x') # 経費を線グラフで描画

# グラフのタイトルと軸ラベルを設定
plt.title('Sales and Cost 週間売上と経費の推移') # グラフのタイトル
plt.xlabel('Date') # X軸のラベル
plt.ylabel('Money(yen)') # Y軸のラベル

plt.xticks(rotation=45) # X軸の目盛りラベルを45度回転させて見やすくする
plt.legend() # 凡例を表示 (label='...' で指定したものが表示される)
plt.grid(True) # グリッド線を表示

# グラフの表示
plt.tight_layout() # レイアウトを調整してラベルが重ならないようにする
plt.show() # グラフを表示

print("グラフが表示されました。")