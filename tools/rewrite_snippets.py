# -*- coding: utf-8 -*-
"""
検索結果でクリックされるように、個別ページ p/<name>.html のタイトルと説明文を書きかえる（2026-12-05）

Search Console（11/7〜12/5）で「〇〇 英語」の検索に5,720回表示されたのにクリックは25回だった。
説明文に英語名の由来まで全部書いていて、検索結果を見ただけで用が済んでいたのが原因と考え、
説明文では由来の答えを書かず、ページを開くと読める中身（名前の意味、豆知識、図鑑の和訳）を予告する形に変える。
検索の対象（noindex でない）ページだけを書きかえる。何度実行しても同じ結果。
  python3 tools/rewrite_snippets.py
"""
import glob, html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    n = 0
    for f in glob.glob(os.path.join(ROOT, "p", "*.html")):
        s = open(f, encoding="utf-8").read()
        if "pk-hero" not in s or "noindex" in s:
            continue
        m = re.search(r"<title>(.+?)の英語名は「(.+?)」｜.*?（No\.(\d+)）</title>", s)
        if not m:
            continue
        jn, en, no = m.group(1), html.unescape(m.group(2)), m.group(3)
        if 'id="origin"' in s:
            title = f"{jn}の英語名は「{en}」｜名前の意味と豆知識（No.{no}）"
            desc = (f"{jn}の英語名「{en}」には、どんな言葉が隠れている？ 名前の意味と、人に話したくなる豆知識を出典つきで紹介。"
                    f"英語版図鑑の説明文の日本語訳と、図鑑に出てくる英単語も読めます。")
        else:
            # 由来の欄がないページでは「名前の意味」を約束しない
            title = f"{jn}の英語名は「{en}」｜豆知識と英語版図鑑の和訳（No.{no}）"
            desc = (f"{jn}の英語名は「{en}」。人に話したくなる{jn}の豆知識を出典つきで紹介。"
                    f"英語版図鑑の説明文の日本語訳と、図鑑に出てくる英単語も読めます。")
        t = html.escape(title, quote=True); d = html.escape(desc, quote=True)
        s2 = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", s, count=1)
        s2 = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', s2, count=1)
        s2 = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', s2, count=1)
        s2 = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">', s2, count=1)
        if s2 != s:
            open(f, "w", encoding="utf-8").write(s2); n += 1
    print(n, "ページのタイトルと説明文を書きかえました")

main()
