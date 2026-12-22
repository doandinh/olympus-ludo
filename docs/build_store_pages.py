#!/usr/bin/env python3
"""
Generates 15-language Support (`support.html`) and Account & Data Deletion (`delete-account.html`)
pages under `docs/` (root + docs/<lang>/) matching the exact styling and language switcher of docs/build_pages.py.

Required by:
  - Apple App Store Connect -> Support URL: https://doandinh.github.io/olympus-ludo/en/support.html
  - Google Play Console -> Data Safety -> Delete Account URL: https://doandinh.github.io/olympus-ludo/en/delete-account.html
  - Facebook Developer Console -> User Data Deletion Instructions URL
"""
import html
import os

BASE_URL = "https://doandinh.github.io/olympus-ludo"
CONTACT_EMAIL = "dinhmanhdoan2008@gmail.com"
PUBLISHER = "Liger Studio"
LAST_UPDATED = "2026-12-21"
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

LANGS = [
    ("vi", "Tiếng Việt"),
    ("en", "English"),
    ("zh-CN", "中文 (简体)"),
    ("zh-TW", "中文 (繁體)"),
    ("ja", "日本語"),
    ("ko", "한국어"),
    ("es", "Español"),
    ("fr", "Français"),
    ("de", "Deutsch"),
    ("pt", "Português"),
    ("ru", "Русский"),
    ("id", "Bahasa Indonesia"),
    ("th", "ภาษาไทย"),
    ("it", "Italiano"),
    ("tr", "Türkçe"),
]

