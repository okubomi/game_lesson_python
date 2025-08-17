import pygame
from alien_invasion import AlienInvasion

class Ship:

    def __init__(self,  ai_game:AlienInvasion):# ai_game は、ゲーム全体クラス（class AlienInvasion）を指す
        # 宇宙船の初期設定と表示位置を設定
        self.screen = ai_game.screen
        # ゲーム全体の画面サイズ(四角形)を取得
        self.screen_rect = ai_game.screen.get_rect()

        # 宇宙船の画像、画面サイズを取得
        self.image = pygame.image.load('/images/ship.bmp')
        self.rect = self.image.get_rect()

        # 宇宙船の下部中央を ゲーム全体の画面の下部中央に配置
        self.rect.midbottom = self.screen_rect.midbottom

    def blitme(self):
        """ 宇宙船を現在位置に描画blitする """
        self.screen.blit(self.image, self.rect)