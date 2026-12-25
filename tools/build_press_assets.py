# -*- coding: utf-8 -*-
"""
Generates high-resolution editorial Press Kit assets and downloadable ZIP
under D:\\develop\\logic\\LOGIC-MAIN.github.io\\assets\\press\\
using verified 3K Bento Glass screenshots, borderless app UI captures, and icon assets.
Also generates Product Hunt 1270x760 gallery PNGs & 240x240 thumbnail under marketing/launch_kit_v1.0.121.0/assets/.
"""
import os
import shutil
import zipfile
from PIL import Image, ImageOps

SITE_DIR = r"D:\develop\logic\LOGIC-MAIN.github.io"
PRESS_DIR = os.path.join(SITE_DIR, "assets", "press")
SS_V116 = r"C:\Users\kenjinote\.gemini\antigravity\brain\356f57a8-39d9-4c81-8b59-711ee62b541c\scratch\store_screenshots_v116"
LAUNCH_ASSETS = r"D:\develop\logic\LogicPad\marketing\launch_kit_v1.0.121.0\assets"

os.makedirs(PRESS_DIR, exist_ok=True)
os.makedirs(os.path.join(LAUNCH_ASSETS, "press_1080p"), exist_ok=True)
os.makedirs(os.path.join(LAUNCH_ASSETS, "product_hunt_1270x760"), exist_ok=True)
os.makedirs(os.path.join(LAUNCH_ASSETS, "alternativeto"), exist_ok=True)
os.makedirs(os.path.join(LAUNCH_ASSETS, "article_images"), exist_ok=True)

SLIDE_NAMES = [
    "01_ai_chat_dark",
    "02_2d_array_excel_light",
    "03_local_llm_ollama_dark",
    "04_webview2_python_light",
    "05_rpa_self_healing_dark",
    "06_standalone_exe_builder_light",
]

FACT_SHEET_JA = """========================================================================
LogicPad 公式メディア向けファクトシート（v1.0.121.0）
========================================================================
ソフト名        : LogicPad（ロジックパッド）
最新バージョン  : 1.0.121.0
開発・公開元    : Kenji / LogicPad Project
対応OS          : Windows 10 / Windows 11（64-bit / x64）
配布形態        : Microsoft Store 公式配信（15日間・全機能無料試用あり）
                  ※価格・地域別表示は Microsoft Store ページをご参照ください
Microsoft Store : https://apps.microsoft.com/detail/9P3KN8CGSW72
WinGet 導入     : winget install 9P3KN8CGSW72
公式サイト      : https://logicpad.org/ja/
公式プレスキット: https://logicpad.org/ja/press/
お問い合わせ    : contact@logicpad.org（取材・レビュー・法人大量導入相談）

【主な特長】
1. 純粋 C++ / Direct2D ネイティブ実装の軽快なモダン UI「Bento Glass」
   - Electron や .NET ランタイムに依存しないネイティブ実装で瞬時に起動。
   - 6段階の再生スピード（0.25x〜最速 0ms 待ちゼロ）＆ F10 ステップ実行対応。
2. 全 221 種の標準ノード＆組込 Python 3.13（Pillow 同梱）
   - 4層自己修復 RPA（UIA / アンカー / 画像 / オフライン Windows OCR）
   - Excel / CSV 2次元配列一括処理・双方向コピペ
   - 内蔵 Edge WebView2 ブラウザ自動化（ChromeDriver 更新トラブル不要）
   - 純粋 C++ ネイティブ通信（SMTP/IMAP・Teams・Slack・LINE・Discord・X OAuth 2.0）
3. 内蔵 AI チャット（Ctrl+Space）＆ ローカル LLM（Ollama / LM Studio）対応
   - 自然言語からフローチャートを自動生成・既存フローを非破壊拡張。
   - 5層ローカル機密マスクにより API キーやトークンを外部送信前に端末内保護。
4. 作ったフローを約 860 KB〜の単体 .exe へ 1 クリックビルド（Ctrl+Shift+B）
   - 依存ツリーシェイキング自動軽量化、起動時 GUI 入力フォーム自動生成、
     CLI 引数（--var:）、Windows DPAPI 保護＆AES-256-GCM 暗号化、電子署名対応。
5. 高解像度フローチャート PNG 書き出し ＆ クリップボードコピー（v1.0.121.0 新機能）
   - Ctrl+Shift+E / Ctrl+Shift+C で 2x/3x 高精細ベクター PNG（SNSカード枠・現在テーマ・
     32bit 背景透過）を 1 クリック出力。手順書・資料・SNS 共有に最適。
6. Web サンプル 1,058 選を 1 クリック起動（logicpad:// URI プロトコル・v1.0.121.0）
   - logicpad.org の全 1,058 レシピをワンクリックでキャンバスへ安全に展開（自動実行しない閲覧専用起動）。
7. 全 97 言語 UI 対応（Microsoft Store 86 言語対応）＆ Git フレンドリー .lpf v2 形式

【メディア掲載・画像利用ポリシー】
本プレスキット内のスクリーンショット・アイコン素材は、報道記事・ソフトレビュー・
ブログ・SNS 紹介・動画解説においてクレジット表記のみで自由にご利用いただけます。
========================================================================
"""