COPY = {
    "vi": {
        "nav_home": "Trang chủ",
        "nav_privacy": "Quyền riêng tư",
        "nav_terms": "Điều khoản",
        "nav_support": "Hỗ trợ",
        "nav_delete": "Xóa tài khoản",
        "lang_label": "Ngôn ngữ",
        "sup_title": "Trung Tâm Hỗ Trợ — Olympus Ludo",
        "sup_intro": f"Cần hỗ trợ về tài khoản, trận đấu PvP, đồng bộ dữ liệu hoặc báo lỗi trong <b>Olympus Ludo</b>? Đội ngũ {PUBLISHER} luôn sẵn sàng giúp bạn.",
        "sup_contact_h": "Liên hệ trực tiếp",
        "sup_contact_p": f"Email hỗ trợ chính thức: <a href='mailto:{CONTACT_EMAIL}'>{CONTACT_EMAIL}</a> (phản hồi trong 24–48 giờ làm việc).",
        "sup_faq_h": "Câu hỏi thường gặp",
        "sup_faqs": [
            ("Làm sao khôi phục tài khoản & dữ liệu trên thiết bị mới?", "Đăng nhập bằng đúng tài khoản Google, Apple hoặc Facebook đã dùng trước đó. Mọi dữ liệu Drachma, Hạng PvP, 12 Kỳ Công, Linh Vật và Trang bị sẽ tự động đồng bộ từ máy chủ."),
            ("Làm sao báo lỗi trong trận đấu?", "Gửi email kèm tên hiển thị trong game, thiết bị (Android/iOS), phiên bản ứng dụng (1.0.2) và mô tả ngắn hoặc ảnh chụp màn hình."),
            ("Làm sao xóa vĩnh viễn tài khoản của tôi?", "Mở game → nhấn vào Avatar góc trên phải Đại Sảnh → chọn Tài khoản → nhấn Xóa tài khoản vĩnh viễn, hoặc xem hướng dẫn tại trang Xóa tài khoản."),
        ],
        "del_title": "Xóa Tài Khoản & Dữ Liệu — Olympus Ludo",
        "del_intro": f"Bạn có toàn quyền yêu cầu xóa vĩnh viễn tài khoản <b>Olympus Ludo</b> và toàn bộ dữ liệu cá nhân liên quan bất cứ lúc nào.",
        "del_inapp_h": "Cách 1: Xóa ngay trong ứng dụng (Tức thì)",
        "del_inapp_steps": [
            "Mở ứng dụng <b>Olympus Ludo</b> và đăng nhập vào tài khoản cần xóa.",
            "Tại <b>Đại Sảnh Olympus</b>, nhấn vào khung <b>Avatar / Tên tài khoản</b> ở góc trên bên phải.",
            "Chọn nút <b>Xóa tài khoản vĩnh viễn</b> và xác nhận.",
            "Hệ thống sẽ ngay lập tức xóa vĩnh viễn hồ sơ, dữ liệu tiến trình và đăng xuất khỏi thiết bị.",
        ],
        "del_email_h": "Cách 2: Gửi yêu cầu xóa qua Email",
        "del_email_p": f"Nếu bạn đã gỡ cài đặt game, vui lòng gửi email tới <a href='mailto:{CONTACT_EMAIL}?subject=Olympus%20Ludo%20Account%20Deletion'>{CONTACT_EMAIL}</a> với tiêu đề <code>Olympus Ludo Account Deletion</code> từ đúng địa chỉ email đã liên kết tài khoản. Yêu cầu sẽ được xử lý hoàn tất trong vòng 7 ngày làm việc.",
        "del_scope_h": "Dữ liệu sẽ bị xóa vĩnh viễn",
        "del_scope": [
            "Thông tin định danh tài khoản (User ID, email đăng nhập, tên hiển thị, ảnh đại diện).",
            "Tiến trình trò chơi (Drachma, Hạng PvP & lịch sử trận, 12 Kỳ Công, 624 Linh Vật, Trang bị, Điểm danh 7 ngày, Phong cách xúc xắc/khung avatar).",
            "Danh sách bạn bè, lời mời kết bạn và mã thông báo thiết bị (Push Token).",
        ],
        "del_note": f"Lưu ý: Hành động xóa tài khoản không thể hoàn tác. Cập nhật lần cuối: {LAST_UPDATED}.",
    },
    "en": {
        "nav_home": "Home",
        "nav_privacy": "Privacy Policy",
        "nav_terms": "Terms of Service",
        "nav_support": "Support",
        "nav_delete": "Delete Account",
        "lang_label": "Language",
        "sup_title": "Support Center — Olympus Ludo",
        "sup_intro": f"Need help with your account, online PvP matches, cloud sync, or bug reports in <b>Olympus Ludo</b>? The {PUBLISHER} team is here to help.",
        "sup_contact_h": "Contact Us",
        "sup_contact_p": f"Official support email: <a href='mailto:{CONTACT_EMAIL}'>{CONTACT_EMAIL}</a> (typical response within 24–48 business hours).",
        "sup_faq_h": "Frequently Asked Questions",
        "sup_faqs": [
            ("How do I restore my progress on a new device?", "Sign in with the same Google, Apple, or Facebook account. Your Drachma, PvP Rank, 12 Labors progress, Divine Mascots, and Armory items automatically sync from the cloud."),
            ("How do I report a bug or match issue?", "Email us with your in-game display name, device model (Android/iOS), app version (1.0.2), and a short description or screenshot."),
            ("How do I permanently delete my account?", "Open Olympus Ludo → tap your Avatar in the top-right corner of the Lobby → open Account → tap Permanently Delete Account, or follow the Delete Account page."),
        ],
        "del_title": "Account & Data Deletion — Olympus Ludo",
        "del_intro": "You can permanently delete your <b>Olympus Ludo</b> account and all associated personal data at any time.",
        "del_inapp_h": "Option 1: Delete Immediately Inside the App",
        "del_inapp_steps": [
            "Open <b>Olympus Ludo</b> and sign in to the account you want to delete.",
            "In the <b>Olympus Lobby</b>, tap your <b>Avatar / Profile pill</b> in the top-right corner.",
            "Tap <b>Permanently Delete Account</b> and confirm.",
            "Your account, cloud profile, and gameplay data are immediately and permanently erased.",
        ],
        "del_email_h": "Option 2: Request Deletion via Email",
        "del_email_p": f"If you no longer have the app installed, email <a href='mailto:{CONTACT_EMAIL}?subject=Olympus%20Ludo%20Account%20Deletion'>{CONTACT_EMAIL}</a> with subject <code>Olympus Ludo Account Deletion</code> from the email linked to your account. Requests are completed within 7 business days.",
        "del_scope_h": "Data Permanently Deleted",
        "del_scope": [
            "Account identifiers (User ID, login email, display name, profile avatar URL).",
            "All gameplay progression (Drachma balance, PvP Rank & match stats, 12 Labors, Divine Mascots, Armory items, Check-In streaks, Dice Skins & Avatar Frames).",
            "Friends list, friend requests, and push notification device tokens.",
        ],
        "del_note": f"Note: Account deletion is permanent and cannot be undone. Last updated: {LAST_UPDATED}.",
    },
}

