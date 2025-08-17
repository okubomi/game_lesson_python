# 私のPygame入門記録

## はじめに
これはPygameを使った簡単なゲーム開発の記録です。

---

## 1. 環境設定
* Pythonをインストール
* Pygameライブラリをインストール
    ```bash
    pip install pygame
    ```

## 2. 最初のウィンドウ

### コード
```python
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Hello Pygame!")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 0, 0)) # 黒で塗りつぶし
    pygame.display.flip()

pygame.quit()
```

### コード解説
このコードは〇〇です。<br>
このコードは〇〇です。<br>
このコードは〇〇です。<br>
このコードは〇〇です。