FACT_SHEET_EN = """========================================================================
LogicPad Official Media & Press Fact Sheet (v1.0.121.0)
========================================================================
Product Name    : LogicPad
Latest Version  : 1.0.121.0
Developer       : Kenji / LogicPad Project
Platform        : Windows 10 / Windows 11 (64-bit / x64)
Distribution    : Microsoft Store (Official 15-day full-feature Free Trial)
                  * See Microsoft Store listing for current regional pricing
Microsoft Store : https://apps.microsoft.com/detail/9P3KN8CGSW72
WinGet CLI      : winget install 9P3KN8CGSW72
Website         : https://logicpad.org/
Press Kit       : https://logicpad.org/press/
Press Contact   : contact@logicpad.org (Press, Reviews & Volume Licensing)

KEY HIGHLIGHTS:
1. Pure Native C++ / Direct2D Modern "Bento Glass" Workspace
   - Instant startup without Electron or heavy managed runtimes; 6 playback speeds
     (0.25x to 0 ms zero-wait) plus F10 step-by-step live debugging.
2. 221 Built-In Nodes + Zero-Config Bundled Python 3.13 (with Pillow)
   - 4-layer self-healing desktop RPA (UIA, label anchor, template match, offline Windows OCR)
   - Excel/CSV 2D array grids with bidirectional Ctrl+C/V copy-paste
   - Dockable Edge WebView2 browser automation (zero ChromeDriver mismatch errors)
   - Pure native C++ TLS networking (SMTP/IMAP, Teams, Slack, LINE, Discord, X OAuth 2.0)
3. Built-In AI Flowchart Co-Pilot (Ctrl+Space) & Local LLMs (Ollama / LM Studio)
   - Generate or non-destructively extend workflows from plain English; protected by
     5-layer local secret redaction and zero developer telemetry.
4. Compile Any Workflow to a Standalone Windows .exe (~860 KB+ via Ctrl+Shift+B)
   - Automatic dependency tree-shaking, auto-generated startup GUI input forms,
     --var: CLI flags, Windows DPAPI secret vaulting, AES-256-GCM bytecode, Authenticode signing.
5. High-DPI Flowchart PNG Export & Clipboard Copy (New in v1.0.121.0)
   - Press Ctrl+Shift+E / Ctrl+Shift+C for 2x/3x vector PNGs (Social Card frame,
     Current Theme, or true 32-bit Transparent PNG) with optional credit toggle.
6. 1-Click Web Sample Launcher (logicpad:// Protocol · 1,058 Ready-to-Run Samples)
   - Open any of the 1,058 workflow blueprints on logicpad.org directly onto the canvas
     with strict open-only security (never auto-executes) and offline caching.
7. 97 Built-In UI Languages (86 Store Languages) & Git-Friendly Deterministic .lpf v2 JSON

EDITORIAL LICENSE:
All screenshots, icons, and press images in this kit may be freely published in
editorial articles, software reviews, YouTube videos, blogs, and social posts about LogicPad.
========================================================================
"""


def save_resized(src_path: str, dst_path: str, target_size: tuple[int, int], pad_bg=None):
    im = Image.open(src_path)
    if pad_bg is not None:
        im = im.convert("RGB")
        fitted = ImageOps.pad(im, target_size, method=Image.Resampling.LANCZOS, color=pad_bg)
        fitted.save(dst_path, "PNG", optimize=True)
    else:
        im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
        resized = im.resize(target_size, Image.Resampling.LANCZOS)
        resized.save(dst_path, "PNG", optimize=True)