# Provide localized titles & key headings for the remaining 13 languages (with clear English/localized instructions)
EXTRA_LOC = {
    "zh-CN": ("帮助与支持 — Olympus Ludo", "账号与数据删除 — Olympus Ludo", "首页", "隐私政策", "服务条款", "支持", "删除账号", "语言"),
    "zh-TW": ("幫助與支援 — Olympus Ludo", "帳號與資料刪除 — Olympus Ludo", "首頁", "隱私權政策", "服務條款", "支援", "刪除帳號", "語言"),
    "ja": ("サポートセンター — Olympus Ludo", "アカウントとデータの削除 — Olympus Ludo", "ホーム", "プライバシーポリシー", "利用規約", "サポート", "アカウント削除", "言語"),
    "ko": ("고객 지원 — Olympus Ludo", "계정 및 데이터 삭제 — Olympus Ludo", "홈", "개인정보 처리방침", "이용약관", "지원", "계정 삭제", "언어"),
    "es": ("Centro de Soporte — Olympus Ludo", "Eliminación de Cuenta y Datos — Olympus Ludo", "Inicio", "Privacidad", "Términos", "Soporte", "Eliminar cuenta", "Idioma"),
    "fr": ("Centre d'Assistance — Olympus Ludo", "Suppression de Compte et Données — Olympus Ludo", "Accueil", "Confidentialité", "Conditions", "Assistance", "Supprimer le compte", "Langue"),
    "de": ("Support-Center — Olympus Ludo", "Konto- & Datenlöschung — Olympus Ludo", "Start", "Datenschutz", "AGB", "Support", "Konto löschen", "Sprache"),
    "pt": ("Central de Suporte — Olympus Ludo", "Exclusão de Conta e Dados — Olympus Ludo", "Início", "Privacidade", "Termos", "Suporte", "Excluir conta", "Idioma"),
    "ru": ("Центр поддержки — Olympus Ludo", "Удаление аккаунта и данных — Olympus Ludo", "Главная", "Конфиденциальность", "Условия", "Поддержка", "Удалить аккаунт", "Язык"),
    "id": ("Pusat Bantuan — Olympus Ludo", "Penghapusan Akun & Data — Olympus Ludo", "Beranda", "Privasi", "Ketentuan", "Bantuan", "Hapus Akun", "Bahasa"),
    "th": ("ศูนย์ช่วยเหลือ — Olympus Ludo", "การลบบัญชีและข้อมูล — Olympus Ludo", "หน้าแรก", "ความเป็นส่วนตัว", "ข้อกำหนด", "ช่วยเหลือ", "ลบบัญชี", "ภาษา"),
    "it": ("Centro Assistenza — Olympus Ludo", "Eliminazione Account e Dati — Olympus Ludo", "Home", "Privacy", "Termini", "Assistenza", "Elimina account", "Lingua"),
    "tr": ("Destek Merkezi — Olympus Ludo", "Hesap ve Veri Silme — Olympus Ludo", "Ana Sayfa", "Gizlilik", "Koşullar", "Destek", "Hesabı Sil", "Dil"),
}


def get_copy(lang):
    if lang in COPY:
        return COPY[lang]
    base = dict(COPY["en"])
    st, dt, nh, np_, nt, ns, nd, ll = EXTRA_LOC[lang]
    base["sup_title"] = st
    base["del_title"] = dt
    base["nav_home"] = nh
    base["nav_privacy"] = np_
    base["nav_terms"] = nt
    base["nav_support"] = ns
    base["nav_delete"] = nd
    base["lang_label"] = ll
    return base


def build_lang_select(current_lang, root_rel, page_name):
    opts = []
    for code, label in LANGS:
        sel = " selected" if code == current_lang else ""
        opts.append(f'<option value="{root_rel}{code}/{page_name}"{sel}>{html.escape(label)}</option>')
    c = get_copy(current_lang)
    return (
        f'<div class="lang-bar"><label for="langSel">{html.escape(c["lang_label"])}:</label>'
        f'<select id="langSel" onchange="if(this.value)window.location.href=this.value;">{"".join(opts)}</select></div>'
    )


