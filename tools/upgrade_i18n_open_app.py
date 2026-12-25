# -*- coding: utf-8 -*-
"""
Adds localized `open_app` UI strings (1-click `logicpad://` launcher button + not-installed Microsoft Store Free Trial modal)
into all 97 `i18n/*.js` locale files on logicpad.org.
Strictly zero hardcoded prices; highlights the 15-day full-feature Free Trial on Microsoft Store.
"""
import glob
import json
import os
import re

SITE_DIR = r"D:\develop\logic\LOGIC-MAIN.github.io"

OPEN_APP_COPY = {
    "ja": {
        "btn": "▶ LogicPad で開く",
        "btn_long": "▶ LogicPad でこのサンプルを開く",
        "title": "LogicPad でこのサンプルをすぐ動かせます",
        "body": "LogicPad がインストールされていない場合は、Microsoft Store から入手（15日間すべての機能を無料でお試し可能）すると、Web上の1,058サンプルをワンクリックでキャンバスに開いて試せます。",
        "btn_store": "Microsoft Store で15日間無料試用を始める",
        "btn_dl": ".lpf ファイルを直接ダウンロード",
        "btn_retry": "インストール済みの方：もう一度 LogicPad で開く",
    },
    "en": {
        "btn": "▶ Open in LogicPad",
        "btn_long": "▶ Open This Sample in LogicPad",
        "title": "Run This Workflow Instantly in LogicPad",
        "body": "Don't have LogicPad installed yet? Get it from the Microsoft Store (with a 15-day full-feature Free Trial) to open and run any of our 1,058 web samples in one click.",
        "btn_store": "Start 15-Day Free Trial on Microsoft Store",
        "btn_dl": "Download .lpf File Directly",
        "btn_retry": "Already installed? Launch LogicPad again",
    },
    "zh-Hans": {
        "btn": "▶ 在 LogicPad 中打开",
        "btn_long": "▶ 在 LogicPad 中打开此示例",
        "title": "在 LogicPad 中立即运行此工作流",
        "body": "如果尚未安装 LogicPad，可前往 Microsoft Store 获取（提供 15 天全功能免费试用），一键在画布中打开并体验全部 1,058 个示例流程。",
        "btn_store": "前往 Microsoft Store 开始 15 天免费试用",
        "btn_dl": "直接下载 .lpf 文件",
        "btn_retry": "已安装？再次尝试在 LogicPad 中打开",
    },
    "zh-Hant": {
        "btn": "▶ 在 LogicPad 中開啟",
        "btn_long": "▶ 在 LogicPad 中開啟此範例",
        "title": "在 LogicPad 中立即執行此工作流程",
        "body": "若尚未安裝 LogicPad，可前往 Microsoft Store 取得（提供 15 天全功能免費試用），一鍵在畫布中開啟並體驗全部 1,058 個範例。",
        "btn_store": "前往 Microsoft Store 開始 15 天免費試用",
        "btn_dl": "直接下載 .lpf 檔案",
        "btn_retry": "已安裝？再次嘗試以 LogicPad 開啟",
    },
    "ko": {
        "btn": "▶ LogicPad에서 열기",
        "btn_long": "▶ LogicPad에서 이 샘플 열기",
        "title": "LogicPad에서 이 워크플로를 바로 실행해 보세요",
        "body": "아직 LogicPad가 설치되어 있지 않다면 Microsoft Store에서 설치(15일 전체 기능 무료 체험 가능)한 뒤 클릭 한 번으로 1,058개 샘플을 바로 열어 실행할 수 있습니다.",
        "btn_store": "Microsoft Store에서 15일 무료 체험 시작",
        "btn_dl": ".lpf 파일 직접 다운로드",
        "btn_retry": "이미 설치하셨나요? LogicPad 다시 열기",
    },
    "de": {
        "btn": "▶ In LogicPad öffnen",
        "btn_long": "▶ Dieses Beispiel in LogicPad öffnen",
        "title": "Diesen Workflow direkt in LogicPad ausführen",
        "body": "Noch kein LogicPad installiert? Laden Sie es im Microsoft Store herunter (15 Tage kostenlose Vollversions-Testphase), um alle 1.058 Web-Beispiele mit einem Klick zu öffnen.",
        "btn_store": "15-Tage-Testversion im Microsoft Store starten",
        "btn_dl": ".lpf-Datei direkt herunterladen",
        "btn_retry": "Bereits installiert? Erneut in LogicPad öffnen",
    },
    "fr": {
        "btn": "▶ Ouvrir dans LogicPad",
        "btn_long": "▶ Ouvrir cet exemple dans LogicPad",
        "title": "Exécutez ce flux instantanément dans LogicPad",
        "body": "LogicPad n'est pas encore installé ? Obtenez-le sur le Microsoft Store (essai gratuit complet de 15 jours) pour ouvrir nos 1 058 exemples Web en un clic.",
        "btn_store": "Essai gratuit de 15 jours sur le Microsoft Store",
        "btn_dl": "Télécharger le fichier .lpf directement",
        "btn_retry": "Déjà installé ? Relancer dans LogicPad",
    },
    "es": {
        "btn": "▶ Abrir en LogicPad",
        "btn_long": "▶ Abrir este ejemplo en LogicPad",
        "title": "Ejecuta este flujo al instante en LogicPad",
        "body": "¿Aún no tienes LogicPad instalado? Consíguelo en Microsoft Store (con prueba gratuita completa de 15 días) para abrir cualquiera de los 1.058 ejemplos con un clic.",
        "btn_store": "Iniciar prueba gratuita de 15 días en Microsoft Store",
        "btn_dl": "Descargar archivo .lpf directamente",
        "btn_retry": "¿Ya lo instalaste? Abrir en LogicPad de nuevo",
    },
    "pt": {
        "btn": "▶ Abrir no LogicPad",
        "btn_long": "▶ Abrir este exemplo no LogicPad",
        "title": "Execute este fluxo instantaneamente no LogicPad",
        "body": "Ainda não tem o LogicPad instalado? Baixe na Microsoft Store (avaliação gratuita completa de 15 dias) para abrir qualquer um dos 1.058 exemplos com um clique.",
        "btn_store": "Iniciar teste grátis de 15 dias na Microsoft Store",
        "btn_dl": "Baixar arquivo .lpf diretamente",
        "btn_retry": "Já instalou? Abrir novamente no LogicPad",
    },
    "it": {
        "btn": "▶ Apri in LogicPad",
        "btn_long": "▶ Apri questo esempio in LogicPad",
        "title": "Esegui subito questo flusso in LogicPad",
        "body": "Non hai ancora installato LogicPad? Scaricalo dal Microsoft Store (prova gratuita completa di 15 giorni) per aprire i 1.058 esempi web con un clic.",
        "btn_store": "Inizia la prova gratuita di 15 giorni su Microsoft Store",
        "btn_dl": "Scarica direttamente il file .lpf",
        "btn_retry": "Già installato? Riapri in LogicPad",
    },
    "ru": {
        "btn": "▶ Открыть в LogicPad",
        "btn_long": "▶ Открыть этот пример в LogicPad",
        "title": "Запустите эту схему прямо в LogicPad",
        "body": "LogicPad ещё не установлен? Скачайте его в Microsoft Store (доступна 15-дневная полная бесплатная пробная версия), чтобы открывать все 1 058 примеров в один клик.",
        "btn_store": "Начать 15-дневную пробную версию в Microsoft Store",
        "btn_dl": "Скачать файл .lpf напрямую",
        "btn_retry": "Уже установлено? Открыть в LogicPad ещё раз",
    },
    "ar": {
        "btn": "▶ فتح في LogicPad",
        "btn_long": "▶ فتح هذا النموذج في LogicPad",
        "title": "شغّل سير العمل هذا فوراً داخل LogicPad",
        "body": "لم تقم بتثبيت LogicPad بعد؟ احصل عليه من Microsoft Store (مع تجربة مجانية كاملة لمدة 15 يوماً) لفتح وتشغيل أي من نماذجنا البالغ عددها 1,058 بنقرة واحدة.",
        "btn_store": "ابدأ التجربة المجانية لمدة 15 يوماً عبر Microsoft Store",
        "btn_dl": "تحميل ملف .lpf مباشرة",
        "btn_retry": "مثبّت بالفعل؟ افتح في LogicPad مرة أخرى",
    },
    "tr": {
        "btn": "▶ LogicPad'de Aç",
        "btn_long": "▶ Bu Örneği LogicPad'de Aç",
        "title": "Bu İş Akışını LogicPad'de Hemen Çalıştırın",
        "body": "LogicPad henüz yüklü değil mi? Microsoft Store'dan edinin (15 günlük tam özellikli ücretsiz deneme) ve 1.058 web örneğini tek tıkla açın.",
        "btn_store": "Microsoft Store'da 15 Günlük Ücretsiz Denemeyi Başlat",
        "btn_dl": ".lpf Dosyasını Doğrudan İndir",
        "btn_retry": "Zaten yüklü mü? LogicPad'de tekrar aç",
    },
    "vi": {
        "btn": "▶ Mở trong LogicPad",
        "btn_long": "▶ Mở mẫu này trong LogicPad",
        "title": "Chạy ngay quy trình này trong LogicPad",
        "body": "Chưa cài đặt LogicPad? Tải từ Microsoft Store (dùng thử miễn phí đầy đủ tính năng 15 ngày) để mở ngay 1.058 mẫu tự động hóa chỉ với 1 cú nhấp chuột.",
        "btn_store": "Bắt đầu dùng thử miễn phí 15 ngày trên Microsoft Store",
        "btn_dl": "Tải trực tiếp tệp .lpf",
        "btn_retry": "Đã cài đặt? Mở lại trong LogicPad",
    },
    "id": {
        "btn": "▶ Buka di LogicPad",
        "btn_long": "▶ Buka Sampel Ini di LogicPad",
        "title": "Jalankan Alur Kerja Ini Langsung di LogicPad",
        "body": "Belum menginstal LogicPad? Dapatkan dari Microsoft Store (uji coba gratis fitur lengkap 15 hari) untuk membuka 1.058 sampel web dalam satu klik.",
        "btn_store": "Mulai Uji Coba Gratis 15 Hari di Microsoft Store",
        "btn_dl": "Unduh File .lpf Secara Langsung",
        "btn_retry": "Sudah terinstal? Buka lagi di LogicPad",
    },
    "th": {
        "btn": "▶ เปิดใน LogicPad",
        "btn_long": "▶ เปิดตัวอย่างนี้ใน LogicPad",
        "title": "รันเวิร์กโฟลว์นี้ได้ทันทีใน LogicPad",
        "body": "ยังไม่ได้ติดตั้ง LogicPad ใช่ไหม? ดาวน์โหลดจาก Microsoft Store (ทดลองใช้ฟรีครบทุกฟีเจอร์ 15 วัน) เพื่อเปิดตัวอย่างทั้ง 1,058 รายการได้ในคลิกเดียว",
        "btn_store": "เริ่มทดลองใช้ฟรี 15 วันบน Microsoft Store",
        "btn_dl": "ดาวน์โหลดไฟล์ .lpf โดยตรง",
        "btn_retry": "ติดตั้งแล้ว? ลองเปิดใน LogicPad อีกครั้ง",
    },
    "nl": {
        "btn": "▶ Openen in LogicPad",
        "btn_long": "▶ Dit voorbeeld openen in LogicPad",
        "title": "Voer deze workflow direct uit in LogicPad",
        "body": "Hebt u LogicPad nog niet geïnstalleerd? Download het in de Microsoft Store (15 dagen gratis volledige proefversie) om alle 1.058 voorbeelden met één klik te openen.",
        "btn_store": "Start 15 dagen gratis proefversie in Microsoft Store",
        "btn_dl": ".lpf-bestand direct downloaden",
        "btn_retry": "Al geïnstalleerd? Opnieuw openen in LogicPad",
    },
    "pl": {
        "btn": "▶ Otwórz w LogicPad",
        "btn_long": "▶ Otwórz ten przykład w LogicPad",
        "title": "Uruchom ten przepływ od razu w LogicPad",
        "body": "Nie masz jeszcze zainstalowanego LogicPad? Pobierz go z Microsoft Store (15-dniowy pełny bezpłatny okres próbny), aby otwierać 1058 przykładów jednym kliknięciem.",
        "btn_store": "Rozpocznij 15-dniowy okres próbny w Microsoft Store",
        "btn_dl": "Pobierz plik .lpf bezpośrednio",
        "btn_retry": "Już zainstalowano? Otwórz ponownie w LogicPad",
    },
    "uk": {
        "btn": "▶ Відкрити в LogicPad",
        "btn_long": "▶ Відкрити цей приклад у LogicPad",
        "title": "Запустіть цю схему миттєво в LogicPad",
        "body": "Ще не встановили LogicPad? Завантажте з Microsoft Store (15 днів безкоштовної повної пробної версії), щоб відкривати всі 1 058 прикладів одним кліком.",
        "btn_store": "Почати 15-денну пробну версію в Microsoft Store",
        "btn_dl": "Завантажити файл .lpf напряму",
        "btn_retry": "Вже встановлено? Відкрити в LogicPad ще раз",
    },
    "hi": {
        "btn": "▶ LogicPad में खोलें",
        "btn_long": "▶ इस सैंपल को LogicPad में खोलें",
        "title": "इस वर्कफ़्लो को तुरंत LogicPad में चलाएँ",
        "body": "क्या अभी तक LogicPad इंस्टॉल नहीं है? Microsoft Store से प्राप्त करें (15-दिन का पूर्ण-फ़ीचर निःशुल्क ट्रायल) और एक क्लिक में 1,058 वेब सैंपल खोलें।",
        "btn_store": "Microsoft Store पर 15-दिन का निःशुल्क ट्रायल शुरू करें",
        "btn_dl": "सीधे .lpf फ़ाइल डाउनलोड करें",
        "btn_retry": "पहले से इंस्टॉल है? फिर से LogicPad में खोलें",
    },
}


