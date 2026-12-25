# -*- coding: utf-8 -*-
"""
Upgrade all 97 i18n/<lang>.js locale files in LOGIC-MAIN.github.io with:
1. home.trial_badge — Native 97-language "15-day full-feature Free Trial on Microsoft Store" badge (no hardcoded fixed prices!)
2. nav.recipes & nav.solutions — Native navigation labels for the 1,058 Automation Recipes Hub & Use-Case Solutions
3. home.hist_blocks[0] — Prepend v1.0.120.0 milestone (Bento Glass UI overhaul, 15-day Free Trial, In-App Store Review, Multiline Up/Down navigation, Claude Code CLI hardening, 86 Store languages)
Idempotent: safely updates or replaces existing fields on re-run.
"""
import json
import os
import re

SITE_DIR = r"D:\develop\logic\LOGIC-MAIN.github.io"
I18N_DIR = os.path.join(SITE_DIR, "i18n")

# (trial_badge, nav_recipes, nav_solutions, v120_release_bullet)
UPGRADES = {
    "ja": (
        "15日間すべての機能を無料でお試し可能（Microsoft Store 公式配信）",
        "自動化レシピ 1,058選",
        "用途別活用法",
        "v1.0.120.0: アイコン統一モダンUI「Bento Glass」全面刷新・15日間無料試用版＆アプリ内評価対応・複数行エディタ行移動・Claude Code CLI安定化 — 目に優しい低彩度ライト／ダークの Bento Glass ワークスペース、カテゴリ別ベクターアイコン＆1行要約ピル付きノード、二重リング選択ハンドルへ全面刷新。プロパティ複数行入力欄の上下矢印キー行移動、Claude Code CLI の非同期3パイプ分離＆JSON抽出堅牢化、全86 Store言語パッケージ対応、アプリ内評価ポップアップおよび15日間の全機能無料試用版に対応しました。",
    ),
    "en": (
        "15-day full-feature Free Trial available officially on Microsoft Store",
        "1,058 Recipes",
        "Solutions",
        "v1.0.120.0: Modern 'Bento Glass' UI Overhaul, 15-Day Free Trial & In-App Store Rating, Multiline Arrow Navigation & Hardened Claude Code CLI — Redesigned Light and Dark workspaces around eye-friendly Bento Glass cards, category vector badges, 1-line parameter summary pills, and unified dual-ring handles. Added Up/Down arrow line navigation in multiline inputs, isolated 3-pipe async I/O for Claude Code CLI, full 86-language Store package registration, non-intrusive in-app Store rating, and a 15-day full-feature free trial.",
    ),
    "zh-Hans": (
        "Microsoft Store 官方提供 15 天全功能免费试用",
        "1,058 自动化示例",
        "行业方案",
        "v1.0.120.0: 全新“Bento Glass”现代界面重构、15天全功能免费试用与应用内评分、多行方向键跨行移动与 Claude Code CLI 稳定化 — 全面升级护眼浅色/深色 Bento Glass 工作区、分类矢量图标节点与双环选择手柄；新增多行文本框上下方向键跨行移动、Claude Code CLI 异步三管道隔离、86种商店语言包支持及15天全功能免费试用。",
    ),
    "zh-Hant": (
        "Microsoft Store 官方提供 15 天完整功能免費試用",
        "1,058 自動化範例",
        "應用方案",
        "v1.0.120.0: 全新「Bento Glass」現代介面重構、15天完整功能免費試用與應用內評分、多行方向鍵跨行移動與 Claude Code CLI 穩定化 — 全面升級護眼淺色／深色 Bento Glass 工作區、分類向量圖示節點與雙環選取控制點；新增多行輸入欄上下方向鍵跨行移動、Claude Code CLI 非同步三管道隔離、86種商店語言套件支援及15天免費試用。",
    ),
    "ko": (
        "Microsoft Store 공식 15일 전체 기능 무료 체험 제공",
        "1,058 자동화 레시피",
        "활용 솔루션",
        "v1.0.120.0: 모던 'Bento Glass' UI 전면 개편, 15일 무료 체험 및 앱 내 평가 지원, 여러 줄 화살표 행 이동 및 Claude Code CLI 안정화 — 눈이 편안한 라이트/다크 Bento Glass 워크스페이스와 카테고리 벡터 배지 노드로 전면 개편하고, 여러 줄 입력란 ↑/↓ 행 이동, Claude Code CLI 비동기 파이프 분리, 86개 스토어 언어 지원 및 15일 전체 기능 무료 체험을 추가했습니다.",
    ),
    "de": (
        "15 Tage kostenlose Vollversions-Testphase offiziell im Microsoft Store",
        "1.058 Rezepte",
        "Lösungen",
        "v1.0.120.0: Modernes „Bento Glass“-UI-Redesign, 15 Tage Gratis-Testversion & In-App-Bewertung, Mehrzeilen-Pfeilnavigation & Claude Code CLI-Härtung — Neues augenschonendes Light/Dark-Workspace-Design mit Vektor-Badges, Parameter-Vorschau, ↑/↓-Zeilennavigation, 86 Store-Sprachen und 15-tägiger kostenloser Vollversions-Testphase.",
    ),
    "fr": (
        "Essai gratuit complet de 15 jours disponible sur le Microsoft Store",
        "1 058 Recettes",
        "Solutions",
        "v1.0.120.0 : Refonte moderne « Bento Glass », essai gratuit de 15 jours et notation intégrée, navigation multiligne ↑/↓ et stabilisation Claude Code CLI — Nouvel espace clair/sombre Bento Glass, badges vectoriels par catégorie, navigation ↑/↓ dans les champs multilignes, prise en charge de 86 langues du Store et essai gratuit complet de 15 jours.",
    ),
    "es": (
        "Prueba gratuita completa de 15 días disponible en Microsoft Store",
        "1.058 Recetas",
        "Soluciones",
        "v1.0.120.0: Rediseño moderno «Bento Glass», prueba gratuita de 15 días y valoración integrada, navegación multilínea ↑/↓ y mejora de Claude Code CLI — Nuevo espacio claro/oscuro Bento Glass, iconos vectoriales por categoría, navegación con flechas en campos multilínea, 86 idiomas en la Tienda y prueba gratuita completa de 15 días.",
    ),
    "pt": (
        "Teste gratuito completo de 15 dias disponível na Microsoft Store",
        "1.058 Receitas",
        "Soluções",
        "v1.0.120.0: Novo visual moderno «Bento Glass», teste gratuito de 15 dias e avaliação integrada, navegação multilinha ↑/↓ e melhoria do Claude Code CLI — Espaço claro/escuro Bento Glass, ícones vetoriais por categoria, navegação por setas em campos multilinha, 86 idiomas na Loja e teste gratuito completo de 15 dias.",
    ),
    "it": (
        "Prova gratuita completa di 15 giorni disponibile su Microsoft Store",
        "1.058 Ricette",
        "Soluzioni",
        "v1.0.120.0: Nuova interfaccia moderna «Bento Glass», prova gratuita di 15 giorni e valutazione in-app, navigazione multiriga ↑/↓ e stabilità Claude Code CLI — Spazio chiaro/scuro Bento Glass, badge vettoriali per categoria, navigazione con frecce nei campi multiriga, 86 lingue sullo Store e prova gratuita completa di 15 giorni.",
    ),
    "nl": (
        "15 dagen gratis volledige proefversie beschikbaar in de Microsoft Store",
        "1.058 Recepten",
        "Oplossingen",
        "v1.0.120.0: Vernieuwde 'Bento Glass'-interface, 15 dagen gratis proefversie & in-app beoordeling, meerregelige pijlnavigatie & Claude Code CLI-stabiliteit — Nieuw licht/donker Bento Glass-werkblad, vectorbadges, ↑/↓-regelnavigatie, 86 Store-talen en 15 dagen gratis uitproberen.",
    ),
    "ru": (
        "Бесплатная пробная версия на 15 дней со всеми функциями в Microsoft Store",
        "1 058 рецептов",
        "Решения",
        "v1.0.120.0: Обновлённый интерфейс «Bento Glass», бесплатная пробная версия на 15 дней и оценка в приложении, навигация ↑/↓ в многострочных полях и стабилизация Claude Code CLI — Современное светлое и тёмное рабочее пространство, векторные значки узлов, поддержка 86 языков Microsoft Store и 15 дней бесплатного пробного периода.",
    ),
    "uk": (
        "15-денна безкоштовна пробна версія з усіма функціями в Microsoft Store",
        "1 058 рецептів",
        "Рішення",
        "v1.0.120.0: Оновлений інтерфейс «Bento Glass», 15-денна безкоштовна пробна версія та оцінювання в застосунку, навігація ↑/↓ у багаторядкових полях і стабілізація Claude Code CLI — Сучасний світлий і темний робочий простір, підтримка 86 мов Microsoft Store і 15 днів безкоштовного тестування.",
    ),
    "pl": (
        "15-dniowa bezpłatna wersja próbna z pełną funkcjonalnością w Microsoft Store",
        "1058 przepisów",
        "Rozwiązania",
        "v1.0.120.0: Nowoczesny interfejs „Bento Glass”, 15-dniowy darmowy okres próbny i ocena w aplikacji, nawigacja ↑/↓ w polach wielowierszowych oraz stabilizacja Claude Code CLI — Odświeżony jasny/ciemny obszar roboczy, 86 języków w Microsoft Store i 15 dni bezpłatnego testowania wszystkich funkcji.",
    ),
    "tr": (
        "Microsoft Store'da tüm özellikleriyle 15 günlük ücretsiz deneme sürümü",
        "1.058 Tarif",
        "Çözümler",
        "v1.0.120.0: Modern 'Bento Glass' arayüz yenilemesi, 15 günlük ücretsiz deneme ve uygulama içi değerlendirme, çok satırlı ↑/↓ gezintisi ve Claude Code CLI kararlılığı — Yenilenen açık/koyu çalışma alanı, 86 Mağaza dili desteği ve tüm özellikleriyle 15 günlük ücretsiz deneme.",
    ),
    "ar": (
        "تجربة مجانية كاملة لمدة 15 يوماً متاحة رسمياً عبر Microsoft Store",
        "1,058 وصفة أتمتة",
        "الحلول",
        "v1.0.120.0: واجهة «Bento Glass» العصرية الجديدة، وتجربة مجانية شاملة لمدة 15 يوماً مع التقييم داخل التطبيق، والتنقل بالأسهم في الحقول متعددة الأسطر، وتعزيز استقرار Claude Code CLI ودعم 86 لغة في المتجر.",
    ),
    "he": (
        "תקופת ניסיון חינם ל-15 יום עם כל היכולות זמינה ב-Microsoft Store",
        "1,058 תבניות",
        "פתרונות",
        "v1.0.120.0: עיצוב ממשק מודרני 'Bento Glass', ניסיון חינם ל-15 יום ודירוג מתוך האפליקציה, ניווט בחיצים בשדות מרובי שורות, ייצוב Claude Code CLI ותמיכה ב-86 שפות בחנות.",
    ),
    "fa": (
        "۱۵ روز نسخه آزمایشی رایگان با تمام امکانات در Microsoft Store",
        "۱٬۰۵۸ الگوی آماده",
        "راهکارها",
        "v1.0.120.0: بازطراحی مدرن رابط کاربری «Bento Glass»، نسخه آزمایشی رایگان ۱۵ روزه و امتیازدهی درون‌برنامه‌ای، پیمایش با کلیدهای جهت‌نما در فیلدهای چندخطی و پشتیبانی از ۸۶ زبان فروشگاه.",
    ),
    "ur": (
        "Microsoft Store پر تمام فیچرز کے ساتھ 15 دن کا مفت ٹرائل دستیاب ہے",
        "1,058 نمونے",
        "حل",
        "v1.0.120.0: جدید 'Bento Glass' انٹرفیس، 15 دن کا مکمل مفت ٹرائل اور ایپ کے اندر درجہ بندی، ملٹی لائن فیلڈز میں اوپر/نیچے کلیدی حرکت اور 86 اسٹور زبانوں کی سپورٹ۔",
    ),
    "hi": (
        "Microsoft Store पर सभी सुविधाओं के साथ 15-दिन का निःशुल्क ट्रायल उपलब्ध",
        "1,058 रेसिपी",
        "समाधान",
        "v1.0.120.0: आधुनिक 'Bento Glass' UI री-डिज़ाइन, 15-दिन का निःशुल्क ट्रायल व इन-ऐप रेटिंग, मल्टीलाइन फ़ील्ड में ↑/↓ लाइन नेविगेशन, Claude Code CLI स्थिरता और 86 स्टोर भाषाओं का समर्थन।",
    ),
    "th": (
        "ทดลองใช้ฟรีครบทุกฟีเจอร์ 15 วันอย่างเป็นทางการบน Microsoft Store",
        "1,058 ตัวอย่างงาน",
        "โซลูชัน",
        "v1.0.120.0: โฉมใหม่ UI สไตล์ 'Bento Glass', ทดลองใช้ฟรีครบทุกฟีเจอร์ 15 วันพร้อมการให้คะแนนในแอป, เลื่อนบรรทัดด้วยปุ่มลูกศรขึ้น/ลงในช่องข้อความหลายบรรทัด และรองรับ 86 ภาษาใน Store",
    ),
    "vi": (
        "Dùng thử miễn phí 15 ngày đầy đủ tính năng chính thức trên Microsoft Store",
        "1.058 mẫu tự động",
        "Giải pháp",
        "v1.0.120.0: Giao diện 'Bento Glass' hiện đại mới, dùng thử miễn phí 15 ngày & đánh giá ngay trong ứng dụng, di chuyển dòng ↑/↓ trong ô nhiều dòng, tối ưu Claude Code CLI và hỗ trợ 86 ngôn ngữ trên Store.",
    ),
    "id": (
        "Uji coba gratis 15 hari dengan fitur lengkap resmi di Microsoft Store",
        "1.058 Resep",
        "Solusi",
        "v1.0.120.0: Pembaruan antarmuka modern 'Bento Glass', uji coba gratis 15 hari & ulasan di dalam aplikasi, navigasi baris ↑/↓ pada input multibaris, stabilitas Claude Code CLI, dan dukungan 86 bahasa Store.",
    ),
    "ms": (
        "Percubaan percuma penuh 15 hari tersedia secara rasmi di Microsoft Store",
        "1,058 Resipi",
        "Penyelesaian",
        "v1.0.120.0: Reka bentuk semula UI moden 'Bento Glass', percubaan percuma 15 hari & penilaian dalam aplikasi, navigasi baris ↑/↓ dalam input berbilang baris serta sokongan 86 bahasa Store.",
    ),
    "sv": (
        "15 dagars kostnadsfri provperiod med alla funktioner i Microsoft Store",
        "1 058 Recept",
        "Lösningar",
        "v1.0.120.0: Modernt 'Bento Glass'-gränssnitt, 15 dagars kostnadsfri provperiod & betyg i appen, ↑/↓-radnavigering i flerradsfält samt stöd för 86 språk i Microsoft Store.",
    ),
    "da": (
        "15 dages gratis prøveperiode med alle funktioner i Microsoft Store",
        "1.058 Opskrifter",
        "Løsninger",
        "v1.0.120.0: Moderne 'Bento Glass'-brugerflade, 15 dages gratis prøveperiode & bedømmelse i appen, ↑/↓-linjenavigation i flerlinjefelter samt 86 Store-sprog.",
    ),
    "no": (
        "15 dagers gratis prøveperiode med alle funksjoner i Microsoft Store",
        "1 058 Oppskrifter",
        "Løsninger",
        "v1.0.120.0: Moderne 'Bento Glass'-grensesnitt, 15 dagers gratis prøveperiode og vurdering i appen, ↑/↓-linjenavigasjon i flerlinjefelt samt støtte for 86 Store-språk.",
    ),
    "fi": (
        "15 päivän täyden toiminnallisuuden maksuton kokeilu Microsoft Storessa",
        "1 058 Reseptiä",
        "Ratkaisut",
        "v1.0.120.0: Uudistettu 'Bento Glass' -käyttöliittymä, 15 päivän maksuton kokeilu ja sovelluksen sisäinen arviointi, ↑/↓-rivinavigointi monirivikentissä sekä 86 Store-kielen tuki.",
    ),
    "cs": (
        "15denní bezplatná zkušební verze se všemi funkcemi v Microsoft Store",
        "1 058 receptů",
        "Řešení",
        "v1.0.120.0: Moderní rozhraní „Bento Glass“, 15denní bezplatná zkušební verze a hodnocení v aplikaci, řádková navigace ↑/↓ ve víceřádkových polích a podpora 86 jazyků ve Store.",
    ),
    "sk": (
        "15-dňová bezplatná skúšobná verzia so všetkými funkciami v Microsoft Store",
        "1 058 receptov",
        "Riešenia",
        "v1.0.120.0: Moderné rozhranie „Bento Glass“, 15-dňová bezplatná skúšobná verzia a hodnotenie v aplikácii, riadková navigácia ↑/↓ vo viacriadkových poliach a 86 jazykov v Store.",
    ),
    "hu": (
        "15 napos, teljes funkcionalitású ingyenes próbaidőszak a Microsoft Store-ban",
        "1 058 Recept",
        "Megoldások",
        "v1.0.120.0: Modern „Bento Glass” felület, 15 napos ingyenes próba és alkalmazáson belüli értékelés, ↑/↓ sornavigáció többsoros mezőkben és 86 áruházi nyelv támogatása.",
    ),
    "ro": (
        "Perioadă de probă gratuită de 15 zile cu toate funcțiile în Microsoft Store",
        "1.058 Rețete",
        "Soluții",
        "v1.0.120.0: Interfață modernă „Bento Glass”, perioadă gratuită de 15 zile și evaluare în aplicație, navigare ↑/↓ în câmpuri multilinie și suport pentru 86 de limbi în Store.",
    ),
    "bg": (
        "15-дневен безплатен пробен период с всички функции в Microsoft Store",
        "1058 рецепти",
        "Решения",
        "v1.0.120.0: Модерен интерфейс „Bento Glass“, 15-дневен безплатен пробен период и оценка в приложението, навигация ↑/↓ в многоредови полета и поддръжка на 86 езика в Store.",
    ),
    "el": (
        "Δωρεάν δοκιμή 15 ημερών με όλες τις δυνατότητες στο Microsoft Store",
        "1.058 Συνταγές",
        "Λύσεις",
        "v1.0.120.0: Σύγχρονο περιβάλλον «Bento Glass», δωρεάν δοκιμή 15 ημερών & αξιολόγηση εντός εφαρμογής, πλοήγηση γραμμών ↑/↓ σε πεδία πολλαπλών γραμμών και 86 γλώσσες στο Store.",
    ),
}