def main():
    # 1. Crisp 512x512 & 256x256 transparent icons + 240x240 Product Hunt thumbnail
    icon_src = os.path.join(SITE_DIR, "icon.png")
    shutil.copy2(icon_src, os.path.join(PRESS_DIR, "logicpad_icon_256.png"))
    save_resized(icon_src, os.path.join(PRESS_DIR, "logicpad_icon_512.png"), (512, 512))
    save_resized(icon_src, os.path.join(LAUNCH_ASSETS, "product_hunt_1270x760", "thumbnail_240x240.png"), (240, 240))

    # 2. Full HD 1920x1080 studio press slides (JA & EN) from 3K store_screenshots_v116
    for idx, slug in enumerate(SLIDE_NAMES, 1):
        ja_src = os.path.join(SS_V116, f"screenshot_ja-jp_{idx}.png")
        en_src = os.path.join(SS_V116, f"screenshot_en_{idx}.png")
        ja_dst = os.path.join(PRESS_DIR, f"ja_{slug}.png")
        en_dst = os.path.join(PRESS_DIR, f"en_{slug}.png")
        save_resized(ja_src, ja_dst, (1920, 1080))
        save_resized(en_src, en_dst, (1920, 1080))
        shutil.copy2(ja_dst, os.path.join(LAUNCH_ASSETS, "press_1080p", f"ja_{slug}.png"))
        shutil.copy2(en_dst, os.path.join(LAUNCH_ASSETS, "press_1080p", f"en_{slug}.png"))

        # Product Hunt exact 1270x760 gallery PNGs (cleanly padded with studio backdrop #F4F6FA)
        ph_dst = os.path.join(LAUNCH_ASSETS, "product_hunt_1270x760", f"ph_{slug}.png")
        save_resized(en_src, ph_dst, (1270, 760), pad_bg=(244, 246, 250))

        # AlternativeTo 1920x1080 PNGs
        shutil.copy2(en_dst, os.path.join(LAUNCH_ASSETS, "alternativeto", f"en_{slug}.png"))

    # 3. Clean borderless raw UI captures (editors love raw UI without marketing headers!)
    raw_pairs = [
        ("showcase_ja_1.png", "raw_ja_dark_ai_workflow.png"),
        ("showcase_ja_2.png", "raw_ja_light_2d_array_grid.png"),
        ("showcase_ja_3.png", "raw_ja_dark_local_llm.png"),
        ("showcase_ja_4.png", "raw_ja_light_web_excel_python.png"),
        ("showcase_en_1.png", "raw_en_dark_ai_workflow.png"),
        ("showcase_en_2.png", "raw_en_light_2d_array_grid.png"),
        ("showcase_en_3.png", "raw_en_dark_local_llm.png"),
        ("showcase_en_4.png", "raw_en_light_web_excel_python.png"),
    ]
    for src_fn, dst_fn in raw_pairs:
        src_p = os.path.join(SITE_DIR, "assets", src_fn)
        dst_p = os.path.join(PRESS_DIR, dst_fn)
        shutil.copy2(src_p, dst_p)
        shutil.copy2(src_p, os.path.join(LAUNCH_ASSETS, "article_images", dst_fn))

    # Also copy key studio slides into article_images for Zenn / Qiita / note / Reddit
    for fn in (
        "ja_01_ai_chat_dark.png",
        "ja_02_2d_array_excel_light.png",
        "ja_03_local_llm_ollama_dark.png",
        "ja_05_rpa_self_healing_dark.png",
        "ja_06_standalone_exe_builder_light.png",
        "en_01_ai_chat_dark.png",
        "en_03_local_llm_ollama_dark.png",
        "en_06_standalone_exe_builder_light.png",
    ):
        shutil.copy2(os.path.join(PRESS_DIR, fn), os.path.join(LAUNCH_ASSETS, "article_images", fn))

    # 4. Write Fact Sheets
    open(os.path.join(PRESS_DIR, "FACT_SHEET_JA.txt"), "w", encoding="utf-8").write(FACT_SHEET_JA)
    open(os.path.join(PRESS_DIR, "FACT_SHEET_EN.txt"), "w", encoding="utf-8").write(FACT_SHEET_EN)

    # 5. Build downloadable Press Kit ZIP
    zip_path = os.path.join(PRESS_DIR, "logicpad_press_kit_v1.0.121.0.zip")
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for fn in sorted(os.listdir(PRESS_DIR)):
            if fn.endswith(".zip"):
                continue
            full_p = os.path.join(PRESS_DIR, fn)
            if os.path.isfile(full_p):
                zf.write(full_p, arcname=f"LogicPad_PressKit_v1.0.121.0/{fn}")

    sz_mb = os.path.getsize(zip_path) / (1024 * 1024)
    print(f"OK: Built Press Kit assets in {PRESS_DIR} and ZIP ({sz_mb:.2f} MB) + Product Hunt / AlternativeTo / Article assets.")


if __name__ == "__main__":
    main()