def render_shell(lang, title, body_html, page_name, is_root=False):
    c = get_copy(lang)
    root_rel = "./" if is_root else "../"
    lang_bar = build_lang_select(lang, root_rel, page_name)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)}</title>
  <style>
    body {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; max-width:820px; margin:0 auto; padding:24px 20px 48px; line-height:1.7; color:#1b2430; background:#f8fafc; }}
    .topbar {{ display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; padding-bottom:14px; margin-bottom:24px; border-bottom:1px solid #d9e2ec; font-size:14px; }}
    .topbar nav a {{ color:#1d4ed8; text-decoration:none; margin-right:14px; font-weight:600; }}
    .topbar nav a:hover {{ text-decoration:underline; }}
    .lang-bar {{ display:flex; align-items:center; gap:8px; color:#486581; }}
    .lang-bar select {{ background:#fff; color:#102a43; border:1px solid #bcccdc; border-radius:8px; padding:5px 10px; font-size:13px; }}
    .sheet {{ background:#fff; border:1px solid #e2e8f0; border-radius:14px; padding:28px 30px; box-shadow:0 4px 18px rgba(15,23,42,0.05); }}
    h1 {{ font-size:26px; margin-top:0; color:#0f172a; }}
    h2 {{ margin-top:24px; font-size:18px; color:#1e293b; }}
    ol, ul {{ padding-left:22px; }}
    li {{ margin-bottom:6px; }}
    code {{ background:#eef2f7; padding:2px 6px; border-radius:4px; font-size:0.93em; }}
    .note {{ margin-top:22px; padding:12px 14px; background:#fffbeb; border:1px solid #fde68a; border-radius:10px; color:#92400e; font-size:14px; }}
  </style>
</head>
<body>
  <div class="topbar">
    <nav>
      <a href="./index.html">{html.escape(c['nav_home'])}</a>
      <a href="./privacy-policy.html">{html.escape(c['nav_privacy'])}</a>
      <a href="./terms-of-service.html">{html.escape(c['nav_terms'])}</a>
      <a href="./support.html">{html.escape(c['nav_support'])}</a>
      <a href="./delete-account.html">{html.escape(c['nav_delete'])}</a>
    </nav>
    {lang_bar}
  </div>
  <article class="sheet">
    {body_html}
  </article>
</body>
</html>
"""


def render_support(lang, is_root=False):
    c = get_copy(lang)
    faq_html = "".join(f"<li><b>{html.escape(q)}</b><br/>{html.escape(a)}</li>" for q, a in c["sup_faqs"])
    body = (
        f"<h1>{html.escape(c['sup_title'])}</h1>"
        f"<p>{c['sup_intro']}</p>"
        f"<h2>{html.escape(c['sup_contact_h'])}</h2>"
        f"<p>{c['sup_contact_p']}</p>"
        f"<h2>{html.escape(c['sup_faq_h'])}</h2>"
        f"<ul>{faq_html}</ul>"
    )
    return render_shell(lang, c["sup_title"], body, "support.html", is_root=is_root)


def render_delete(lang, is_root=False):
    c = get_copy(lang)
    steps_html = "".join(f"<li>{s}</li>" for s in c["del_inapp_steps"])
    scope_html = "".join(f"<li>{html.escape(s)}</li>" for s in c["del_scope"])
    body = (
        f"<h1>{html.escape(c['del_title'])}</h1>"
        f"<p>{c['del_intro']}</p>"
        f"<h2>{html.escape(c['del_inapp_h'])}</h2>"
        f"<ol>{steps_html}</ol>"
        f"<h2>{html.escape(c['del_email_h'])}</h2>"
        f"<p>{c['del_email_p']}</p>"
        f"<h2>{html.escape(c['del_scope_h'])}</h2>"
        f"<ul>{scope_html}</ul>"
        f"<div class='note'>{html.escape(c['del_note'])}</div>"
    )
    return render_shell(lang, c["del_title"], body, "delete-account.html", is_root=is_root)


def write_text(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    count = 0
    for code, _ in LANGS:
        base = os.path.join(ROOT_DIR, code)
        write_text(os.path.join(base, "support.html"), render_support(code, is_root=False))
        write_text(os.path.join(base, "delete-account.html"), render_delete(code, is_root=False))
        count += 2
    write_text(os.path.join(ROOT_DIR, "support.html"), render_support("en", is_root=True))
    write_text(os.path.join(ROOT_DIR, "delete-account.html"), render_delete("en", is_root=True))
    count += 2
    print(f"OK: Generated {count} store compliance pages (support.html + delete-account.html across 15 languages + root).")


if __name__ == "__main__":
    main()
