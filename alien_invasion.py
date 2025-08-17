import sys
import pygame
# 定数クラスをインポート
from settings import Settings

print("ok")

class AlienInvasion:

    # ゲーム全体の初期設定
    def __init__(self):
        pygame.init()

        # 定数クラスをフィールド化
        self.settings = Settings();

        # 再描画時間を一定にするタイマーを用意
        self.clock = pygame.time.Clock();

        # 画面サイズ指定
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("エイリアンのインベーダーゲーム")

    
     # ゲーム全体の実行処理
    def run_game(self):
        while True:

            # ユーザ入力処理記述部分
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                    # pygame.quit()
            
            # 背景色をセット
            self.screen.fill(self.settings.bg_color);
            # 画面を更新する
            pygame.display.flip()

            # 60回ループ/秒を行う
            self.clock.tick(60);

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()

