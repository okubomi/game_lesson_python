import matplotlib.font_manager as fm

# システムが利用可能なフォントのリストを取得
font_list = fm.findSystemFonts(fontpaths=None, fontext='ttf')

# フォントファイルからフォント名を取得して表示
for font_path in font_list:
    try:
        prop = fm.FontProperties(fname=font_path)
        # 日本語フォントっぽい名前だけフィルタリングする（例：'Gothic', 'Mincho', 'Meiryo', 'Yu' などを含むもの）
        if 'Gothic' in prop.get_name() or 'Mincho' in prop.get_name() or 'Meiryo' in prop.get_name() or 'Yu' in prop.get_name():
             print(prop.get_name())
    except:
        # フォントファイルの読み込みエラーを無視
        pass