# Language family fallbacks for regional variants & remaining languages
ALIAS_BASE = {
    "en-US": "en",
    "en-GB": "en",
    "pt-BR": "pt",
    "pt-PT": "pt",
}


def get_upgrade_for_lang(code: str, loc_obj: dict):
    if code in UPGRADES:
        return UPGRADES[code]
    if code in ALIAS_BASE:
        return UPGRADES[ALIAS_BASE[code]]

    # Build a clean localized tuple leveraging store_aso_v119.json shortDescription trial phrase if present, else English
    aso_path = r"D:\develop\logic\LogicPad\scripts\store_aso_v119.json"
    aso_map = {}
    if os.path.exists(aso_path):
        aso_map = json.load(open(aso_path, "r", encoding="utf-8"))
    shot_key = loc_obj.get("shot", code)
    aso_entry = aso_map.get(code) or aso_map.get(shot_key) or {}
    extra_feats = aso_entry.get("extraFeatures") or []
    trial_txt = extra_feats[1] if len(extra_feats) >= 2 else UPGRADES["en"][0]
    samples_lbl = (loc_obj.get("guide", {}).get("toc_samples") or "Recipes") + " (1,058)"
    solutions_lbl = loc_obj.get("nav", {}).get("features") or "Solutions"
    v120_bullet = "v1.0.120.0: " + (extra_feats[1] if len(extra_feats) >= 2 else UPGRADES["en"][3])
    return (trial_txt, samples_lbl, solutions_lbl, v120_bullet)