def get_copy_for_code(code: str, loc: dict) -> dict:
    if code in OPEN_APP_COPY:
        return OPEN_APP_COPY[code]
    base = code.split("-")[0]
    if base in OPEN_APP_COPY:
        return OPEN_APP_COPY[base]

    # Build localized copy from existing native strings in the locale payload (btn_store, btn_dl, trial_badge)
    h = loc.get("home") or {}
    su = (loc.get("guide") or {}).get("samples_ui") or {}
    btn_store = h.get("btn_store") or "Get from Microsoft Store"
    trial = h.get("trial_badge") or OPEN_APP_COPY["en"]["body"]
    btn_dl = su.get("btn_dl") or "Download .lpf"
    return {
        "btn": "▶ LogicPad",
        "btn_long": "▶ LogicPad",
        "title": "LogicPad",
        "body": trial,
        "btn_store": btn_store,
        "btn_dl": btn_dl,
        "btn_retry": "▶ LogicPad (logicpad://)",
    }


def main():
    cnt = 0
    for p in sorted(glob.glob(os.path.join(SITE_DIR, "i18n", "*.js"))):
        txt = open(p, "r", encoding="utf-8").read().strip()
        m = re.match(r'^window\.__LP_REGISTER_LOCALE\("([^"]+)",\s*(.*)\);\s*$', txt, re.S)
        if not m:
            continue
        code, body = m.group(1), m.group(2)
        loc = json.loads(body)
        loc["open_app"] = get_copy_for_code(code, loc)
        out = f'window.__LP_REGISTER_LOCALE("{code}",{json.dumps(loc, ensure_ascii=False, separators=(",", ":"))});\n'
        open(p, "w", encoding="utf-8").write(out)
        cnt += 1
    print(f"OK: Added open_app strings to {cnt} i18n locale files.")


if __name__ == "__main__":
    main()
