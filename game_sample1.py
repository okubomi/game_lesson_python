import pygame
from pygame.locals import *

#pagameの初期化
pygame.init()

#画面サイズの設定
screen_width = 600
screen_height = 600

screen = pygame.display.set_mode((screen_height,screen_width))

#画面タイトルの設定
pygame.display.set_caption("ゲーム作成練習")

# 色の定義 (R, G, B)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# プレイヤーの四角形の設定
player_x = 350
player_y = 250
player_width = 50
player_height = 50
player_speed = 5

#ゲームの開始ループ
running = True
while running:
    for event in pygame.event.get():
        # 画面の×ボタンをクリックする
        if event.type == pygame.QUIT:
            # ゲームのループを終了
            running = False

        # キーを押しっぱなしにした時の処理
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed
        if keys[pygame.K_UP]:
            player_y -= player_speed
        if keys[pygame.K_DOWN]:
            player_y += player_speed
           
        
        # 画面の背景色を設定
        screen.fill((100,200,255))

        # 描画する文字列の設定（白色）
        # --- ここにフォントの定義を追加します ---
        # 第1引数: フォントファイルへのパス (Noneでデフォルトフォント)
        # 第2引数: フォントサイズ
        font = pygame.font.Font(None, 74) # デフォルトフォント、サイズ74
        text = font.render("TEST", True, (255, 255, 255))

        # 文字列の表示位置
        screen.blit(text, [20, 100])

         # プレイヤーの四角形の描画
        pygame.draw.rect(screen, RED, (player_x, player_y, player_width, player_height))


        # 画面の更新
        pygame.display.flip()

# game終了
pygame.quit()