def main():
    files = sorted(f for f in os.listdir(I18N_DIR) if f.endswith(".js"))
    updated = 0
    for fn in files:
        path = os.path.join(I18N_DIR, fn)
        raw = open(path, "r", encoding="utf-8").read().strip()
        m = re.match(r'^(window\.__LP_REGISTER_LOCALE\("([^"]+)",\s*)(.*)(\);?)\s*$', raw, re.S)
        if not m:
            raise ValueError(f"Unexpected format in {fn}")
        prefix, code, json_body, suffix = m.group(1), m.group(2), m.group(3), m.group(4)
        obj = json.loads(json_body)

        trial_badge, nav_recipes, nav_solutions, v120_bullet = get_upgrade_for_lang(code, obj)
        obj.setdefault("nav", {})["recipes"] = nav_recipes
        obj["nav"]["solutions"] = nav_solutions
        obj.setdefault("home", {})["trial_badge"] = trial_badge

        hist = obj["home"].get("hist_blocks") or []
        if hist and isinstance(hist[0], list) and len(hist[0]) >= 3 and isinstance(hist[0][2], list):
            bullets = [b for b in hist[0][2] if not str(b).startswith("v1.0.120.0:")]
            bullets.insert(0, v120_bullet)
            hist[0][2] = bullets
            hist[0][1] = "2026 — v1.0.120 Latest"

        new_raw = f'window.__LP_REGISTER_LOCALE("{code}",{json.dumps(obj, ensure_ascii=False, separators=(",", ":"))});\n'
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_raw)
        updated += 1

    print(f"OK: Upgraded {updated} locale files in {I18N_DIR}")


if __name__ == "__main__":
    main()
