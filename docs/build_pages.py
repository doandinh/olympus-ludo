#!/usr/bin/env python3
"""
Generator for Olympus Ludo GitHub Pages (15 supported languages matching OlympusLocalization.cs).
Generates static HTML pages with full Open Graph meta tags per language so Facebook/Zalo/Twitter
crawlers get the exact localized title/description/locale, plus a language switcher dropdown on every page.

Outputs for each of the 15 languages under docs/<lang>/:
  - docs/<lang>/index.html
  - docs/<lang>/share/celebration.html
  - docs/<lang>/share/mascot.html
  - docs/<lang>/privacy-policy.html
  - docs/<lang>/terms-of-service.html
And root aliases under docs/ (defaulting to en/vi with auto-browser-language links).
"""

import html
import json
import os

BASE_URL = "https://doandinh.github.io/olympus-ludo"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.ligerstudio.olympus.ludo"
IOS_URL = "https://apps.apple.com/app/id6846091777"
FB_APP_ID = "1504018321674747"
PUBLISHER = "Liger Studio"
CONTACT_EMAIL = "dinhmanhdoan2008@gmail.com"
LAST_UPDATED = "2026-12-22"
IOS_APP_ID = "6846091777"
ANDROID_PACKAGE = "com.ligerstudio.olympus.ludo"

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
METADATA_JSON_PATH = os.path.normpath(
    os.path.join(ROOT_DIR, "..", "StoreRelease", "Metadata", "store_metadata_all_15langs.json")
)

with open(METADATA_JSON_PATH, "r", encoding="utf-8") as _mf:
    STORE_METADATA = {item["code"]: item for item in json.load(_mf)}

MARKETING_LABELS = {
    "vi": ("Giới thiệu nổi bật", "Mô tả chi tiết", "Có gì mới — Phiên bản 1.0.2", "Từ khóa", "Hỗ trợ", "Xóa tài khoản"),
    "en": ("Promotional Text", "Game Description", "What's New in Version 1.0.2", "Keywords", "Support", "Delete Account"),
    "zh-CN": ("宣传语", "游戏简介", "1.0.2 版本更新内容", "关键词", "支持", "删除账号"),
    "zh-TW": ("宣傳標語", "遊戲簡介", "1.0.2 版本更新內容", "關鍵字", "支援", "刪除帳號"),
    "ja": ("プロモーションテキスト", "ゲーム概要", "バージョン 1.0.2 の新機能", "キーワード", "サポート", "アカウント削除"),
    "ko": ("프로모션 텍스트", "게임 설명", "버전 1.0.2 새로운 기능", "키워드", "지원", "계정 삭제"),
    "es": ("Texto promocional", "Descripción del juego", "Novedades de la versión 1.0.2", "Palabras clave", "Soporte", "Eliminar cuenta"),
    "fr": ("Texte promotionnel", "Description du jeu", "Nouveautés de la version 1.0.2", "Mots-clés", "Assistance", "Supprimer le compte"),
    "de": ("Werbetext", "Spielbeschreibung", "Neu in Version 1.0.2", "Schlüsselwörter", "Support", "Konto löschen"),
    "pt": ("Texto promocional", "Descrição do jogo", "Novidades da versão 1.0.2", "Palavras-chave", "Suporte", "Excluir conta"),
    "ru": ("Промотекст", "Описание игры", "Что нового в версии 1.0.2", "Ключевые слова", "Поддержка", "Удалить аккаунт"),
    "id": ("Teks Promosi", "Deskripsi Game", "Yang Baru di Versi 1.0.2", "Kata Kunci", "Bantuan", "Hapus Akun"),
    "th": ("ข้อความโปรโมต", "คำอธิบายเกม", "มีอะไรใหม่ในเวอร์ชัน 1.0.2", "คำสำคัญ", "ช่วยเหลือ", "ลบบัญชี"),
    "it": ("Testo promozionale", "Descrizione del gioco", "Novità della versione 1.0.2", "Parole chiave", "Assistenza", "Elimina account"),
    "tr": ("Tanıtım Metni", "Oyun Açıklaması", "Sürüm 1.0.2 Yenilikleri", "Anahtar Kelimeler", "Destek", "Hesabı Sil"),
}

LANGS = [
    ("vi", "vi_VN", "Tiếng Việt"),
    ("en", "en_US", "English"),
    ("zh-CN", "zh_CN", "中文 (简体)"),
    ("zh-TW", "zh_TW", "中文 (繁體)"),
    ("ja", "ja_JP", "日本語"),
    ("ko", "ko_KR", "한국어"),
    ("es", "es_ES", "Español"),
    ("fr", "fr_FR", "Français"),
    ("de", "de_DE", "Deutsch"),
    ("pt", "pt_BR", "Português"),
    ("ru", "ru_RU", "Русский"),
    ("id", "id_ID", "Bahasa Indonesia"),
    ("th", "th_TH", "ภาษาไทย"),
    ("it", "it_IT", "Italiano"),
    ("tr", "tr_TR", "Türkçe"),
]

# Full UI + OpenGraph copy for all 15 languages
SITE_COPY = {
    "vi": {
        "badge": "Cờ Cá Ngựa Thần Thoại Hy Lạp",
        "idx_title": "Olympus Ludo — Cờ Cá Ngựa Thần Thoại Hy Lạp",
        "idx_desc": "Nhập vai 16 Vị Thần Olympus, chinh phục 12 Kỳ Công hàng tuần, sưu tầm 624 Linh Vật Độc Bản và tranh tài Đấu Trường PvP trực tuyến!",
        "idx_body": "Cờ Cá Ngựa Thần Thoại Hy Lạp — 16 Vị Thần Olympus, 12 Kỳ Công hàng tuần, 624 Linh Vật Độc Bản và Đấu Trường PvP Trực Tuyến.",
        "cel_title": "Olympus Ludo — Hoàn Thành 12 Kỳ Công Thần Thoại!",
        "cel_desc": "12 Linh Thú cùng chúc mừng chiến thắng vĩ đại trên Đỉnh Olympus. Tham gia ngay Olympus Ludo và chinh phục 52 bộ kỳ công độc đáo!",
        "cel_h1": "HOÀN THÀNH 12 KỲ CÔNG — OLYMPUS LUDO",
        "cel_game_lbl": "Trò chơi:",
        "cel_game_val": "Olympus Ludo — 12 Kỳ Công",
        "cel_set_lbl": "Bộ chiến công:",
        "cel_set_def": "12 Kỳ Công Thần Thoại",
        "cel_time_lbl": "Thời gian hoàn thành:",
        "mas_title": "Olympus Ludo — Mở Khóa Linh Vật Độc Bản!",
        "mas_desc": "Sưu tầm 624 Linh Vật Thần Thoại không trùng lặp qua 52 bộ 12 Kỳ Công. Tải Olympus Ludo và mở khóa linh vật của riêng bạn!",
        "mas_h1": "LINH VẬT ĐỘC BẢN — OLYMPUS LUDO",
        "mas_name_lbl": "Linh thú:",
        "mas_name_def": "Linh Vật Thần Thoại Olympus",
        "mas_desc_lbl": "Mô tả:",
        "mas_set_lbl": "Bộ chiến công:",
        "mas_time_lbl": "Thời gian hoàn thành:",
        "get_on": "TẢI TRÊN",
        "coming_on": "SẮP CÓ TRÊN",
        "nav_labors": "12 Kỳ Công",
        "nav_mascots": "Linh Vật Độc Bản",
        "nav_home": "Trang chủ",
        "nav_privacy": "Chính sách quyền riêng tư",
        "nav_terms": "Điều khoản sử dụng",
        "lang_label": "Ngôn ngữ",
        "qr_android": "Quét mã tải Android",
        "qr_ios": "Quét mã tải iOS",
    },
    "en": {
        "badge": "Greek Mythology Ludo",
        "idx_title": "Olympus Ludo — Greek Mythology Strategy Ludo",
        "idx_desc": "Command 16 Greek Gods of Olympus, conquer the weekly 12 Labors, collect 624 Unique Divine Mascots, and battle in Online PvP Arena!",
        "idx_body": "Greek Mythology Strategy Ludo — 16 Gods of Olympus, weekly 12 Labors, 624 Unique Divine Mascots, and Online PvP Arena.",
        "cel_title": "Olympus Ludo — 12 Labors Conquered!",
        "cel_desc": "12 Divine Mascots celebrate a legendary victory atop Mount Olympus. Play Olympus Ludo and conquer all 52 mythic labor sets!",
        "cel_h1": "12 LABORS CONQUERED — OLYMPUS LUDO",
        "cel_game_lbl": "Game:",
        "cel_game_val": "Olympus Ludo — 12 Labors",
        "cel_set_lbl": "Labor Set:",
        "cel_set_def": "Mythic 12 Labors",
        "cel_time_lbl": "Completed At:",
        "mas_title": "Olympus Ludo — Unique Divine Mascot Unlocked!",
        "mas_desc": "Collect 624 one-of-a-kind Mythic Mascots across 52 weekly sets of the 12 Labors. Download Olympus Ludo and unlock yours today!",
        "mas_h1": "UNIQUE DIVINE MASCOT — OLYMPUS LUDO",
        "mas_name_lbl": "Mascot:",
        "mas_name_def": "Olympus Divine Mascot",
        "mas_desc_lbl": "Description:",
        "mas_set_lbl": "Labor Set:",
        "mas_time_lbl": "Completed At:",
        "get_on": "GET IT ON",
        "coming_on": "COMING SOON ON",
        "nav_labors": "12 Labors",
        "nav_mascots": "Divine Mascots",
        "nav_home": "Home",
        "nav_privacy": "Privacy Policy",
        "nav_terms": "Terms of Service",
        "lang_label": "Language",
        "qr_android": "Scan for Android",
        "qr_ios": "Scan for iOS",
    },
    "zh-CN": {
        "badge": "希腊神话策略飞行棋",
        "idx_title": "Olympus Ludo — 希腊神话策略飞行棋",
        "idx_desc": "驾驭16位奥林匹斯众神，征服每周十二试炼，收集624只唯一神兽，征战在线PvP竞技场！",
        "idx_body": "希腊神话策略飞行棋 — 16位奥林匹斯众神、每周十二试炼、624只唯一神兽与实时PvP竞技场。",
        "cel_title": "Olympus Ludo — 通关十二试炼！",
        "cel_desc": "12只神话神兽在奥林匹斯之巅共庆辉煌胜利！立即加入 Olympus Ludo，征服全部52套试炼挑战！",
        "cel_h1": "通关十二试炼 — OLYMPUS LUDO",
        "cel_game_lbl": "游戏：",
        "cel_game_val": "Olympus Ludo — 十二试炼",
        "cel_set_lbl": "试炼套装：",
        "cel_set_def": "神话十二试炼",
        "cel_time_lbl": "完成时间：",
        "mas_title": "Olympus Ludo — 解锁唯一神兽！",
        "mas_desc": "在52套十二试炼中收集624只绝不重复的神话神兽。立即下载 Olympus Ludo 解锁你的专属神兽！",
        "mas_h1": "唯一神兽 — OLYMPUS LUDO",
        "mas_name_lbl": "神兽：",
        "mas_name_def": "奥林匹斯神兽",
        "mas_desc_lbl": "简介：",
        "mas_set_lbl": "试炼套装：",
        "mas_time_lbl": "完成时间：",
        "get_on": "立即下载",
        "coming_on": "即将上线",
        "nav_labors": "十二试炼",
        "nav_mascots": "唯一神兽",
        "nav_home": "首页",
        "nav_privacy": "隐私政策",
        "nav_terms": "服务条款",
        "lang_label": "语言",
        "qr_android": "扫码下载 Android",
        "qr_ios": "扫码下载 iOS",
    },
    "zh-TW": {
        "badge": "希臘神話策略飛行棋",
        "idx_title": "Olympus Ludo — 希臘神話策略飛行棋",
        "idx_desc": "駕馭16位奧林匹斯眾神，征服每週十二試煉，收集624隻唯一神獸，征戰線上PvP競技場！",
        "idx_body": "希臘神話策略飛行棋 — 16位奧林匹斯眾神、每週十二試煉、624隻唯一神獸與即時PvP競技場。",
        "cel_title": "Olympus Ludo — 通關十二試煉！",
        "cel_desc": "12隻神話神獸在奧林匹斯之巔共慶輝煌勝利！立即加入 Olympus Ludo，征服全部52套試煉挑戰！",
        "cel_h1": "通關十二試煉 — OLYMPUS LUDO",
        "cel_game_lbl": "遊戲：",
        "cel_game_val": "Olympus Ludo — 十二試煉",
        "cel_set_lbl": "試煉套裝：",
        "cel_set_def": "神話十二試煉",
        "cel_time_lbl": "完成時間：",
        "mas_title": "Olympus Ludo — 解鎖唯一神獸！",
        "mas_desc": "在52套十二試煉中收集624隻絕不重複的神話神獸。立即下載 Olympus Ludo 解鎖你的專屬神獸！",
        "mas_h1": "唯一神獸 — OLYMPUS LUDO",
        "mas_name_lbl": "神獸：",
        "mas_name_def": "奧林匹斯神獸",
        "mas_desc_lbl": "簡介：",
        "mas_set_lbl": "試煉套裝：",
        "mas_time_lbl": "完成時間：",
        "get_on": "立即下載",
        "coming_on": "即將上線",
        "nav_labors": "十二試煉",
        "nav_mascots": "唯一神獸",
        "nav_home": "首頁",
        "nav_privacy": "隱私權政策",
        "nav_terms": "服務條款",
        "lang_label": "語言",
        "qr_android": "掃碼下載 Android",
        "qr_ios": "掃碼下載 iOS",
    },
    "ja": {
        "badge": "ギリシャ神話ストラテジー・ルドー",
        "idx_title": "Olympus Ludo — ギリシャ神話ストラテジー・ルドー",
        "idx_desc": "16柱のオリンポスの神々を操り、毎週の12の試練を制覇！624体の固有マスコットを集めてオンラインPvPで戦おう！",
        "idx_body": "ギリシャ神話ストラテジー・ルドー — 16柱のオリンポスの神々、12の試練、624体の固有マスコット、オンラインPvPアリーナ。",
        "cel_title": "Olympus Ludo — 12の試練を完全制覇！",
        "cel_desc": "12体の神話マスコットがオリンポスの頂で栄光の勝利を祝福！今すぐ Olympus Ludo で52セットの試練に挑戦しよう！",
        "cel_h1": "12の試練を完全制覇 — OLYMPUS LUDO",
        "cel_game_lbl": "ゲーム：",
        "cel_game_val": "Olympus Ludo — 12の試練",
        "cel_set_lbl": "試練セット：",
        "cel_set_def": "神話の12の試練",
        "cel_time_lbl": "達成日時：",
        "mas_title": "Olympus Ludo — 固有の神話マスコットを解放！",
        "mas_desc": "52セットの12の試練で重複なしの624体の神話マスコットをコレクション！今すぐダウンロードして手に入れよう！",
        "mas_h1": "固有マスコット — OLYMPUS LUDO",
        "mas_name_lbl": "マスコット：",
        "mas_name_def": "オリンポス神話マスコット",
        "mas_desc_lbl": "説明：",
        "mas_set_lbl": "試練セット：",
        "mas_time_lbl": "達成日時：",
        "get_on": "ダウンロード",
        "coming_on": "近日公開",
        "nav_labors": "12の試練",
        "nav_mascots": "固有マスコット",
        "nav_home": "ホーム",
        "nav_privacy": "プライバシーポリシー",
        "nav_terms": "利用規約",
        "lang_label": "言語",
        "qr_android": "Android版QRコード",
        "qr_ios": "iOS版QRコード",
    },
    "ko": {
        "badge": "그리스 신화 전략 루도",
        "idx_title": "Olympus Ludo — 그리스 신화 전략 루도",
        "idx_desc": "16명의 올림포스 신을 지휘하고 매주 12가지 과업을 정복하세요! 624종의 고유 신수 수집과 실시간 온라인 PvP 아레나!",
        "idx_body": "그리스 신화 전략 루도 — 16명의 올림포스 신, 매주 12가지 과업, 624종의 고유 신수, 온라인 PvP 아레나.",
        "cel_title": "Olympus Ludo — 12가지 과업 완전 정복!",
        "cel_desc": "12마리의 신화 마스코트가 올림포스 정상에서 위대한 승리를 축하합니다! 지금 Olympus Ludo에서 52개의 과업 세트에 도전하세요!",
        "cel_h1": "12가지 과업 정복 — OLYMPUS LUDO",
        "cel_game_lbl": "게임:",
        "cel_game_val": "Olympus Ludo — 12가지 과업",
        "cel_set_lbl": "과업 세트:",
        "cel_set_def": "신화의 12가지 과업",
        "cel_time_lbl": "완료 시간:",
        "mas_title": "Olympus Ludo — 고유 신수 마스코트 잠금 해제!",
        "mas_desc": "52개 과업 세트를 통해 중복 없는 624종의 신화 마스코트를 수집하세요. 지금 다운로드해 나만의 신수를 만나보세요!",
        "mas_h1": "고유 신수 — OLYMPUS LUDO",
        "mas_name_lbl": "마스코트:",
        "mas_name_def": "올림포스 신수",
        "mas_desc_lbl": "설명:",
        "mas_set_lbl": "과업 세트:",
        "mas_time_lbl": "완료 시간:",
        "get_on": "다운로드",
        "coming_on": "출시 예정",
        "nav_labors": "12가지 과업",
        "nav_mascots": "고유 신수",
        "nav_home": "홈",
        "nav_privacy": "개인정보처리방침",
        "nav_terms": "이용약관",
        "lang_label": "언어",
        "qr_android": "Android QR 스캔",
        "qr_ios": "iOS QR 스캔",
    },
    "es": {
        "badge": "Ludo de Mitología Griega",
        "idx_title": "Olympus Ludo — Ludo Estratégico de Mitología Griega",
        "idx_desc": "¡Dirige a 16 dioses del Olimpo, conquista los 12 Trabajos semanales, colecciona 624 Mascotas Divinas únicas y compite en PvP online!",
        "idx_body": "Ludo Estratégico de Mitología Griega — 16 dioses del Olimpo, 12 Trabajos semanales, 624 Mascotas Divinas únicas y Arena PvP online.",
        "cel_title": "Olympus Ludo — ¡12 Trabajos Conquistados!",
        "cel_desc": "12 Mascotas Divinas celebran una victoria legendaria en la cima del Olimpo. ¡Juega a Olympus Ludo y conquista los 52 conjuntos míticos!",
        "cel_h1": "¡12 TRABAJOS CONQUISTADOS — OLYMPUS LUDO!",
        "cel_game_lbl": "Juego:",
        "cel_game_val": "Olympus Ludo — 12 Trabajos",
        "cel_set_lbl": "Conjunto:",
        "cel_set_def": "12 Trabajos Míticos",
        "cel_time_lbl": "Completado el:",
        "mas_title": "Olympus Ludo — ¡Mascota Divina Única Desbloqueada!",
        "mas_desc": "Colecciona 624 Mascotas Míticas irrepetibles a lo largo de 52 conjuntos de los 12 Trabajos. ¡Descarga Olympus Ludo ahora!",
        "mas_h1": "MASCOTA DIVINA ÚNICA — OLYMPUS LUDO",
        "mas_name_lbl": "Mascota:",
        "mas_name_def": "Mascota Divina del Olimpo",
        "mas_desc_lbl": "Descripción:",
        "mas_set_lbl": "Conjunto:",
        "mas_time_lbl": "Completado el:",
        "get_on": "DISPONIBLE EN",
        "coming_on": "PRÓXIMAMENTE EN",
        "nav_labors": "12 Trabajos",
        "nav_mascots": "Mascotas Divinas",
        "nav_home": "Inicio",
        "nav_privacy": "Política de Privacidad",
        "nav_terms": "Términos de Servicio",
        "lang_label": "Idioma",
        "qr_android": "Escanea para Android",
        "qr_ios": "Escanea para iOS",
    },
    "fr": {
        "badge": "Ludo de Mythologie Grecque",
        "idx_title": "Olympus Ludo — Ludo Stratégique de Mythologie Grecque",
        "idx_desc": "Incarnez 16 Dieux de l'Olympe, triomphez des 12 Travaux hebdomadaires, collectionnez 624 Mascottes Divines uniques et combattez en PvP !",
        "idx_body": "Ludo Stratégique de Mythologie Grecque — 16 Dieux de l'Olympe, 12 Travaux hebdomadaires, 624 Mascottes Divines uniques et Arène PvP.",
        "cel_title": "Olympus Ludo — Les 12 Travaux Accomplis !",
        "cel_desc": "12 Mascottes Divines célèbrent une victoire légendaire au sommet de l'Olympe. Jouez à Olympus Ludo et relevez les 52 séries mythiques !",
        "cel_h1": "12 TRAVAUX ACCOMPLIS — OLYMPUS LUDO",
        "cel_game_lbl": "Jeu :",
        "cel_game_val": "Olympus Ludo — 12 Travaux",
        "cel_set_lbl": "Série :",
        "cel_set_def": "12 Travaux Mythiques",
        "cel_time_lbl": "Terminé le :",
        "mas_title": "Olympus Ludo — Mascotte Divine Unique Débloquée !",
        "mas_desc": "Collectionnez 624 Mascottes Mythiques uniques à travers 52 séries des 12 Travaux. Téléchargez Olympus Ludo dès maintenant !",
        "mas_h1": "MASCOTTE DIVINE UNIQUE — OLYMPUS LUDO",
        "mas_name_lbl": "Mascotte :",
        "mas_name_def": "Mascotte Divine de l'Olympe",
        "mas_desc_lbl": "Description :",
        "mas_set_lbl": "Série :",
        "mas_time_lbl": "Terminé le :",
        "get_on": "TÉLÉCHARGER SUR",
        "coming_on": "BIENTÔT SUR",
        "nav_labors": "12 Travaux",
        "nav_mascots": "Mascottes Divines",
        "nav_home": "Accueil",
        "nav_privacy": "Politique de confidentialité",
        "nav_terms": "Conditions d'utilisation",
        "lang_label": "Langue",
        "qr_android": "Scanner pour Android",
        "qr_ios": "Scanner pour iOS",
    },
    "de": {
        "badge": "Griechische Mythologie Ludo",
        "idx_title": "Olympus Ludo — Strategie-Ludo der Griechischen Mythologie",
        "idx_desc": "Führe 16 Götter des Olymp, meistere wöchentliche 12 Aufgaben, sammle 624 einzigartige Götter-Maskottchen und kämpfe in der Online-PvP-Arena!",
        "idx_body": "Strategie-Ludo der Griechischen Mythologie — 16 Götter des Olymp, 12 Aufgaben, 624 einzigartige Maskottchen und Online-PvP-Arena.",
        "cel_title": "Olympus Ludo — 12 Aufgaben Gemeistert!",
        "cel_desc": "12 göttliche Maskottchen feiern einen legendären Sieg auf dem Olymp. Spiele Olympus Ludo und meistere alle 52 mythischen Sets!",
        "cel_h1": "12 AUFGABEN GEMEISTERT — OLYMPUS LUDO",
        "cel_game_lbl": "Spiel:",
        "cel_game_val": "Olympus Ludo — 12 Aufgaben",
        "cel_set_lbl": "Aufgaben-Set:",
        "cel_set_def": "Mythische 12 Aufgaben",
        "cel_time_lbl": "Abgeschlossen am:",
        "mas_title": "Olympus Ludo — Einzigartiges Götter-Maskottchen Freigeschaltet!",
        "mas_desc": "Sammle 624 einzigartige mythische Maskottchen aus 52 Sets der 12 Aufgaben. Lade Olympus Ludo jetzt herunter!",
        "mas_h1": "EINZIGARTIGES MASKOTTCHEN — OLYMPUS LUDO",
        "mas_name_lbl": "Maskottchen:",
        "mas_name_def": "Götter-Maskottchen des Olymp",
        "mas_desc_lbl": "Beschreibung:",
        "mas_set_lbl": "Aufgaben-Set:",
        "mas_time_lbl": "Abgeschlossen am:",
        "get_on": "LADEN BEI",
        "coming_on": "BALD VERFÜGBAR",
        "nav_labors": "12 Aufgaben",
        "nav_mascots": "Maskottchen",
        "nav_home": "Startseite",
        "nav_privacy": "Datenschutzerklärung",
        "nav_terms": "Nutzungsbedingungen",
        "lang_label": "Sprache",
        "qr_android": "QR für Android",
        "qr_ios": "QR für iOS",
    },
    "pt": {
        "badge": "Ludo de Mitologia Grega",
        "idx_title": "Olympus Ludo — Ludo Estratégico de Mitologia Grega",
        "idx_desc": "Comande 16 Deuses do Olimpo, conquiste os 12 Trabalhos semanais, colecione 624 Mascotes Divinos únicos e lute na Arena PvP online!",
        "idx_body": "Ludo Estratégico de Mitologia Grega — 16 Deuses do Olimpo, 12 Trabalhos semanais, 624 Mascotes Divinos únicos e Arena PvP online.",
        "cel_title": "Olympus Ludo — 12 Trabalhos Conquistados!",
        "cel_desc": "12 Mascotes Divinos celebram uma vitória lendária no topo do Olimpo. Jogue Olympus Ludo e conquiste todos os 52 conjuntos míticos!",
        "cel_h1": "12 TRABALHOS CONQUISTADOS — OLYMPUS LUDO",
        "cel_game_lbl": "Jogo:",
        "cel_game_val": "Olympus Ludo — 12 Trabalhos",
        "cel_set_lbl": "Conjunto:",
        "cel_set_def": "12 Trabalhos Míticos",
        "cel_time_lbl": "Concluído em:",
        "mas_title": "Olympus Ludo — Mascote Divino Único Desbloqueado!",
        "mas_desc": "Colecione 624 Mascotes Míticos exclusivos em 52 conjuntos dos 12 Trabalhos. Baixe Olympus Ludo e desbloqueie o seu!",
        "mas_h1": "MASCOTE DIVINO ÚNICO — OLYMPUS LUDO",
        "mas_name_lbl": "Mascote:",
        "mas_name_def": "Mascote Divino do Olimpo",
        "mas_desc_lbl": "Descrição:",
        "mas_set_lbl": "Conjunto:",
        "mas_time_lbl": "Concluído em:",
        "get_on": "DISPONÍVEL NO",
        "coming_on": "EM BREVE NO",
        "nav_labors": "12 Trabalhos",
        "nav_mascots": "Mascotes Divinos",
        "nav_home": "Início",
        "nav_privacy": "Política de Privacidade",
        "nav_terms": "Termos de Uso",
        "lang_label": "Idioma",
        "qr_android": "Escaneie para Android",
        "qr_ios": "Escaneie para iOS",
    },
    "ru": {
        "badge": "Стратегическое Лудо по Мифам Греции",
        "idx_title": "Olympus Ludo — Стратегическое Лудо по Мифам Древней Греции",
        "idx_desc": "Управляйте 16 богами Олимпа, проходите еженедельные 12 подвигов, соберите 624 уникальных божественных питомца и сражайтесь в PvP-арене!",
        "idx_body": "Стратегическое Лудо по Мифам Древней Греции — 16 богов Олимпа, 12 подвигов, 624 уникальных питомца и онлайн PvP-арена.",
        "cel_title": "Olympus Ludo — 12 Подвигов Пройдены!",
        "cel_desc": "12 божественных питомцев празднуют великую победу на вершине Олимпа! Присоединяйтесь к Olympus Ludo и покорите все 52 набора подвигов!",
        "cel_h1": "12 ПОДВИГОВ ПРОЙДЕНЫ — OLYMPUS LUDO",
        "cel_game_lbl": "Игра:",
        "cel_game_val": "Olympus Ludo — 12 Подвигов",
        "cel_set_lbl": "Набор подвигов:",
        "cel_set_def": "Мифические 12 Подвигов",
        "cel_time_lbl": "Время завершения:",
        "mas_title": "Olympus Ludo — Открыт Уникальный Божественный Питомец!",
        "mas_desc": "Соберите 624 неповторимых мифических питомца в 52 наборах 12 подвигов. Скачайте Olympus Ludo и откройте своего!",
        "mas_h1": "УНИКАЛЬНЫЙ ПИТОМЕЦ — OLYMPUS LUDO",
        "mas_name_lbl": "Питомец:",
        "mas_name_def": "Божественный питомец Олимпа",
        "mas_desc_lbl": "Описание:",
        "mas_set_lbl": "Набор подвигов:",
        "mas_time_lbl": "Время завершения:",
        "get_on": "СКАЧАТЬ В",
        "coming_on": "СКОРО В",
        "nav_labors": "12 Подвигов",
        "nav_mascots": "Питомцы",
        "nav_home": "Главная",
        "nav_privacy": "Политика конфиденциальности",
        "nav_terms": "Условия использования",
        "lang_label": "Язык",
        "qr_android": "QR для Android",
        "qr_ios": "QR для iOS",
    },
    "id": {
        "badge": "Ludo Strategi Mitologi Yunani",
        "idx_title": "Olympus Ludo — Ludo Strategi Mitologi Yunani",
        "idx_desc": "Pimpin 16 Dewa Olympus, taklukkan 12 Tugas mingguan, koleksi 624 Maskot Dewa unik, dan bertarung di Arena PvP Online!",
        "idx_body": "Ludo Strategi Mitologi Yunani — 16 Dewa Olympus, 12 Tugas mingguan, 624 Maskot Dewa unik, dan Arena PvP Online.",
        "cel_title": "Olympus Ludo — 12 Tugas Ditaklukkan!",
        "cel_desc": "12 Maskot Dewa merayakan kemenangan legendaris di puncak Olympus. Mainkan Olympus Ludo dan taklukkan semua 52 set tugas mitos!",
        "cel_h1": "12 TUGAS DITAKLUKKAN — OLYMPUS LUDO",
        "cel_game_lbl": "Game:",
        "cel_game_val": "Olympus Ludo — 12 Tugas",
        "cel_set_lbl": "Set Tugas:",
        "cel_set_def": "12 Tugas Mitos",
        "cel_time_lbl": "Selesai pada:",
        "mas_title": "Olympus Ludo — Maskot Dewa Unik Terbuka!",
        "mas_desc": "Koleksi 624 Maskot Mitos unik dari 52 set 12 Tugas. Unduh Olympus Ludo dan buka maskot milikmu sekarang!",
        "mas_h1": "MASKOT DEWA UNIK — OLYMPUS LUDO",
        "mas_name_lbl": "Maskot:",
        "mas_name_def": "Maskot Dewa Olympus",
        "mas_desc_lbl": "Deskripsi:",
        "mas_set_lbl": "Set Tugas:",
        "mas_time_lbl": "Selesai pada:",
        "get_on": "UNDUH DI",
        "coming_on": "SEGERA DI",
        "nav_labors": "12 Tugas",
        "nav_mascots": "Maskot Dewa",
        "nav_home": "Beranda",
        "nav_privacy": "Kebijakan Privasi",
        "nav_terms": "Ketentuan Layanan",
        "lang_label": "Bahasa",
        "qr_android": "Pindai untuk Android",
        "qr_ios": "Pindai untuk iOS",
    },
    "th": {
        "badge": "ลูโด้กลยุทธ์เทพปกรณัมกรีก",
        "idx_title": "Olympus Ludo — ลูโด้กลยุทธ์เทพปกรณัมกรีก",
        "idx_desc": "บัญชาการ 16 เทพเจ้าแห่งโอลิมปัส พิชิต 12 ภารกิจประจำสัปดาห์ สะสม 624 สัตว์เทพเฉพาะตัว และประลองในอารีน่า PvP ออนไลน์!",
        "idx_body": "ลูโด้กลยุทธ์เทพปกรณัมกรีก — 16 เทพเจ้าแห่งโอลิมปัส 12 ภารกิจประจำสัปดาห์ 624 สัตว์เทพเฉพาะตัว และอารีน่า PvP ออนไลน์",
        "cel_title": "Olympus Ludo — พิชิต 12 ภารกิจสำเร็จแล้ว!",
        "cel_desc": "12 สัตว์เทพเฉลิมฉลองชัยชนะอันยิ่งใหญ่บนยอดเขาโอลิมปัส ร่วมเล่น Olympus Ludo และพิชิตครบทั้ง 52 ชุดภารกิจ!",
        "cel_h1": "พิชิต 12 ภารกิจสำเร็จ — OLYMPUS LUDO",
        "cel_game_lbl": "เกม:",
        "cel_game_val": "Olympus Ludo — 12 ภารกิจ",
        "cel_set_lbl": "ชุดภารกิจ:",
        "cel_set_def": "12 ภารกิจแห่งตำนาน",
        "cel_time_lbl": "เวลาที่สำเร็จ:",
        "mas_title": "Olympus Ludo — ปลดล็อกสัตว์เทพเฉพาะตัวแล้ว!",
        "mas_desc": "สะสม 624 สัตว์เทพไม่ซ้ำแบบผ่าน 52 ชุดของ 12 ภารกิจ ดาวน์โหลด Olympus Ludo และปลดล็อกสัตว์เทพของคุณเลย!",
        "mas_h1": "สัตว์เทพเฉพาะตัว — OLYMPUS LUDO",
        "mas_name_lbl": "สัตว์เทพ:",
        "mas_name_def": "สัตว์เทพแห่งโอลิมปัส",
        "mas_desc_lbl": "คำอธิบาย:",
        "mas_set_lbl": "ชุดภารกิจ:",
        "mas_time_lbl": "เวลาที่สำเร็จ:",
        "get_on": "ดาวน์โหลดบน",
        "coming_on": "เร็วๆ นี้บน",
        "nav_labors": "12 ภารกิจ",
        "nav_mascots": "สัตว์เทพ",
        "nav_home": "หน้าแรก",
        "nav_privacy": "นโยบายความเป็นส่วนตัว",
        "nav_terms": "ข้อกำหนดการใช้งาน",
        "lang_label": "ภาษา",
        "qr_android": "สแกนโหลด Android",
        "qr_ios": "สแกนโหลด iOS",
    },
    "it": {
        "badge": "Ludo di Mitologia Greca",
        "idx_title": "Olympus Ludo — Ludo Strategico di Mitologia Greca",
        "idx_desc": "Guida 16 Dei dell'Olimpo, conquista le 12 Fatiche settimanali, colleziona 624 Mascotte Divine uniche e combatti nell'Arena PvP online!",
        "idx_body": "Ludo Strategico di Mitologia Greca — 16 Dei dell'Olimpo, 12 Fatiche settimanali, 624 Mascotte Divine uniche e Arena PvP online.",
        "cel_title": "Olympus Ludo — 12 Fatiche Completate!",
        "cel_desc": "12 Mascotte Divine celebrano una vittoria leggendaria sulla vetta dell'Olimpo. Gioca a Olympus Ludo e completa tutti i 52 set mitici!",
        "cel_h1": "12 FATICHE COMPLETATE — OLYMPUS LUDO",
        "cel_game_lbl": "Gioco:",
        "cel_game_val": "Olympus Ludo — 12 Fatiche",
        "cel_set_lbl": "Set Fatiche:",
        "cel_set_def": "12 Fatiche Mitiche",
        "cel_time_lbl": "Completato il:",
        "mas_title": "Olympus Ludo — Mascotte Divina Unica Sbloccata!",
        "mas_desc": "Colleziona 624 Mascotte Mitiche irripetibili attraverso 52 set delle 12 Fatiche. Scarica Olympus Ludo e sblocca la tua!",
        "mas_h1": "MASCOTTE DIVINA UNICA — OLYMPUS LUDO",
        "mas_name_lbl": "Mascotte:",
        "mas_name_def": "Mascotte Divina dell'Olimpo",
        "mas_desc_lbl": "Descrizione:",
        "mas_set_lbl": "Set Fatiche:",
        "mas_time_lbl": "Completato il:",
        "get_on": "DISPONIBILE SU",
        "coming_on": "PRESTO SU",
        "nav_labors": "12 Fatiche",
        "nav_mascots": "Mascotte Divine",
        "nav_home": "Home",
        "nav_privacy": "Informativa sulla Privacy",
        "nav_terms": "Termini di Servizio",
        "lang_label": "Lingua",
        "qr_android": "Scansiona per Android",
        "qr_ios": "Scansiona per iOS",
    },
    "tr": {
        "badge": "Yunan Mitolojisi Strateji Ludo",
        "idx_title": "Olympus Ludo — Yunan Mitolojisi Strateji Ludo",
        "idx_desc": "16 Olimpos Tanrısına liderlik et, haftalık 12 Görevi fethet, 624 eşsiz İlahi Maskot topla ve Çevrimiçi PvP Arenasında savaş!",
        "idx_body": "Yunan Mitolojisi Strateji Ludo — 16 Olimpos Tanrısı, haftalık 12 Görev, 624 eşsiz İlahi Maskot ve Çevrimiçi PvP Arenası.",
        "cel_title": "Olympus Ludo — 12 Görev Tamamlandı!",
        "cel_desc": "12 İlahi Maskot, Olimpos zirvesinde destansı bir zaferi kutluyor! Olympus Ludo oyna ve 52 efsanevi görev setinin tamamını fethet!",
        "cel_h1": "12 GÖREV TAMAMLANDI — OLYMPUS LUDO",
        "cel_game_lbl": "Oyun:",
        "cel_game_val": "Olympus Ludo — 12 Görev",
        "cel_set_lbl": "Görev Seti:",
        "cel_set_def": "Efsanevi 12 Görev",
        "cel_time_lbl": "Tamamlanma Zamanı:",
        "mas_title": "Olympus Ludo — Eşsiz İlahi Maskot Açıldı!",
        "mas_desc": "12 Görevin 52 seti boyunca birbirinden farklı 624 Efsanevi Maskot topla. Olympus Ludo'yu hemen indir!",
        "mas_h1": "EŞSİZ İLAHİ MASKOT — OLYMPUS LUDO",
        "mas_name_lbl": "Maskot:",
        "mas_name_def": "Olimpos İlahi Maskotu",
        "mas_desc_lbl": "Açıklama:",
        "mas_set_lbl": "Görev Seti:",
        "mas_time_lbl": "Tamamlanma Zamanı:",
        "get_on": "İNDİR",
        "coming_on": "YAKINDA",
        "nav_labors": "12 Görev",
        "nav_mascots": "İlahi Maskotlar",
        "nav_home": "Ana Sayfa",
        "nav_privacy": "Gizlilik Politikası",
        "nav_terms": "Kullanım Koşulları",
        "lang_label": "Dil",
        "qr_android": "Android için Tara",
        "qr_ios": "iOS için Tara",
    },
}

# Full Privacy Policy & Terms of Service in all 15 languages
LEGAL_COPY = {
    "vi": {
        "priv_title": "Chính sách quyền riêng tư – Olympus Ludo",
        "priv_intro": f"Cập nhật lần cuối: <b>{LAST_UPDATED}</b>. Ứng dụng do <b>{PUBLISHER}</b> (\"chúng tôi\") phát hành. Liên hệ hỗ trợ: <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. Dữ liệu chúng tôi thu thập", [
                "<b>Thông tin đăng nhập:</b> khi bạn đăng nhập bằng Apple, Google hoặc Facebook, chúng tôi nhận mã định danh tài khoản, địa chỉ email (có thể là email ẩn của Apple), tên hiển thị và ảnh đại diện do nhà cung cấp đó chia sẻ. Chúng tôi không nhận mật khẩu của bạn.",
                "<b>Dữ liệu trò chơi:</b> hồ sơ người chơi, xếp hạng PvP, vàng Drachma, trang bị, thần đã mở khóa, tiến trình 12 Kỳ Công, linh vật, nhiệm vụ, danh sách bạn bè và lời mời, lịch sử trận đấu trực tuyến.",
                "<b>Thông tin thiết bị:</b> mã phiên đăng nhập, loại thiết bị và mã thông báo đẩy (push token) để gửi lời mời chơi và nhắc nhở khi bạn không mở ứng dụng.",
            ], "Chúng tôi <b>không</b> theo dõi bạn qua các ứng dụng/trang web của bên khác và <b>không</b> bán dữ liệu cá nhân."),
            ("2. Mục đích sử dụng", None, "Cung cấp tính năng trò chơi trực tuyến (đăng nhập, ghép trận, xếp hạng, bạn bè, thông báo lời mời), lưu và đồng bộ tiến trình giữa các thiết bị, bảo mật và chống gian lận."),
            ("3. Dịch vụ bên thứ ba", [
                "<b>Supabase</b> – lưu trữ tài khoản và đồng bộ dữ liệu trò chơi.",
                "<b>Apple, Google, Facebook</b> – xác thực đăng nhập.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – gửi thông báo đẩy.",
            ], None),
            ("4. Lưu trữ và xóa dữ liệu", None, "Dữ liệu được giữ trong thời gian tài khoản còn tồn tại. Bạn có thể <b>xóa vĩnh viễn tài khoản và toàn bộ dữ liệu</b> ngay trong ứng dụng: <code>Tài khoản → Xóa tài khoản vĩnh viễn</code>. Việc xóa có hiệu lực ngay lập tức và không thể khôi phục. Bạn cũng có thể yêu cầu xóa dữ liệu qua email liên hệ ở trên."),
            ("5. Quyền của bạn", None, "Bạn có quyền truy cập, chỉnh sửa, xuất và xóa dữ liệu cá nhân của mình. Gửi yêu cầu đến email liên hệ, chúng tôi sẽ phản hồi trong vòng 30 ngày."),
            ("6. Trẻ em", None, "Ứng dụng không hướng đến trẻ em dưới 13 tuổi và chúng tôi không cố ý thu thập dữ liệu của trẻ em dưới độ tuổi này."),
            ("7. Bảo mật", None, "Dữ liệu được truyền qua HTTPS và lưu trên hạ tầng có kiểm soát truy cập theo từng người dùng (Row Level Security)."),
            ("8. Thay đổi chính sách", None, "Khi có thay đổi quan trọng, chúng tôi sẽ cập nhật ngày ở đầu trang và thông báo trong ứng dụng."),
        ],
        "terms_title": "Điều khoản sử dụng – Olympus Ludo",
        "terms_intro": f"Cập nhật lần cuối: <b>{LAST_UPDATED}</b>. Bằng việc sử dụng Olympus Ludo, bạn đồng ý với các điều khoản dưới đây. Nhà phát hành: <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. Tài khoản", "Bạn đăng nhập bằng tài khoản Apple, Google hoặc Facebook. Bạn chịu trách nhiệm về hoạt động trên tài khoản của mình và phải cung cấp thông tin trung thực."),
            ("2. Hành vi bị cấm", "Gian lận, dùng phần mềm can thiệp, khai thác lỗi, quấy rối hoặc xúc phạm người chơi khác, giả mạo danh tính, hoặc làm gián đoạn dịch vụ. Chúng tôi có thể cảnh cáo, khóa tạm thời hoặc khóa vĩnh viễn tài khoản vi phạm."),
            ("3. Vật phẩm và tiền trong trò chơi", "Vàng Drachma, trang bị và linh vật là vật phẩm/tiền tệ ảo trong trò chơi, không có giá trị quy đổi thành tiền thật và không thể chuyển nhượng ngoài trò chơi. Chúng tôi có thể cân bằng lại thông số để duy trì tính công bằng."),
            ("4. Trận đấu trực tuyến", "Rời trận, đầu hàng hoặc mất kết nối có thể bị trừ vàng và điểm xếp hạng theo quy tắc hiển thị trong trò chơi."),
            ("5. Xóa tài khoản", "Bạn có thể xóa tài khoản bất cứ lúc nào trong <i>Tài khoản → Xóa tài khoản vĩnh viễn</i>. Dữ liệu bị xóa không thể khôi phục."),
            ("6. Giới hạn trách nhiệm", "Dịch vụ được cung cấp \"nguyên trạng\". Trong phạm vi pháp luật cho phép, chúng tôi không chịu trách nhiệm về gián đoạn dịch vụ hoặc mất dữ liệu ngoài ý muốn."),
            ("7. Liên hệ", f"Mọi thắc mắc xin gửi về <b>{CONTACT_EMAIL}</b>."),
        ],
    },
    "en": {
        "priv_title": "Privacy Policy – Olympus Ludo",
        "priv_intro": f"Last updated: <b>{LAST_UPDATED}</b>. Published by <b>{PUBLISHER}</b> (\"we\", \"us\"). Support contact: <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. Data We Collect", [
                "<b>Sign-in information:</b> when you sign in with Apple, Google, or Facebook, we receive your account identifier, email address (which may be an Apple private relay email), display name, and avatar provided by that service. We never receive your password.",
                "<b>Gameplay data:</b> player profile, PvP rankings, Drachma gold, equipment, unlocked gods, 12 Labors progress, mascots, quests, friend list and invitations, and online match history.",
                "<b>Device information:</b> session identifier, device type, and push notification token to deliver game invites and reminders when the app is closed.",
            ], "We do <b>not</b> track you across third-party apps or websites and we do <b>not</b> sell personal data."),
            ("2. How We Use Data", None, "To provide online gameplay features (sign-in, matchmaking, rankings, friends, invite notifications), save and sync progress across devices, ensure security, and prevent cheating."),
            ("3. Third-Party Services", [
                "<b>Supabase</b> – account storage and cloud game data synchronization.",
                "<b>Apple, Google, Facebook</b> – sign-in authentication.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – push notifications.",
            ], None),
            ("4. Data Retention & Deletion", None, "Data is retained while your account remains active. You may <b>permanently delete your account and all data</b> directly in the app: <code>Account → Delete Account Permanently</code>. Deletion takes effect immediately and cannot be undone. You may also request deletion via the contact email above."),
            ("5. Your Rights", None, "You have the right to access, correct, export, and delete your personal data. Contact us by email and we will respond within 30 days."),
            ("6. Children", None, "The app is not directed to children under 13 and we do not knowingly collect personal data from children under 13."),
            ("7. Security", None, "All data is transmitted over HTTPS and stored on infrastructure protected by per-user Row Level Security."),
            ("8. Policy Updates", None, "For material changes, we will update the date at the top of this page and notify players in-app."),
        ],
        "terms_title": "Terms of Service – Olympus Ludo",
        "terms_intro": f"Last updated: <b>{LAST_UPDATED}</b>. By using Olympus Ludo, you agree to the terms below. Publisher: <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. Account", "You sign in using Apple, Google, or Facebook. You are responsible for activity under your account and must provide accurate information."),
            ("2. Prohibited Conduct", "Cheating, using unauthorized modification software, exploiting bugs, harassing or insulting other players, impersonating others, or disrupting services is prohibited. Violating accounts may be warned, suspended, or permanently banned."),
            ("3. Virtual Currency & Items", "Drachma gold, equipment, and mascots are virtual in-game items with no real-world monetary value and cannot be transferred outside the game. We may adjust game balance to maintain fairness."),
            ("4. Online Matches", "Leaving a match, surrendering, or disconnecting may result in Drachma or ranking deductions according to the rules shown in-game."),
            ("5. Account Deletion", "You can delete your account anytime in <i>Account → Delete Account Permanently</i>. Deleted data cannot be recovered."),
            ("6. Limitation of Liability", "The service is provided \"as is\". To the fullest extent permitted by law, we are not liable for service interruptions or unintended data loss."),
            ("7. Contact", f"For any questions, please contact <b>{CONTACT_EMAIL}</b>."),
        ],
    },
    "zh-CN": {
        "priv_title": "隐私政策 – Olympus Ludo",
        "priv_intro": f"最后更新：<b>{LAST_UPDATED}</b>。本应用由 <b>{PUBLISHER}</b>（以下简称“我们”）发行。支持邮箱：<b>{CONTACT_EMAIL}</b>。",
        "priv_sections": [
            ("1. 我们收集的数据", [
                "<b>登录信息：</b>当您使用 Apple、Google 或 Facebook 登录时，我们会接收由该服务商提供的账号标识符、电子邮箱（可能为 Apple 隐藏邮箱）、昵称和头像。我们不会获取您的密码。",
                "<b>游戏数据：</b>玩家资料、PvP 排名、德拉克马金币、装备、已解锁神明、十二试炼进度、神兽、任务、好友列表与邀请、在线对战记录。",
                "<b>设备信息：</b>登录会话标识、设备类型以及用于发送游戏邀请和提醒的推送令牌（push token）。",
            ], "我们<b>不会</b>跨第三方应用或网站追踪您，也<b>不会</b>出售您的个人数据。"),
            ("2. 使用目的", None, "用于提供在线游戏功能（登录、匹配、排行榜、好友、邀请通知）、跨设备保存和同步进度、保障安全与防作弊。"),
            ("3. 第三方服务", [
                "<b>Supabase</b> – 账号存储与游戏云同步。",
                "<b>Apple、Google、Facebook</b> – 登录身份验证。",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – 推送通知服务。",
            ], None),
            ("4. 数据保留与删除", None, "数据将在您的账号存续期间保留。您可以直接在应用内<b>永久删除账号及全部数据</b>：<code>账号 → 永久删除账号</code>。删除立即生效且无法恢复。您也可以通过上述联系邮箱申请删除数据。"),
            ("5. 您的权利", None, "您有权访问、更正、导出和删除个人数据。请发送邮件至联系邮箱，我们将在 30 天内回复。"),
            ("6. 儿童隐私", None, "本应用不面向 13 岁以下儿童，我们不会有意收集 13 岁以下儿童的个人数据。"),
            ("7. 数据安全", None, "所有数据均通过 HTTPS 加密传输，并存储于启用按用户行级安全控制（Row Level Security）的基础设施上。"),
            ("8. 政策变更", None, "如有重大变更，我们将更新页面顶部的日期并在应用内通知您。"),
        ],
        "terms_title": "服务条款 – Olympus Ludo",
        "terms_intro": f"最后更新：<b>{LAST_UPDATED}</b>。使用 Olympus Ludo 即表示您同意以下条款。发行商：<b>{PUBLISHER}</b>。",
        "terms_sections": [
            ("1. 账号", "您可通过 Apple、Google 或 Facebook 账号登录。您须对账号下的所有行为负责并提供真实信息。"),
            ("2. 禁止行为", "禁止作弊、使用外挂或修改软件、利用漏洞、骚扰或辱骂其他玩家、冒充他人或破坏服务。违规账号可能面临警告、临时封禁或永久封禁。"),
            ("3. 虚拟货币与道具", "德拉克马金币、装备和神兽均为游戏内虚拟物品，无现实货币价值，且不可在游戏外转让。我们有权调整数值以维持公平性。"),
            ("4. 在线对战", "中途退出、投降或断线可能按照游戏内显示的规则扣除金币与排位积分。"),
            ("5. 删除账号", "您可以随时在 <i>账号 → 永久删除账号</i> 中删除账号。删除后的数据无法恢复。"),
            ("6. 责任限制", "本服务按“现状”提供。在法律允许的最大范围内，我们不对服务中断或意外数据丢失承担责任。"),
            ("7. 联系我们", f"如有任何疑问，请联系 <b>{CONTACT_EMAIL}</b>。"),
        ],
    },
    "zh-TW": {
        "priv_title": "隱私權政策 – Olympus Ludo",
        "priv_intro": f"最後更新：<b>{LAST_UPDATED}</b>。本應用程式由 <b>{PUBLISHER}</b>（以下稱「我們」）發行。客服信箱：<b>{CONTACT_EMAIL}</b>。",
        "priv_sections": [
            ("1. 我們收集的資料", [
                "<b>登入資訊：</b>當您使用 Apple、Google 或 Facebook 登入時，我們會接收該服務商提供的帳號識別碼、電子郵件（可能為 Apple 隱藏郵件）、顯示名稱與頭像。我們不會取得您的密碼。",
                "<b>遊戲資料：</b>玩家檔案、PvP 排名、德拉克馬金幣、裝備、已解鎖神明、十二試煉進度、神獸、任務、好友清單與邀請、線上對戰紀錄。",
                "<b>裝置資訊：</b>登入工作階段識別碼、裝置類型及用於傳送對戰邀請與提醒的推播權杖（push token）。",
            ], "我們<b>不會</b>跨第三方應用程式或網站追蹤您，也<b>不會</b>販售個人資料。"),
            ("2. 使用目的", None, "提供線上遊戲功能（登入、配對、排行榜、好友、邀請通知）、跨裝置保存與同步進度、維護安全與防止作弊。"),
            ("3. 第三方服務", [
                "<b>Supabase</b> – 帳號儲存與遊戲雲端同步。",
                "<b>Apple、Google、Facebook</b> – 登入身分驗證。",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – 推播通知服務。",
            ], None),
            ("4. 資料保存與刪除", None, "資料將於您的帳號存續期間保存。您可直接在應用程式內<b>永久刪除帳號及所有資料</b>：<code>帳號 → 永久刪除帳號</code>。刪除立即生效且無法復原。您亦可透過上述信箱申請刪除。"),
            ("5. 您的權利", None, "您有權存取、更正、匯出及刪除個人資料。請寄信至客服信箱，我們將於 30 天內回覆。"),
            ("6. 兒童隱私", None, "本應用程式不面向 13 歲以下兒童，我們不會刻意收集 13 歲以下兒童的個人資料。"),
            ("7. 資料安全", None, "所有資料皆透過 HTTPS 傳輸，並儲存於具備使用者層級存取控制（Row Level Security）的基礎架構上。"),
            ("8. 政策更新", None, "若有重大變更，我們將更新頁首日期並於應用程式內通知。"),
        ],
        "terms_title": "服務條款 – Olympus Ludo",
        "terms_intro": f"最後更新：<b>{LAST_UPDATED}</b>。使用 Olympus Ludo 即表示您同意下列條款。發行商：<b>{PUBLISHER}</b>。",
        "terms_sections": [
            ("1. 帳號", "您可使用 Apple、Google 或 Facebook 帳號登入。您須對帳號下的活動負責並提供真實資訊。"),
            ("2. 禁止行為", "禁止作弊、使用外掛或修改軟體、濫用漏洞、騷擾或侮辱其他玩家、冒充他人或干擾服務。違規帳號可能受到警告、暫停或永久停權。"),
            ("3. 虛擬貨幣與道具", "德拉克馬金幣、裝備與神獸為遊戲內虛擬物品，無現實金錢價值且不得於遊戲外轉讓。我們可能調整遊戲平衡以維持公平。"),
            ("4. 線上對戰", "中途離開、投降或斷線可能依遊戲內規則扣除金幣與排名積分。"),
            ("5. 刪除帳號", "您可隨時於 <i>帳號 → 永久刪除帳號</i> 刪除帳號。刪除後的資料無法復原。"),
            ("6. 責任限制", "本服務依「現狀」提供。在法律允許的最大範圍內，我們不對服務中斷或意外資料遺失負責。"),
            ("7. 聯絡我們", f"如有任何問題，請聯絡 <b>{CONTACT_EMAIL}</b>。"),
        ],
    },
    "ja": {
        "priv_title": "プライバシーポリシー – Olympus Ludo",
        "priv_intro": f"最終更新日：<b>{LAST_UPDATED}</b>。本アプリは <b>{PUBLISHER}</b>（以下「当社」）が提供します。お問い合わせ：<b>{CONTACT_EMAIL}</b>。",
        "priv_sections": [
            ("1. 収集するデータ", [
                "<b>ログイン情報：</b>Apple、Google、またはFacebookでサインインすると、アカウントID、メールアドレス（Appleの非公開メールを含む）、表示名、アバターを受け取ります。パスワードは取得しません。",
                "<b>ゲームデータ：</b>プレイヤープロフィール、PvPランク、ドラクマ金貨、装備、解放済みの神々、12の試練の進行状況、マスコット、クエスト、フレンド一覧と招待、オンライン対戦履歴。",
                "<b>端末情報：</b>セッションID、端末タイプ、アプリ終了時に招待やリマインダーを届けるためのプッシュ通知トークン。",
            ], "当社は他社アプリやウェブサイトを横断してユーザーを追跡することはなく、個人データを販売することもありません。"),
            ("2. 利用目的", None, "オンライン機能（ログイン、マッチング、ランキング、フレンド、招待通知）の提供、端末間のデータ同期、セキュリティ維持および不正防止のために利用します。"),
            ("3. 第三者サービス", [
                "<b>Supabase</b> – アカウント管理とゲームデータのクラウド同期。",
                "<b>Apple、Google、Facebook</b> – サインイン認証。",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – プッシュ通知配信。",
            ], None),
            ("4. データの保管と削除", None, "データはアカウントが存続する間保管されます。アプリ内の <code>アカウント → アカウントを完全に削除</code> から<b>アカウントと全データを即座に完全削除</b>できます（復元不可）。メールでの削除依頼も可能です。"),
            ("5. ユーザーの権利", None, "個人データの閲覧・訂正・エクスポート・削除を請求する権利があります。お問い合わせ先へご連絡いただければ30日以内に回答します。"),
            ("6. 児童のプライバシー", None, "本アプリは13歳未満の児童を対象としておらず、意図的に13歳未満の個人データを収集しません。"),
            ("7. セキュリティ", None, "データはすべてHTTPSで暗号化通信され、ユーザー単位のアクセス制御（Row Level Security）を備えた基盤に保管されます。"),
            ("8. ポリシーの変更", None, "重要な変更がある場合はページ上部の更新日を改定し、アプリ内でお知らせします。"),
        ],
        "terms_title": "利用規約 – Olympus Ludo",
        "terms_intro": f"最終更新日：<b>{LAST_UPDATED}</b>。Olympus Ludo を利用することで、以下の規約に同意したものとみなされます。提供元：<b>{PUBLISHER}</b>。",
        "terms_sections": [
            ("1. アカウント", "Apple、Google、またはFacebookアカウントでログインします。アカウント上のすべての活動に責任を持ち、正確な情報を提供してください。"),
            ("2. 禁止事項", "チート、不正ツール使用、バグ悪用、他プレイヤーへの嫌がらせや誹謗中傷、なりすまし、サービス妨害は禁止されています。違反した場合、警告・一時停止・永久停止を行うことがあります。"),
            ("3. 仮想通貨・アイテム", "ドラクマ金貨、装備、マスコットはゲーム内仮想アイテムであり、現金価値はなくゲーム外への譲渡もできません。公平性維持のためバランス調整を行う場合があります。"),
            ("4. オンライン対戦", "途中退出、降参、通信切断により、ゲーム内ルールに基づき金貨やランクポイントが減少する場合があります。"),
            ("5. アカウント削除", "<i>アカウント → アカウントを完全に削除</i> からいつでも削除できます。削除後のデータは復元できません。"),
            ("6. 免責事項", "本サービスは「現状有姿」で提供されます。法令で許容される範囲で、サービス中断や予期せぬデータ消失について責任を負いません。"),
            ("7. お問い合わせ", f"ご質問は <b>{CONTACT_EMAIL}</b> までご連絡ください。"),
        ],
    },
    "ko": {
        "priv_title": "개인정보처리방침 – Olympus Ludo",
        "priv_intro": f"최종 업데이트: <b>{LAST_UPDATED}</b>. 본 앱은 <b>{PUBLISHER}</b>(이하 \"당사\")에서 제공합니다. 문의: <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. 수집하는 데이터", [
                "<b>로그인 정보:</b> Apple, Google 또는 Facebook으로 로그인할 때 해당 제공업체가 공유하는 계정 식별자, 이메일 주소(Apple 비공개 이메일 포함), 표시 이름 및 프로필 이미지를 수신합니다. 비밀번호는 수집하지 않습니다.",
                "<b>게임 데이터:</b> 플레이어 프로필, PvP 랭킹, 드라크마 골드, 장비, 잠금 해제한 신, 12가지 과업 진행 상황, 마스코트, 퀘스트, 친구 목록 및 초대, 온라인 매치 기록.",
                "<b>기기 정보:</b> 세션 식별자, 기기 유형 및 앱이 닫혀 있을 때 초대와 알림을 보내기 위한 푸시 토큰.",
            ], "당사는 타사 앱이나 웹사이트에서 사용자를 추적하지 않으며 개인 데이터를 판매하지 않습니다."),
            ("2. 이용 목적", None, "온라인 게임 기능(로그인, 매칭, 랭킹, 친구, 초대 알림) 제공, 기기 간 진행 상황 저장 및 동기화, 보안 유지 및 부정행위 방지."),
            ("3. 제3자 서비스", [
                "<b>Supabase</b> – 계정 저장 및 게임 데이터 클라우드 동기화.",
                "<b>Apple, Google, Facebook</b> – 로그인 인증.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – 푸시 알림 전송.",
            ], None),
            ("4. 데이터 보관 및 삭제", None, "데이터는 계정이 유지되는 동안 보관됩니다. 앱 내 <code>계정 → 계정 영구 삭제</code>에서 <b>계정과 모든 데이터를 즉시 영구 삭제</b>할 수 있으며 복구할 수 없습니다. 위 이메일을 통해서도 삭제를 요청할 수 있습니다."),
            ("5. 사용자의 권리", None, "개인 데이터에 대한 열람, 수정, 내보내기 및 삭제를 요청할 권리가 있습니다. 이메일로 문의하시면 30일 이내에 답변드립니다."),
            ("6. 아동 보호", None, "본 앱은 만 13세 미만 아동을 대상으로 하지 않으며, 만 13세 미만 아동의 개인정보를 고의로 수집하지 않습니다."),
            ("7. 보안", None, "모든 데이터는 HTTPS로 암호화 전송되며 사용자별 접근 제어(Row Level Security)가 적용된 인프라에 안전하게 저장됩니다."),
            ("8. 방침 변경", None, "중요한 변경 사항이 있는 경우 상단 날짜를 업데이트하고 앱 내에서 안내합니다."),
        ],
        "terms_title": "이용약관 – Olympus Ludo",
        "terms_intro": f"최종 업데이트: <b>{LAST_UPDATED}</b>. Olympus Ludo를 이용하면 아래 약관에 동의하는 것으로 간주됩니다. 제공사: <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. 계정", "Apple, Google 또는 Facebook 계정으로 로그인합니다. 계정의 모든 활동에 대한 책임은 본인에게 있으며 정확한 정보를 제공해야 합니다."),
            ("2. 금지 행위", "부정행위, 불법 프로그램 사용, 버그 악용, 다른 플레이어 괴롭힘 또는 모욕, 사칭, 서비스 방해는 금지됩니다. 위반 시 경고, 일시 정지 또는 영구 정지될 수 있습니다."),
            ("3. 가상 재화 및 아이템", "드라크마 골드, 장비 및 마스코트는 게임 내 가상 아이템으로 현금 가치가 없으며 게임 외부로 양도할 수 없습니다. 공정성을 위해 밸런스가 조정될 수 있습니다."),
            ("4. 온라인 매치", "경기 이탈, 항복 또는 연결 끊김 시 게임 내 규칙에 따라 골드 및 랭킹 점수가 차감될 수 있습니다."),
            ("5. 계정 삭제", "언제든지 <i>계정 → 계정 영구 삭제</i>에서 계정을 삭제할 수 있습니다. 삭제된 데이터는 복구할 수 없습니다."),
            ("6. 책임의 한계", "서비스는 \"있는 그대로\" 제공됩니다. 법령이 허용하는 범위 내에서 서비스 중단이나 의도치 않은 데이터 손실에 대해 책임지지 않습니다."),
            ("7. 문의", f"문의 사항은 <b>{CONTACT_EMAIL}</b>로 보내주세요."),
        ],
    },
    "es": {
        "priv_title": "Política de Privacidad – Olympus Ludo",
        "priv_intro": f"Última actualización: <b>{LAST_UPDATED}</b>. Publicado por <b>{PUBLISHER}</b> (\"nosotros\"). Contacto: <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. Datos que recopilamos", [
                "<b>Información de inicio de sesión:</b> al iniciar sesión con Apple, Google o Facebook, recibimos el identificador de cuenta, correo electrónico (incluido el correo privado de Apple), nombre visible y avatar. Nunca recibimos tu contraseña.",
                "<b>Datos del juego:</b> perfil, clasificación PvP, oro Dracma, equipo, dioses desbloqueados, progreso de los 12 Trabajos, mascotas, misiones, lista de amigos, invitaciones e historial de partidas online.",
                "<b>Información del dispositivo:</b> identificador de sesión, tipo de dispositivo y token de notificaciones push para enviar invitaciones y recordatorios.",
            ], "<b>No</b> te rastreamos en aplicaciones ni sitios de terceros y <b>no</b> vendemos datos personales."),
            ("2. Finalidad del uso", None, "Proporcionar funciones online (inicio de sesión, emparejamiento, clasificación, amigos, notificaciones), guardar y sincronizar tu progreso entre dispositivos, mantener la seguridad y prevenir trampas."),
            ("3. Servicios de terceros", [
                "<b>Supabase</b> – almacenamiento de cuentas y sincronización en la nube.",
                "<b>Apple, Google, Facebook</b> – autenticación de acceso.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – notificaciones push.",
            ], None),
            ("4. Conservación y eliminación de datos", None, "Los datos se conservan mientras tu cuenta esté activa. Puedes <b>eliminar permanentemente tu cuenta y todos tus datos</b> en la app: <code>Cuenta → Eliminar cuenta permanentemente</code>. La eliminación es inmediata e irreversible. También puedes solicitarla por correo."),
            ("5. Tus derechos", None, "Tienes derecho a acceder, rectificar, exportar y eliminar tus datos personales. Responderemos en un plazo máximo de 30 días."),
            ("6. Menores", None, "La aplicación no está dirigida a menores de 13 años y no recopilamos intencionadamente datos de menores de esa edad."),
            ("7. Seguridad", None, "Los datos se transmiten mediante HTTPS y se almacenan con control de acceso por usuario (Row Level Security)."),
            ("8. Cambios en la política", None, "Cuando haya cambios importantes, actualizaremos la fecha superior y notificaremos en la aplicación."),
        ],
        "terms_title": "Términos de Servicio – Olympus Ludo",
        "terms_intro": f"Última actualización: <b>{LAST_UPDATED}</b>. Al usar Olympus Ludo aceptas los siguientes términos. Editor: <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. Cuenta", "Inicias sesión con Apple, Google o Facebook. Eres responsable de toda actividad en tu cuenta y debes proporcionar información veraz."),
            ("2. Conductas prohibidas", "Hacer trampas, usar software no autorizado, explotar errores, acosar o insultar a otros jugadores, suplantar identidades o interrumpir el servicio. Las cuentas infractoras podrán ser advertidas, suspendidas o bloqueadas permanentemente."),
            ("3. Moneda y artículos virtuales", "El oro Dracma, el equipo y las mascotas son bienes virtuales sin valor monetario real y no transferibles fuera del juego. Podemos ajustar el equilibrio para mantener la equidad."),
            ("4. Partidas en línea", "Abandonar una partida, rendirse o desconectarse puede conllevar pérdida de oro o puntos de clasificación según las reglas del juego."),
            ("5. Eliminación de cuenta", "Puedes eliminar tu cuenta en cualquier momento desde <i>Cuenta → Eliminar cuenta permanentemente</i>. Los datos eliminados no se pueden recuperar."),
            ("6. Limitación de responsabilidad", "El servicio se ofrece \"tal cual\". En la medida permitida por la ley, no somos responsables por interrupciones o pérdidas involuntarias de datos."),
            ("7. Contacto", f"Para consultas, escríbenos a <b>{CONTACT_EMAIL}</b>."),
        ],
    },
    "fr": {
        "priv_title": "Politique de confidentialité – Olympus Ludo",
        "priv_intro": f"Dernière mise à jour : <b>{LAST_UPDATED}</b>. Édité par <b>{PUBLISHER}</b> (\"nous\"). Contact : <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. Données collectées", [
                "<b>Informations de connexion :</b> lorsque vous vous connectez via Apple, Google ou Facebook, nous recevons l'identifiant du compte, l'adresse e-mail (y compris l'adresse masquée Apple), le nom affiché et l'avatar. Nous ne recevons jamais votre mot de passe.",
                "<b>Données de jeu :</b> profil, classement PvP, pièces Drachma, équipement, dieux débloqués, progression des 12 Travaux, mascottes, quêtes, liste d'amis, invitations et historique des matchs en ligne.",
                "<b>Informations sur l'appareil :</b> identifiant de session, type d'appareil et jeton de notification push pour envoyer les invitations et rappels.",
            ], "Nous ne vous suivons <b>pas</b> sur des applications ou sites tiers et nous ne vendons <b>pas</b> vos données personnelles."),
            ("2. Finalités d'utilisation", None, "Fournir les fonctionnalités en ligne (connexion, matchmaking, classements, amis, notifications), sauvegarder et synchroniser votre progression entre appareils, assurer la sécurité et prévenir la triche."),
            ("3. Services tiers", [
                "<b>Supabase</b> – stockage du compte et synchronisation cloud.",
                "<b>Apple, Google, Facebook</b> – authentification.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – notifications push.",
            ], None),
            ("4. Conservation et suppression des données", None, "Vos données sont conservées tant que votre compte existe. Vous pouvez <b>supprimer définitivement votre compte et toutes vos données</b> dans l'app : <code>Compte → Supprimer définitivement le compte</code>. L'action est immédiate et irréversible. Vous pouvez aussi nous écrire par e-mail."),
            ("5. Vos droits", None, "Vous disposez d'un droit d'accès, de rectification, d'exportation et de suppression de vos données. Nous répondons sous 30 jours."),
            ("6. Enfants", None, "L'application ne s'adresse pas aux enfants de moins de 13 ans et nous ne collectons pas sciemment leurs données."),
            ("7. Sécurité", None, "Les données transitent en HTTPS et sont stockées sur une infrastructure dotée de contrôles d'accès par utilisateur (Row Level Security)."),
            ("8. Modifications", None, "En cas de changement important, nous mettrons à jour la date ci-dessus et vous informerons dans l'application."),
        ],
        "terms_title": "Conditions d'utilisation – Olympus Ludo",
        "terms_intro": f"Dernière mise à jour : <b>{LAST_UPDATED}</b>. En utilisant Olympus Ludo, vous acceptez les conditions ci-dessous. Éditeur : <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. Compte", "Vous vous connectez via Apple, Google ou Facebook. Vous êtes responsable de l'activité sur votre compte."),
            ("2. Comportements interdits", "Triche, logiciels non autorisés, exploitation de bugs, harcèlement, usurpation d'identité ou perturbation du service. Tout manquement peut entraîner un avertissement ou un bannissement."),
            ("3. Monnaie et objets virtuels", "Les pièces Drachma, équipements et mascottes sont des biens virtuels sans valeur monétaire réelle et non transférables hors du jeu. Nous pouvons ajuster l'équilibrage."),
            ("4. Matchs en ligne", "Quitter un match, abandonner ou perdre la connexion peut entraîner une perte d'or ou de points de classement selon les règles du jeu."),
            ("5. Suppression du compte", "Vous pouvez supprimer votre compte à tout moment via <i>Compte → Supprimer définitivement le compte</i>. Les données supprimées sont irrécupérables."),
            ("6. Limitation de responsabilité", "Le service est fourni « en l'état ». Dans la limite autorisée par la loi, nous déclinons toute responsabilité en cas d'interruption ou de perte involontaire de données."),
            ("7. Contact", f"Pour toute question : <b>{CONTACT_EMAIL}</b>."),
        ],
    },
    "de": {
        "priv_title": "Datenschutzerklärung – Olympus Ludo",
        "priv_intro": f"Zuletzt aktualisiert: <b>{LAST_UPDATED}</b>. Herausgeber: <b>{PUBLISHER}</b> (\"wir\"). Kontakt: <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. Welche Daten wir erheben", [
                "<b>Anmeldedaten:</b> Bei der Anmeldung über Apple, Google oder Facebook erhalten wir Konto-ID, E-Mail-Adresse (ggf. Apple Private Relay), Anzeigenamen und Avatar. Wir erhalten niemals Ihr Passwort.",
                "<b>Spieldaten:</b> Spielerprofil, PvP-Rangliste, Drachma-Gold, Ausrüstung, freigeschaltete Götter, Fortschritt der 12 Aufgaben, Maskottchen, Quests, Freundesliste, Einladungen und Online-Spielverlauf.",
                "<b>Gerätedaten:</b> Sitzungs-ID, Gerätetyp und Push-Token für Spieleinladungen und Erinnerungen.",
            ], "Wir verfolgen Sie <b>nicht</b> über Apps oder Websites Dritter hinweg und verkaufen <b>keine</b> personenbezogenen Daten."),
            ("2. Verwendungszweck", None, "Bereitstellung von Online-Funktionen (Anmeldung, Matchmaking, Ranglisten, Freunde, Benachrichtigungen), geräteübergreifende Synchronisierung, Sicherheit und Betrugsprävention."),
            ("3. Drittanbieterdienste", [
                "<b>Supabase</b> – Kontospeicherung und Cloud-Synchronisierung.",
                "<b>Apple, Google, Facebook</b> – Anmeldung und Authentifizierung.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – Push-Benachrichtigungen.",
            ], None),
            ("4. Speicherung und Löschung", None, "Daten werden gespeichert, solange Ihr Konto besteht. Sie können Ihr Konto und alle Daten direkt in der App dauerhaft löschen: <code>Konto → Konto dauerhaft löschen</code>. Die Löschung wirkt sofort und ist unwiderruflich. Alternativ können Sie uns per E-Mail kontaktieren."),
            ("5. Ihre Rechte", None, "Sie haben das Recht auf Auskunft, Berichtigung, Export und Löschung Ihrer personenbezogenen Daten. Wir antworten innerhalb von 30 Tagen."),
            ("6. Kinder", None, "Die App richtet sich nicht an Kinder unter 13 Jahren und wir erheben nicht wissentlich deren Daten."),
            ("7. Sicherheit", None, "Alle Daten werden über HTTPS übertragen und mit benutzerbezogener Zugriffskontrolle (Row Level Security) gespeichert."),
            ("8. Änderungen", None, "Bei wesentlichen Änderungen aktualisieren wir das Datum oben und informieren in der App."),
        ],
        "terms_title": "Nutzungsbedingungen – Olympus Ludo",
        "terms_intro": f"Zuletzt aktualisiert: <b>{LAST_UPDATED}</b>. Mit der Nutzung von Olympus Ludo akzeptieren Sie die folgenden Bedingungen. Herausgeber: <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. Konto", "Die Anmeldung erfolgt über Apple, Google oder Facebook. Sie sind für alle Aktivitäten Ihres Kontos verantwortlich."),
            ("2. Verbotenes Verhalten", "Cheaten, Manipulationssoftware, Ausnutzen von Fehlern, Belästigung, Identitätsmissbrauch oder Störung des Dienstes sind untersagt und können zur Verwarnung oder dauerhaften Sperrung führen."),
            ("3. Virtuelle Währung & Gegenstände", "Drachma-Gold, Ausrüstung und Maskottchen sind virtuelle Spielgegenstände ohne realen Geldwert und nicht außerhalb des Spiels übertragbar. Balancing-Anpassungen bleiben vorbehalten."),
            ("4. Online-Partien", "Verlassen, Aufgeben oder Verbindungsabbruch können gemäß Spielregeln zu Gold- oder Rangpunktabzügen führen."),
            ("5. Kontolöschung", "Sie können Ihr Konto jederzeit unter <i>Konto → Konto dauerhaft löschen</i> entfernen. Gelöschte Daten können nicht wiederhergestellt werden."),
            ("6. Haftungsbeschränkung", "Der Dienst wird „wie besehen“ bereitgestellt. Soweit gesetzlich zulässig, haften wir nicht für Unterbrechungen oder unbeabsichtigten Datenverlust."),
            ("7. Kontakt", f"Bei Fragen schreiben Sie an <b>{CONTACT_EMAIL}</b>."),
        ],
    },
    "pt": {
        "priv_title": "Política de Privacidade – Olympus Ludo",
        "priv_intro": f"Última atualização: <b>{LAST_UPDATED}</b>. Publicado por <b>{PUBLISHER}</b> (\"nós\"). Contato: <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. Dados que coletamos", [
                "<b>Informações de login:</b> ao entrar com Apple, Google ou Facebook, recebemos identificador da conta, e-mail (incluindo e-mail oculto da Apple), nome de exibição e avatar. Nunca recebemos sua senha.",
                "<b>Dados de jogo:</b> perfil, ranking PvP, ouro Dracma, equipamentos, deuses desbloqueados, progresso dos 12 Trabalhos, mascotes, missões, lista de amigos, convites e histórico de partidas online.",
                "<b>Informações do dispositivo:</b> ID de sessão, tipo de dispositivo e token push para enviar convites e lembretes.",
            ], "<b>Não</b> rastreamos você em aplicativos ou sites de terceiros e <b>não</b> vendemos dados pessoais."),
            ("2. Finalidade de uso", None, "Fornecer recursos online (login, pareamento, rankings, amigos, notificações), salvar e sincronizar progresso entre dispositivos, segurança e prevenção contra trapaças."),
            ("3. Serviços de terceiros", [
                "<b>Supabase</b> – armazenamento de conta e sincronização na nuvem.",
                "<b>Apple, Google, Facebook</b> – autenticação de login.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – notificações push.",
            ], None),
            ("4. Retenção e exclusão de dados", None, "Os dados são mantidos enquanto sua conta existir. Você pode <b>excluir permanentemente sua conta e todos os dados</b> no app: <code>Conta → Excluir conta permanentemente</code>. A exclusão é imediata e irreversível. Também é possível solicitar por e-mail."),
            ("5. Seus direitos", None, "Você tem o direito de acessar, corrigir, exportar e excluir seus dados pessoais. Responderemos em até 30 dias."),
            ("6. Crianças", None, "O app não se destina a crianças menores de 13 anos e não coletamos intencionalmente dados dessa faixa etária."),
            ("7. Segurança", None, "Os dados são transmitidos via HTTPS e armazenados com controle de acesso por usuário (Row Level Security)."),
            ("8. Alterações na política", None, "Em caso de alterações relevantes, atualizaremos a data no topo e notificaremos no aplicativo."),
        ],
        "terms_title": "Termos de Uso – Olympus Ludo",
        "terms_intro": f"Última atualização: <b>{LAST_UPDATED}</b>. Ao usar o Olympus Ludo, você concorda com os termos abaixo. Publicador: <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. Conta", "Você entra usando Apple, Google ou Facebook e é responsável pelas atividades realizadas em sua conta."),
            ("2. Condutas proibidas", "Trapaças, softwares não autorizados, exploração de bugs, assédio, falsidade ideológica ou interrupção do serviço são proibidos e podem gerar advertência ou banimento permanente."),
            ("3. Moeda e itens virtuais", "Ouro Dracma, equipamentos e mascotes são itens virtuais sem valor monetário real e intransferíveis fora do jogo. Podemos ajustar o balanceamento para manter a justiça."),
            ("4. Partidas online", "Sair, desistir ou desconectar pode resultar em perda de ouro e pontos de ranking conforme as regras exibidas no jogo."),
            ("5. Exclusão de conta", "Você pode excluir sua conta a qualquer momento em <i>Conta → Excluir conta permanentemente</i>. Dados excluídos não podem ser recuperados."),
            ("6. Limitação de responsabilidade", "O serviço é fornecido \"como está\". Na extensão permitida por lei, não nos responsabilizamos por interrupções ou perda acidental de dados."),
            ("7. Contato", f"Dúvidas: <b>{CONTACT_EMAIL}</b>."),
        ],
    },
    "ru": {
        "priv_title": "Политика конфиденциальности – Olympus Ludo",
        "priv_intro": f"Последнее обновление: <b>{LAST_UPDATED}</b>. Издатель: <b>{PUBLISHER}</b> («мы»). Контакт: <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. Какие данные мы собираем", [
                "<b>Данные входа:</b> при входе через Apple, Google или Facebook мы получаем идентификатор аккаунта, email (включая скрытый email Apple), отображаемое имя и аватар. Мы никогда не получаем ваш пароль.",
                "<b>Игровые данные:</b> профиль игрока, рейтинг PvP, золото Драхмы, снаряжение, открытые боги, прогресс 12 подвигов, питомцы, задания, список друзей, приглашения и история онлайн-матчей.",
                "<b>Данные устройства:</b> идентификатор сессии, тип устройства и push-токен для отправки приглашений и напоминаний.",
            ], "Мы <b>не</b> отслеживаем вас в сторонних приложениях и на сайтах и <b>не</b> продаем персональные данные."),
            ("2. Цели использования", None, "Предоставление онлайн-функций (вход, подбор матчей, рейтинги, друзья, уведомления), сохранение и синхронизация прогресса, безопасность и защита от мошенничества."),
            ("3. Сторонние сервисы", [
                "<b>Supabase</b> – хранение аккаунта и облачная синхронизация.",
                "<b>Apple, Google, Facebook</b> – аутентификация входа.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – push-уведомления.",
            ], None),
            ("4. Хранение и удаление данных", None, "Данные хранятся, пока существует ваш аккаунт. Вы можете <b>навсегда удалить аккаунт и все данные</b> прямо в приложении: <code>Аккаунт → Удалить аккаунт навсегда</code>. Удаление необратимо. Вы также можете отправить запрос на email выше."),
            ("5. Ваши права", None, "Вы имеете право на доступ, исправление, экспорт и удаление персональных данных. Мы ответим в течение 30 дней."),
            ("6. Дети", None, "Приложение не предназначено для детей младше 13 лет, и мы намеренно не собираем данные детей этого возраста."),
            ("7. Безопасность", None, "Данные передаются по HTTPS и хранятся в инфраструктуре с контролем доступа на уровне пользователя (Row Level Security)."),
            ("8. Изменения политики", None, "При существенных изменениях мы обновим дату вверху страницы и уведомим вас в приложении."),
        ],
        "terms_title": "Условия использования – Olympus Ludo",
        "terms_intro": f"Последнее обновление: <b>{LAST_UPDATED}</b>. Используя Olympus Ludo, вы соглашаетесь с условиями ниже. Издатель: <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. Аккаунт", "Вы входите с помощью Apple, Google или Facebook и несете ответственность за все действия в своем аккаунте."),
            ("2. Запрещенные действия", "Читы, стороннее ПО вмешательства, использование багов, оскорбления, выдача себя за другое лицо и нарушение работы сервиса запрещены и могут привести к блокировке."),
            ("3. Виртуальная валюта и предметы", "Золото Драхмы, снаряжение и питомцы являются виртуальными предметами без реальной денежной стоимости и не передаются вне игры. Мы вправе корректировать баланс."),
            ("4. Онлайн-матчи", "Выход из матча, сдача или разрыв соединения могут повлечь списание золота и рейтинговых очков по правилам игры."),
            ("5. Удаление аккаунта", "Вы можете удалить аккаунт в любое время в разделе <i>Аккаунт → Удалить аккаунт навсегда</i>. Восстановление невозможно."),
            ("6. Ограничение ответственности", "Сервис предоставляется «как есть». В пределах, разрешенных законом, мы не несем ответственности за перебои или случайную потерю данных."),
            ("7. Контакты", f"По всем вопросам пишите на <b>{CONTACT_EMAIL}</b>."),
        ],
    },
    "id": {
        "priv_title": "Kebijakan Privasi – Olympus Ludo",
        "priv_intro": f"Terakhir diperbarui: <b>{LAST_UPDATED}</b>. Diterbitkan oleh <b>{PUBLISHER}</b> (\"kami\"). Kontak dukungan: <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. Data yang Kami Kumpulkan", [
                "<b>Informasi masuk:</b> saat Anda masuk dengan Apple, Google, atau Facebook, kami menerima ID akun, alamat email (termasuk email privat Apple), nama tampilan, dan avatar. Kami tidak pernah menerima kata sandi Anda.",
                "<b>Data permainan:</b> profil pemain, peringkat PvP, emas Drachma, perlengkapan, dewa yang terbuka, progres 12 Tugas, maskot, misi, daftar teman, undangan, dan riwayat pertandingan online.",
                "<b>Informasi perangkat:</b> ID sesi, jenis perangkat, dan token notifikasi push untuk mengirim undangan dan pengingat saat aplikasi ditutup.",
            ], "Kami <b>tidak</b> melacak Anda di aplikasi atau situs pihak ketiga dan <b>tidak</b> menjual data pribadi."),
            ("2. Tujuan Penggunaan", None, "Menyediakan fitur online (masuk, matchmaking, peringkat, teman, notifikasi undangan), menyimpan dan menyinkronkan progres antar perangkat, keamanan, dan pencegahan kecurangan."),
            ("3. Layanan Pihak Ketiga", [
                "<b>Supabase</b> – penyimpanan akun dan sinkronisasi data cloud.",
                "<b>Apple, Google, Facebook</b> – autentikasi masuk.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – notifikasi push.",
            ], None),
            ("4. Penyimpanan & Penghapusan Data", None, "Data disimpan selama akun aktif. Anda dapat <b>menghapus akun dan seluruh data secara permanen</b> langsung di aplikasi: <code>Akun → Hapus Akun Permanen</code>. Penghapusan berlaku segera dan tidak dapat dibatalkan. Anda juga dapat meminta penghapusan via email di atas."),
            ("5. Hak Anda", None, "Anda berhak mengakses, memperbaiki, mengekspor, dan menghapus data pribadi Anda. Kami akan merespons dalam 30 hari."),
            ("6. Anak-Anak", None, "Aplikasi ini tidak ditujukan untuk anak di bawah 13 tahun dan kami tidak dengan sengaja mengumpulkan data mereka."),
            ("7. Keamanan", None, "Data dikirim melalui HTTPS dan disimpan dengan kontrol akses per pengguna (Row Level Security)."),
            ("8. Perubahan Kebijakan", None, "Untuk perubahan penting, kami akan memperbarui tanggal di bagian atas dan memberi tahu di dalam aplikasi."),
        ],
        "terms_title": "Ketentuan Layanan – Olympus Ludo",
        "terms_intro": f"Terakhir diperbarui: <b>{LAST_UPDATED}</b>. Dengan menggunakan Olympus Ludo, Anda menyetujui ketentuan di bawah ini. Penerbit: <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. Akun", "Anda masuk menggunakan Apple, Google, atau Facebook dan bertanggung jawab atas seluruh aktivitas di akun Anda."),
            ("2. Perilaku Terlarang", "Curang, menggunakan perangkat lunak ilegal, mengeksploitasi bug, melecehkan pemain lain, meniru identitas, atau mengganggu layanan dilarang dan dapat berakibat peringatan atau pemblokiran permanen."),
            ("3. Mata Uang & Item Virtual", "Emas Drachma, perlengkapan, dan maskot adalah item virtual tanpa nilai uang nyata dan tidak dapat dipindahtangankan di luar game. Kami dapat menyeimbangkan ulang angka demi keadilan."),
            ("4. Pertandingan Online", "Keluar dari pertandingan, menyerah, atau terputus dapat mengurangi emas dan poin peringkat sesuai aturan di dalam game."),
            ("5. Penghapusan Akun", "Anda dapat menghapus akun kapan saja di <i>Akun → Hapus Akun Permanen</i>. Data yang dihapus tidak dapat dipulihkan."),
            ("6. Batasan Tanggung Jawab", "Layanan disediakan \"sebagaimana adanya\". Sejauh diizinkan hukum, kami tidak bertanggung jawab atas gangguan layanan atau kehilangan data yang tidak disengaja."),
            ("7. Kontak", f"Untuk pertanyaan apa pun, hubungi <b>{CONTACT_EMAIL}</b>."),
        ],
    },
    "th": {
        "priv_title": "นโยบายความเป็นส่วนตัว – Olympus Ludo",
        "priv_intro": f"อัปเดตล่าสุด: <b>{LAST_UPDATED}</b> เผยแพร่โดย <b>{PUBLISHER}</b> (\"เรา\") ติดต่อฝ่ายสนับสนุน: <b>{CONTACT_EMAIL}</b>",
        "priv_sections": [
            ("1. ข้อมูลที่เราเก็บรวบรวม", [
                "<b>ข้อมูลการเข้าสู่ระบบ:</b> เมื่อคุณเข้าสู่ระบบด้วย Apple, Google หรือ Facebook เราจะได้รับรหัสบัญชี อีเมล (รวมถึงอีเมลซ่อนของ Apple) ชื่อที่แสดง และรูปโปรไฟล์ เราจะไม่ได้รับรหัสผ่านของคุณ",
                "<b>ข้อมูลการเล่นเกม:</b> โปรไฟล์ผู้เล่น อันดับ PvP เหรียญทอง Drachma อุปกรณ์ เทพเจ้าที่ปลดล็อก ความคืบหน้า 12 ภารกิจ สัตว์เทพ ภารกิจ รายชื่อเพื่อน คำเชิญ และประวัติการแข่งออนไลน์",
                "<b>ข้อมูลอุปกรณ์:</b> รหัสเซสชัน ประเภทอุปกรณ์ และโทเค็นการแจ้งเตือนแบบพุชสำหรับส่งคำเชิญและข้อความเตือน",
            ], "เรา<b>ไม่</b>ติดตามคุณข้ามแอปหรือเว็บไซต์ของบุคคลอื่น และ<b>ไม่</b>ขายข้อมูลส่วนบุคคล"),
            ("2. วัตถุประสงค์การใช้งาน", None, "เพื่อให้บริการฟีเจอร์ออนไลน์ (เข้าสู่ระบบ จับคู่ จัดอันดับ เพื่อน การแจ้งเตือน) บันทึกและซิงค์ความคืบหน้าระหว่างอุปกรณ์ รักษาความปลอดภัย และป้องกันการโกง"),
            ("3. บริการของบุคคลที่สาม", [
                "<b>Supabase</b> – จัดเก็บบัญชีและซิงค์ข้อมูลเกมบนคลาวด์",
                "<b>Apple, Google, Facebook</b> – ยืนยันตัวตนการเข้าสู่ระบบ",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – ส่งการแจ้งเตือนแบบพุช",
            ], None),
            ("4. การจัดเก็บและลบข้อมูล", None, "ข้อมูลจะถูกเก็บไว้ตราบเท่าที่บัญชีของคุณยังคงอยู่ คุณสามารถ<b>ลบบัญชีและข้อมูลทั้งหมดอย่างถาวร</b>ได้ในแอป: <code>บัญชี → ลบบัญชีอย่างถาวร</code> ซึ่งจะมีผลทันทีและไม่สามารถกู้คืนได้ หรือส่งคำขอผ่านอีเมลด้านบน"),
            ("5. สิทธิ์ของคุณ", None, "คุณมีสิทธิ์เข้าถึง แก้ไข ส่งออก และลบข้อมูลส่วนบุคคลของคุณ เราจะตอบกลับภายใน 30 วัน"),
            ("6. เด็ก", None, "แอปนี้ไม่ได้มุ่งเน้นสำหรับเด็กอายุต่ำกว่า 13 ปี และเราไม่เจตนาเก็บข้อมูลของเด็กอายุต่ำกว่า 13 ปี"),
            ("7. ความปลอดภัย", None, "ข้อมูลทั้งหมดถูกส่งผ่าน HTTPS และจัดเก็บบนโครงสร้างพื้นฐานที่มีการควบคุมสิทธิ์ระดับผู้ใช้ (Row Level Security)"),
            ("8. การเปลี่ยนแปลงนโยบาย", None, "หากมีการเปลี่ยนแปลงสำคัญ เราจะอัปเดตวันที่ด้านบนและแจ้งเตือนภายในแอป"),
        ],
        "terms_title": "ข้อกำหนดการใช้งาน – Olympus Ludo",
        "terms_intro": f"อัปเดตล่าสุด: <b>{LAST_UPDATED}</b> การใช้งาน Olympus Ludo ถือว่าคุณยอมรับข้อกำหนดด้านล่าง ผู้เผยแพร่: <b>{PUBLISHER}</b>",
        "terms_sections": [
            ("1. บัญชีผู้ใช้", "คุณเข้าสู่ระบบด้วย Apple, Google หรือ Facebook และรับผิดชอบต่อกิจกรรมทั้งหมดภายใต้บัญชีของคุณ"),
            ("2. พฤติกรรมต้องห้าม", "ห้ามโกง ใช้ซอฟต์แวร์ดัดแปลง ใช้ประโยชน์จากบั๊ก คุกคามหรือดูหมิ่นผู้เล่นอื่น แอบอ้างตัวตน หรือรบกวนระบบ บัญชีที่ฝ่าฝืนอาจถูกเตือน ระงับชั่วคราว หรือแบนถาวร"),
            ("3. สกุลเงินและไอเทมเสมือน", "เหรียญทอง Drachma อุปกรณ์ และสัตว์เทพเป็นไอเทมเสมือนในเกม ไม่มีมูลค่าเป็นเงินจริง และไม่สามารถโอนภายนอกเกมได้ เราอาจปรับสมดุลเพื่อความยุติธรรม"),
            ("4. การแข่งขันออนไลน์", "การออกจากเกม ยอมแพ้ หรือขาดการเชื่อมต่ออาจทำให้เสียเหรียญทองและคะแนนอันดับตามกฎในเกม"),
            ("5. การลบบัญชี", "คุณสามารถลบบัญชีได้ทุกเมื่อที่ <i>บัญชี → ลบบัญชีอย่างถาวร</i> ข้อมูลที่ลบแล้วไม่สามารถกู้คืนได้"),
            ("6. ข้อจำกัดความรับผิดชอบ", "บริการนี้จัดให้ \"ตามสภาพที่เป็นอยู่\" ภายใต้ขอบเขตที่กฎหมายอนุญาต เราไม่รับผิดชอบต่อการหยุดชะงักของบริการหรือการสูญหายของข้อมูลโดยไม่ตั้งใจ"),
            ("7. ติดต่อเรา", f"หากมีคำถามใดๆ โปรดติดต่อ <b>{CONTACT_EMAIL}</b>"),
        ],
    },
    "it": {
        "priv_title": "Informativa sulla Privacy – Olympus Ludo",
        "priv_intro": f"Ultimo aggiornamento: <b>{LAST_UPDATED}</b>. Pubblicato da <b>{PUBLISHER}</b> (\"noi\"). Contatto: <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. Dati raccolti", [
                "<b>Dati di accesso:</b> accedendo con Apple, Google o Facebook riceviamo l'ID account, l'indirizzo email (anche email privata Apple), il nome visualizzato e l'avatar. Non riceviamo mai la tua password.",
                "<b>Dati di gioco:</b> profilo, classifica PvP, oro Dracma, equipaggiamento, dei sbloccati, progressi delle 12 Fatiche, mascotte, missioni, lista amici, inviti e cronologia partite online.",
                "<b>Dati del dispositivo:</b> ID sessione, tipo di dispositivo e token push per inviare inviti e promemoria.",
            ], "<b>Non</b> ti tracciamo su app o siti di terze parti e <b>non</b> vendiamo dati personali."),
            ("2. Finalità d'uso", None, "Fornire funzioni online (accesso, matchmaking, classifiche, amici, notifiche), salvare e sincronizzare i progressi tra dispositivi, sicurezza e prevenzione delle frodi."),
            ("3. Servizi di terze parti", [
                "<b>Supabase</b> – archiviazione account e sincronizzazione cloud.",
                "<b>Apple, Google, Facebook</b> – autenticazione.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – notifiche push.",
            ], None),
            ("4. Conservazione ed eliminazione", None, "I dati restano archiviati finché l'account è attivo. Puoi <b>eliminare definitivamente account e dati</b> nell'app: <code>Account → Elimina account definitivamente</code>. L'azione è immediata e irreversibile. Puoi anche richiederla via email."),
            ("5. I tuoi diritti", None, "Hai diritto di accedere, rettificare, esportare ed eliminare i tuoi dati personali. Risponderemo entro 30 giorni."),
            ("6. Minori", None, "L'app non è destinata a minori di 13 anni e non raccogliamo intenzionalmente i loro dati."),
            ("7. Sicurezza", None, "Tutti i dati sono trasmessi via HTTPS e archiviati con controllo degli accessi per utente (Row Level Security)."),
            ("8. Aggiornamenti", None, "In caso di modifiche sostanziali aggiorneremo la data in alto e invieremo una notifica in-app."),
        ],
        "terms_title": "Termini di Servizio – Olympus Ludo",
        "terms_intro": f"Ultimo aggiornamento: <b>{LAST_UPDATED}</b>. Utilizzando Olympus Ludo accetti i termini seguenti. Editore: <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. Account", "Accedi tramite Apple, Google o Facebook e sei responsabile delle attività svolte sul tuo account."),
            ("2. Condotte vietate", "Barare, usare software non autorizzati, sfruttare bug, molestare altri giocatori, spacciarsi per altri o disturbare il servizio comporta avvertimenti o ban permanente."),
            ("3. Valuta e oggetti virtuali", "Oro Dracma, equipaggiamenti e mascotte sono beni virtuali privi di valore monetario reale e non trasferibili fuori dal gioco. Possiamo modificare il bilanciamento."),
            ("4. Partite online", "Abbandonare, arrendersi o disconnettersi può comportare la perdita di oro e punti classifica secondo le regole di gioco."),
            ("5. Eliminazione dell'account", "Puoi eliminare l'account in qualsiasi momento in <i>Account → Elimina account definitivamente</i>. I dati eliminati non sono recuperabili."),
            ("6. Limitazione di responsabilità", "Il servizio è fornito \"così com'è\". Nei limiti di legge, non rispondiamo di interruzioni o perdite accidentali di dati."),
            ("7. Contatti", f"Per domande scrivi a <b>{CONTACT_EMAIL}</b>."),
        ],
    },
    "tr": {
        "priv_title": "Gizlilik Politikası – Olympus Ludo",
        "priv_intro": f"Son güncelleme: <b>{LAST_UPDATED}</b>. Yayıncı: <b>{PUBLISHER}</b> (\"biz\"). Destek: <b>{CONTACT_EMAIL}</b>.",
        "priv_sections": [
            ("1. Topladığımız Veriler", [
                "<b>Giriş bilgileri:</b> Apple, Google veya Facebook ile giriş yaptığınızda hesap kimliği, e-posta adresi (Apple gizli e-posta dahil), görünen ad ve avatar bilgilerini alırız. Şifrenizi asla almayız.",
                "<b>Oyun verileri:</b> oyuncu profili, PvP sıralaması, Drahmi altını, ekipmanlar, açılan tanrılar, 12 Görev ilerlemesi, maskotlar, görevler, arkadaş listesi, davetler ve çevrimiçi maç geçmişi.",
                "<b>Cihaz bilgileri:</b> oturum kimliği, cihaz türü ve davet/hatırlatma bildirimleri için push belirteci.",
            ], "Üçüncü taraf uygulama veya web sitelerinde sizi <b>izlemiyoruz</b> ve kişisel verilerinizi <b>satmıyoruz</b>."),
            ("2. Kullanım Amacı", None, "Çevrimiçi özellikleri (giriş, eşleştirme, sıralama, arkadaşlar, bildirimler) sunmak, ilerlemeyi cihazlar arasında senkronize etmek, güvenliği sağlamak ve hileyi önlemek."),
            ("3. Üçüncü Taraf Hizmetler", [
                "<b>Supabase</b> – hesap depolama ve bulut veri senkronizasyonu.",
                "<b>Apple, Google, Facebook</b> – giriş kimlik doğrulaması.",
                "<b>Firebase Cloud Messaging / Apple Push Notification service</b> – anlık bildirimler.",
            ], None),
            ("4. Veri Saklama ve Silme", None, "Veriler hesabınız aktif olduğu sürece saklanır. Hesabınızı ve tüm verilerinizi doğrudan uygulama içinden <b>kalıcı olarak silebilirsiniz</b>: <code>Hesap → Hesabı Kalıcı Olarak Sil</code>. İşlem anında uygulanır ve geri alınamaz. Yukarıdaki e-postadan da talep edebilirsiniz."),
            ("5. Haklarınız", None, "Kişisel verilerinize erişme, düzeltme, dışa aktarma ve silme hakkına sahipsiniz. 30 gün içinde yanıt veriyoruz."),
            ("6. Çocuklar", None, "Uygulama 13 yaşından küçük çocuklara yönelik değildir ve bu yaş grubundan bilerek veri toplamayız."),
            ("7. Güvenlik", None, "Tüm veriler HTTPS üzerinden iletilir ve kullanıcı bazlı erişim kontrolü (Row Level Security) ile saklanır."),
            ("8. Politika Değişiklikleri", None, "Önemli değişikliklerde sayfanın üstündeki tarih güncellenir ve uygulama içinde bildirim yapılır."),
        ],
        "terms_title": "Kullanım Koşulları – Olympus Ludo",
        "terms_intro": f"Son güncelleme: <b>{LAST_UPDATED}</b>. Olympus Ludo'yu kullanarak aşağıdaki koşulları kabul etmiş olursunuz. Yayıncı: <b>{PUBLISHER}</b>.",
        "terms_sections": [
            ("1. Hesap", "Apple, Google veya Facebook ile giriş yaparsınız ve hesabınızdaki tüm etkinliklerden sorumlusunuz."),
            ("2. Yasak Davranışlar", "Hile, yetkisiz yazılım kullanımı, hata istismarı, diğer oyuncuları taciz etme, kimliğe bürünme veya hizmeti aksatma yasaktır ve uyarı veya kalıcı yasaklamaya yol açabilir."),
            ("3. Sanal Para ve Eşyalar", "Drahmi altını, ekipman ve maskotlar gerçek parasal değeri olmayan sanal oyun içi öğelerdir ve oyun dışına aktarılamaz. Adalet için dengeleme yapılabilir."),
            ("4. Çevrimiçi Maçlar", "Maçtan ayrılma, teslim olma veya bağlantı kopması oyun kurallarına göre altın ve sıralama puanı kaybına yol açabilir."),
            ("5. Hesap Silme", "Hesabınızı istediğiniz zaman <i>Hesap → Hesabı Kalıcı Olarak Sil</i> üzerinden silebilirsiniz. Silinen veriler geri getirilemez."),
            ("6. Sorumluluk Sınırı", "Hizmet \"olduğu gibi\" sunulur. Yasaların izin verdiği ölçüde hizmet kesintileri veya istem dışı veri kayıplarından sorumlu değiliz."),
            ("7. İletişim", f"Sorularınız için: <b>{CONTACT_EMAIL}</b>."),
        ],
    },
}

GOOGLE_SVG = (
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
    '<path d="M3.6 2.2c-.4.4-.6 1-.6 1.8v16c0 .8.2 1.4.6 1.8l.1.1 9-9v-.2l-9-9-.1.1zm12 13.7-3-3v-.2l3-3 .1.1 3.5 2c1 .6 1 1.5 0 2.1l-3.5 2-.1 0zm-1.1 1.1-3.1-3.1-7.8 7.8c.5.5 1.3.5 2.2 0l8.7-4.7zm0-10L5.8 2.3c-.9-.5-1.7-.5-2.2 0l7.8 7.8 3.1-3.1z"/>'
    "</svg>"
)
APPLE_SVG = (
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
    '<path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.97 6.33c.64-.78 1.08-1.86.96-2.94-.93.04-2.06.62-2.72 1.4-.58.68-1.1 1.79-.96 2.84 1.04.08 2.09-.52 2.72-1.3"/>'
    "</svg>"
)


QR_CSS = """    .qr-row { display:flex; gap:18px; justify-content:center; flex-wrap:wrap; margin:18px 0 20px; }
    .qr-card { display:flex; flex-direction:column; align-items:center; width:215px; padding:14px 14px 12px; border-radius:16px; background:rgba(255,255,255,0.05); border:1px solid rgba(255,255,255,0.16); text-decoration:none; color:#eef5ff; transition:transform 0.15s ease,border-color 0.15s ease; }
    .qr-card:hover { transform:translateY(-2px); border-color:rgba(255,224,112,0.65); }
    .qr-box { width:146px; height:146px; padding:6px; border-radius:12px; background:#ffffff; box-shadow:0 6px 18px rgba(0,0,0,0.35); margin-bottom:10px; }
    .qr-box img { width:100%; height:100%; display:block; }
    .qr-title { display:inline-flex; align-items:center; gap:6px; font-size:14px; font-weight:800; color:#ffe070; }
    .qr-title svg { width:16px; height:16px; }
    .qr-card.qr-ios .qr-title { color:#ffffff; }
    .qr-sub { font-size:12px; color:#b4c7e4; margin-top:3px; }"""


def build_qr_row(lang, root_rel):
    """Android QR on the LEFT, iOS QR on the RIGHT."""
    c = SITE_COPY[lang]
    return (
        '<div class="qr-row">'
        f'<a id="qrPlay" class="qr-card qr-android" href="{PLAY_URL}">'
        f'<div class="qr-box"><img src="{root_rel}assets/qr-android.svg" alt="Android Google Play QR" width="134" height="134" /></div>'
        f'<span class="qr-title">{GOOGLE_SVG}<span>Android</span></span>'
        f'<span class="qr-sub">{html.escape(c["qr_android"])}</span>'
        '</a>'
        f'<a id="qrApple" class="qr-card qr-ios" href="{IOS_URL}">'
        f'<div class="qr-box"><img src="{root_rel}assets/qr-ios.svg" alt="iOS App Store QR" width="134" height="134" /></div>'
        f'<span class="qr-title">{APPLE_SVG}<span>iOS</span></span>'
        f'<span class="qr-sub">{html.escape(c["qr_ios"])}</span>'
        '</a>'
        '</div>'
    )


def build_fb_app_meta():
    return f'\n  <meta property="fb:app_id" content="{html.escape(FB_APP_ID)}" />' if FB_APP_ID else ""


def build_lang_select(current_code, root_rel, page_rel):
    """Build a compact language dropdown that switches to the exact same page in another language."""
    opts = []
    for code, _, label in LANGS:
        sel = " selected" if code == current_code else ""
        target = f"{root_rel}{code}/{page_rel}"
        opts.append(f'<option value="{target}"{sel}>{html.escape(label)}</option>')
    lbl = html.escape(SITE_COPY[current_code]["lang_label"])
    return (
        f'<div class="lang-bar">'
        f'<label for="langSel">{lbl}:</label>'
        f'<select id="langSel" onchange="if(this.value)location.href=this.value+location.search">'
        + "".join(opts)
        + "</select></div>"
    )


def build_hreflang_links(page_rel=""):
    lines = [f'  <link rel="alternate" hreflang="x-default" href="{BASE_URL}/{page_rel}" />']
    for code, _, _ in LANGS:
        lines.append(f'  <link rel="alternate" hreflang="{code}" href="{BASE_URL}/{code}/{page_rel}" />')
    return "\n".join(lines)


def format_full_description_html(full_desc):
    blocks = [b.strip() for b in full_desc.strip().split("\n\n") if b.strip()]
    intro_parts = []
    feature_cards = []
    outro_parts = []
    seen_feature = False

    for block in blocks:
        lines = [ln.strip() for ln in block.split("\n") if ln.strip()]
        if len(lines) >= 2 and any(ln.startswith("•") for ln in lines[1:]):
            seen_feature = True
            heading = html.escape(lines[0])
            bullets = "".join(
                f"<li>{html.escape(ln.lstrip('•').strip())}</li>"
                for ln in lines[1:]
            )
            feature_cards.append(f'<div class="feat-card"><h3>{heading}</h3><ul>{bullets}</ul></div>')
        else:
            p_html = f'<p class="desc-p">{"<br/>".join(html.escape(ln) for ln in lines)}</p>'
            if seen_feature:
                outro_parts.append(p_html)
            else:
                intro_parts.append(p_html)

    grid_html = f'<div class="feat-grid">{"".join(feature_cards)}</div>' if feature_cards else ""
    return "".join(intro_parts) + grid_html + "".join(outro_parts)


def format_whats_new_html(whats_new):
    lines = [ln.strip() for ln in whats_new.strip().split("\n") if ln.strip()]
    bullets = [ln.lstrip("•").strip() for ln in lines if ln.startswith("•")]
    if bullets:
        return "<ul class='news-list'>" + "".join(f"<li>{html.escape(b)}</li>" for b in bullets) + "</ul>"
    return f"<p class='desc-p'>{html.escape(whats_new)}</p>"


def render_index(lang, locale, is_root=False):
    c = SITE_COPY[lang]
    m = STORE_METADATA[lang]
    promo_lbl, desc_lbl, news_lbl, kw_lbl, sup_lbl, del_lbl = MARKETING_LABELS[lang]
    root_rel = "./" if is_root else "../"
    page_url = f"{BASE_URL}/" if is_root else f"{BASE_URL}/{lang}/"
    img_url = f"{BASE_URL}/assets/og-banner.png"
    lang_bar = build_lang_select(lang, root_rel, "index.html")
    nav_prefix = "./"
    page_title = f"{m['title']} — {m['ios_subtitle']}"
    promo_text = m["promo_text"]
    keywords_str = m["keywords"]
    kw_list = [k.strip() for k in keywords_str.split(",") if k.strip()]
    kw_pills = "".join(f'<span class="kw-tag">#{html.escape(k)}</span>' for k in kw_list)
    desc_html = format_full_description_html(m["full_desc"])
    news_html = format_whats_new_html(m["whats_new"])
    ld_json = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "VideoGame",
            "name": m["title"],
            "alternateName": "Olympus Ludo",
            "description": m["full_desc"],
            "keywords": keywords_str,
            "inLanguage": lang,
            "applicationCategory": "Game",
            "genre": ["Board Game", "Strategy"],
            "operatingSystem": ["iOS", "Android"],
            "image": img_url,
            "url": page_url,
            "author": {"@type": "Organization", "name": PUBLISHER},
            "offers": {
                "@type": "Offer",
                "price": "0",
                "priceCurrency": "USD",
                "availability": "https://schema.org/InStock",
            },
            "sameAs": [PLAY_URL, IOS_URL],
        },
        ensure_ascii=False,
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(page_title)}</title>
  <meta name="description" content="{html.escape(promo_text)}" />
  <meta name="keywords" content="{html.escape(keywords_str)}" />
  <meta name="apple-itunes-app" content="app-id={IOS_APP_ID}" />

  <meta property="og:type" content="website" />{build_fb_app_meta()}
  <meta property="og:site_name" content="Olympus Ludo" />
  <meta property="og:locale" content="{locale}" />
  <meta property="og:url" content="{page_url}" />
  <meta property="og:title" content="{html.escape(page_title)}" />
  <meta property="og:description" content="{html.escape(promo_text)}" />
  <meta property="og:image" content="{img_url}" />
  <meta property="og:image:secure_url" content="{img_url}" />
  <meta property="og:image:type" content="image/png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="{html.escape(page_title)}" />

  <meta property="al:ios:app_store_id" content="{IOS_APP_ID}" />
  <meta property="al:ios:app_name" content="Olympus Ludo" />
  <meta property="al:android:package" content="{ANDROID_PACKAGE}" />
  <meta property="al:android:app_name" content="Olympus Ludo" />

  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{html.escape(page_title)}" />
  <meta name="twitter:description" content="{html.escape(promo_text)}" />
  <meta name="twitter:image" content="{img_url}" />

  <link rel="canonical" href="{page_url}" />
{build_hreflang_links("")}
  <script type="application/ld+json">{ld_json}</script>
  <script src="{root_rel}store-config.js"></script>

  <style>
    :root {{ --bg-top:#0c172b; --bg-bot:#070d19; --card:rgba(16,28,48,0.94); --gold:#ffe070; --cyan:#57c8ff; --text:#eef5ff; --muted:#b8cce8; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; min-height:100vh; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; background:radial-gradient(circle at 50% 0%,#1d355d 0%,var(--bg-top) 40%,var(--bg-bot) 100%); color:var(--text); display:flex; align-items:flex-start; justify-content:center; padding:24px 16px 44px; }}
    .card {{ width:100%; max-width:860px; background:var(--card); border:2px solid rgba(255,224,112,0.52); border-radius:24px; overflow:hidden; box-shadow:0 24px 64px rgba(0,0,0,0.58); }}
    .lang-bar {{ display:flex; justify-content:flex-end; align-items:center; gap:8px; padding:10px 20px; background:rgba(7,13,25,0.78); border-bottom:1px solid rgba(255,224,112,0.2); font-size:13px; color:#b8cbe6; }}
    .lang-bar select {{ background:#15243e; color:#fff; border:1px solid rgba(255,224,112,0.45); border-radius:8px; padding:5px 10px; font-size:13px; cursor:pointer; }}
    .banner {{ width:100%; display:block; aspect-ratio:1200/630; object-fit:cover; border-bottom:1px solid rgba(255,224,112,0.35); }}
    .body {{ padding:28px 28px 26px; text-align:center; }}
    .badge {{ display:inline-block; padding:6px 14px; border-radius:999px; font-size:12px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:var(--cyan); background:rgba(87,200,255,0.12); border:1px solid rgba(87,200,255,0.4); margin-bottom:12px; }}
    h1 {{ margin:0 0 8px; font-size:32px; color:var(--gold); letter-spacing:0.02em; }}
    .short-sub {{ margin:0 auto 18px; max-width:680px; line-height:1.55; color:#dce9ff; font-size:16px; font-weight:500; }}
    .promo-box {{ margin:0 auto 22px; max-width:740px; padding:14px 18px; border-radius:16px; background:linear-gradient(135deg,rgba(255,224,112,0.13) 0%,rgba(87,200,255,0.1) 100%); border:1px solid rgba(255,224,112,0.42); text-align:left; }}
    .promo-label {{ font-size:11px; font-weight:800; letter-spacing:0.08em; text-transform:uppercase; color:var(--gold); margin-bottom:5px; }}
    .promo-text {{ margin:0; font-size:15.5px; line-height:1.6; color:#f4f8ff; }}
    .store-row {{ display:flex; gap:14px; justify-content:center; flex-wrap:wrap; margin-bottom:16px; }}
    .sub-row {{ display:flex; gap:10px; justify-content:center; flex-wrap:wrap; margin:16px 0 24px; }}
    .store-btn {{ display:inline-flex; align-items:center; gap:12px; min-width:220px; padding:13px 22px; border-radius:14px; text-decoration:none; text-align:left; transition:transform 0.15s ease,filter 0.15s ease; }}
    .store-btn:hover {{ transform:translateY(-1px); filter:brightness(1.07); }}
    .store-btn svg {{ width:26px; height:26px; flex-shrink:0; }}
    .store-btn .lbl {{ display:flex; flex-direction:column; line-height:1.15; }}
    .store-btn .small {{ font-size:11px; opacity:0.88; font-weight:600; letter-spacing:0.03em; }}
    .store-btn .big {{ font-size:17px; font-weight:800; }}
    .btn-google {{ background:linear-gradient(180deg,#ffe27a 0%,#d49b28 100%); color:#1a1204; box-shadow:0 8px 20px rgba(212,155,40,0.35); }}
    .btn-apple {{ background:linear-gradient(180deg,#2c3b55 0%,#131c2c 100%); color:#fff; border:1.5px solid rgba(255,255,255,0.42); box-shadow:0 8px 20px rgba(0,0,0,0.38); }}
{QR_CSS}
    .btn-secondary {{ display:inline-flex; align-items:center; justify-content:center; padding:10px 18px; border-radius:10px; font-weight:700; font-size:14px; text-decoration:none; background:rgba(255,255,255,0.07); color:var(--text); border:1px solid rgba(255,255,255,0.2); }}
    .btn-secondary:hover {{ background:rgba(255,255,255,0.13); }}
    .section {{ text-align:left; margin:24px 0 0; padding-top:22px; border-top:1px solid rgba(255,224,112,0.2); }}
    .sec-title {{ margin:0 0 12px; font-size:18px; font-weight:800; color:var(--gold); letter-spacing:0.02em; }}
    .desc-p {{ margin:0 0 12px; line-height:1.68; color:var(--muted); font-size:15px; }}
    .feat-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:14px; margin:16px 0 18px; }}
    .feat-card {{ background:rgba(9,17,32,0.72); border:1px solid rgba(87,200,255,0.24); border-radius:14px; padding:14px 16px; }}
    .feat-card h3 {{ margin:0 0 8px; font-size:15px; color:#fff2c6; }}
    .feat-card ul, .news-list {{ margin:0; padding-left:18px; color:#cddcf3; font-size:14px; line-height:1.6; }}
    .feat-card li, .news-list li {{ margin-bottom:5px; }}
    .kw-wrap {{ display:flex; flex-wrap:wrap; gap:8px; }}
    .kw-tag {{ display:inline-block; padding:5px 12px; border-radius:999px; font-size:13px; font-weight:600; color:#dceaff; background:rgba(87,200,255,0.11); border:1px solid rgba(87,200,255,0.32); }}
    .footer {{ font-size:13px; color:#8499b8; margin-top:26px; padding-top:16px; border-top:1px solid rgba(255,255,255,0.1); text-align:center; line-height:1.8; }}
    .footer a {{ color:#a9c5ec; text-decoration:none; margin:0 8px; }}
    .footer a:hover {{ text-decoration:underline; }}
    @media (max-width:600px) {{ .body {{ padding:22px 16px 20px; }} h1 {{ font-size:26px; }} }}
  </style>
</head>
<body>
  <main class="card">
    {lang_bar}
    <img class="banner" src="{root_rel}assets/og-banner.png" alt="{html.escape(page_title)}" />
    <div class="body">
      <div class="badge">{html.escape(m['ios_subtitle'])}</div>
      <h1>{html.escape(m['title'])}</h1>
      <p class="short-sub">{html.escape(m['short_desc'])}</p>

      <div class="promo-box">
        <div class="promo-label">{html.escape(promo_lbl)}</div>
        <p class="promo-text">{html.escape(promo_text)}</p>
      </div>

      <div class="store-row">
        <a id="btnPlay" class="store-btn btn-google" href="{PLAY_URL}" rel="noopener">
          {GOOGLE_SVG}
          <span class="lbl"><span class="small">{html.escape(c['get_on'])}</span><span class="big">Google Play</span></span>
        </a>
        <a id="btnApple" class="store-btn btn-apple" href="{IOS_URL}" rel="noopener">
          {APPLE_SVG}
          <span class="lbl"><span class="small" id="appleSub">{html.escape(c['get_on'])}</span><span class="big">App Store</span></span>
        </a>
      </div>
      {build_qr_row(lang, root_rel)}

      <div class="sub-row">
        <a class="btn-secondary" href="{nav_prefix}share/celebration.html">{html.escape(c['nav_labors'])}</a>
        <a class="btn-secondary" href="{nav_prefix}share/mascot.html">{html.escape(c['nav_mascots'])}</a>
      </div>

      <section class="section" id="description">
        <h2 class="sec-title">{html.escape(desc_lbl)}</h2>
        {desc_html}
      </section>

      <section class="section" id="whats-new">
        <h2 class="sec-title">{html.escape(news_lbl)}</h2>
        {news_html}
      </section>

      <section class="section" id="keywords">
        <h2 class="sec-title">{html.escape(kw_lbl)}</h2>
        <div class="kw-wrap">{kw_pills}</div>
      </section>

      <div class="footer">
        &copy; 2026 {PUBLISHER} &bull; #OlympusLudo<br/>
        <a href="{nav_prefix}support.html">{html.escape(sup_lbl)}</a> &bull;
        <a href="{nav_prefix}privacy-policy.html">{html.escape(c['nav_privacy'])}</a> &bull;
        <a href="{nav_prefix}terms-of-service.html">{html.escape(c['nav_terms'])}</a> &bull;
        <a href="{nav_prefix}delete-account.html">{html.escape(del_lbl)}</a>
      </div>
    </div>
  </main>
  <script>
    if (window.OLYMPUS_STORE) {{
      var bp = document.getElementById("btnPlay"), ba = document.getElementById("btnApple"), as = document.getElementById("appleSub");
      if (bp) bp.href = window.OLYMPUS_STORE.playUrl;
      if (ba) ba.href = window.OLYMPUS_STORE.iosUrl;
      if (as && !window.OLYMPUS_STORE.hasIosAppId) as.textContent = {c['coming_on']!r};
    }}
  </script>
</body>
</html>
"""


def render_celebration(lang, locale, is_root=False):
    c = SITE_COPY[lang]
    root_rel = "../" if is_root else "../../"
    page_url = f"{BASE_URL}/share/celebration.html" if is_root else f"{BASE_URL}/{lang}/share/celebration.html"
    img_url = f"{BASE_URL}/assets/og-celebration.png"
    lang_bar = build_lang_select(lang, root_rel, "share/celebration.html")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(c['cel_title'])}</title>
  <meta name="description" content="{html.escape(c['cel_desc'])}" />

  <meta property="og:type" content="website" />{build_fb_app_meta()}
  <meta property="og:site_name" content="Olympus Ludo" />
  <meta property="og:locale" content="{locale}" />
  <meta property="og:url" content="{page_url}" />
  <meta property="og:title" content="{html.escape(c['cel_title'])}" />
  <meta property="og:description" content="{html.escape(c['cel_desc'])}" />
  <meta property="og:image" content="{img_url}" />
  <meta property="og:image:secure_url" content="{img_url}" />
  <meta property="og:image:type" content="image/png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="{html.escape(c['cel_title'])}" />

  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{html.escape(c['cel_title'])}" />
  <meta name="twitter:description" content="{html.escape(c['cel_desc'])}" />
  <meta name="twitter:image" content="{img_url}" />

  <link rel="canonical" href="{page_url}" />
  <script src="{root_rel}store-config.js"></script>

  <style>
    * {{ box-sizing:border-box; }}
    body {{ margin:0; min-height:100vh; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; background:radial-gradient(circle at 50% 0%,#2a2444 0%,#0d1527 55%,#070b14 100%); color:#f3f7ff; display:flex; align-items:center; justify-content:center; padding:24px; }}
    .card {{ width:100%; max-width:740px; background:rgba(16,24,44,0.94); border:2px solid rgba(255,224,112,0.6); border-radius:22px; overflow:hidden; box-shadow:0 24px 64px rgba(0,0,0,0.6); }}
    .lang-bar {{ display:flex; justify-content:flex-end; align-items:center; gap:8px; padding:10px 18px; background:rgba(7,11,20,0.78); border-bottom:1px solid rgba(255,224,112,0.2); font-size:13px; color:#b8cbe6; }}
    .lang-bar select {{ background:#15243e; color:#fff; border:1px solid rgba(255,224,112,0.45); border-radius:8px; padding:5px 10px; font-size:13px; cursor:pointer; }}
    .banner {{ width:100%; display:block; aspect-ratio:1200/630; object-fit:cover; border-bottom:1px solid rgba(255,224,112,0.35); }}
    .body {{ padding:28px; text-align:center; }}
    h1 {{ margin:0 0 10px; font-size:26px; color:#ffe070; }}
    .meta-box {{ margin:14px auto 22px; padding:14px 18px; border-radius:14px; background:rgba(255,224,112,0.08); border:1px solid rgba(255,224,112,0.3); text-align:left; max-width:560px; line-height:1.65; color:#dce8ff; font-size:15px; }}
    .meta-box b {{ color:#ffe070; }}
    .store-row {{ display:flex; gap:14px; justify-content:center; flex-wrap:wrap; }}
    .store-btn {{ display:inline-flex; align-items:center; gap:12px; min-width:210px; padding:12px 22px; border-radius:14px; text-decoration:none; text-align:left; transition:transform 0.15s ease,filter 0.15s ease; }}
    .store-btn:hover {{ transform:translateY(-1px); filter:brightness(1.07); }}
    .store-btn svg {{ width:25px; height:25px; flex-shrink:0; }}
    .store-btn .lbl {{ display:flex; flex-direction:column; line-height:1.15; }}
    .store-btn .small {{ font-size:11px; opacity:0.85; font-weight:600; letter-spacing:0.03em; }}
    .store-btn .big {{ font-size:17px; font-weight:800; }}
    .btn-google {{ background:linear-gradient(180deg,#ffe27a 0%,#d49b28 100%); color:#1a1204; box-shadow:0 8px 20px rgba(212,155,40,0.35); }}
    .btn-apple {{ background:linear-gradient(180deg,#273349 0%,#121a29 100%); color:#fff; border:1.5px solid rgba(255,255,255,0.34); }}
{QR_CSS}
  </style>
</head>
<body>
  <main class="card">
    {lang_bar}
    <img class="banner" src="{root_rel}assets/og-celebration.png" alt="{html.escape(c['cel_title'])}" />
    <div class="body">
      <h1>{html.escape(c['cel_h1'])}</h1>
      <div class="meta-box">
        <div><b>{html.escape(c['cel_game_lbl'])}</b> {html.escape(c['cel_game_val'])}</div>
        <div id="setRow"><b>{html.escape(c['cel_set_lbl'])}</b> {html.escape(c['cel_set_def'])}</div>
        <div id="timeRow" style="display:none"></div>
      </div>
      <div class="store-row">
        <a id="btnPlay" class="store-btn btn-google" href="{PLAY_URL}">
          {GOOGLE_SVG}
          <span class="lbl"><span class="small">{html.escape(c['get_on'])}</span><span class="big">Google Play</span></span>
        </a>
        <a id="btnApple" class="store-btn btn-apple" href="{IOS_URL}">
          {APPLE_SVG}
          <span class="lbl"><span class="small" id="appleSub">{html.escape(c['get_on'])}</span><span class="big">App Store</span></span>
        </a>
      </div>
      {build_qr_row(lang, root_rel)}
    </div>
  </main>
  <script>
    (function () {{
      var p = new URLSearchParams(window.location.search);
      var setNo = p.get("set"), setTitle = p.get("title"), t = p.get("time");
      if (setNo || setTitle) {{
        var s = (setNo ? ("#" + setNo + "/52") : "") + (setTitle ? (" — " + setTitle) : "");
        document.getElementById("setRow").innerHTML = "<b>" + {c['cel_set_lbl']!r} + "</b> " + s.replace(/</g, "&lt;");
      }}
      if (t) {{
        var tr = document.getElementById("timeRow");
        tr.style.display = "block";
        tr.innerHTML = "<b>" + {c['cel_time_lbl']!r} + "</b> " + t.replace(/</g, "&lt;");
      }}
      if (window.OLYMPUS_STORE) {{
        var bp = document.getElementById("btnPlay"), ba = document.getElementById("btnApple"), as = document.getElementById("appleSub");
        if (bp) bp.href = window.OLYMPUS_STORE.playUrl;
        if (ba) ba.href = window.OLYMPUS_STORE.iosUrl;
        if (as && !window.OLYMPUS_STORE.hasIosAppId) as.textContent = {c['coming_on']!r};
      }}
    }})();
  </script>
</body>
</html>
"""


def render_mascot(lang, locale, is_root=False):
    c = SITE_COPY[lang]
    root_rel = "../" if is_root else "../../"
    page_url = f"{BASE_URL}/share/mascot.html" if is_root else f"{BASE_URL}/{lang}/share/mascot.html"
    img_url = f"{BASE_URL}/assets/og-mascot.png"
    lang_bar = build_lang_select(lang, root_rel, "share/mascot.html")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(c['mas_title'])}</title>
  <meta name="description" content="{html.escape(c['mas_desc'])}" />

  <meta property="og:type" content="website" />{build_fb_app_meta()}
  <meta property="og:site_name" content="Olympus Ludo" />
  <meta property="og:locale" content="{locale}" />
  <meta property="og:url" content="{page_url}" />
  <meta property="og:title" content="{html.escape(c['mas_title'])}" />
  <meta property="og:description" content="{html.escape(c['mas_desc'])}" />
  <meta property="og:image" content="{img_url}" />
  <meta property="og:image:secure_url" content="{img_url}" />
  <meta property="og:image:type" content="image/png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="{html.escape(c['mas_title'])}" />

  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{html.escape(c['mas_title'])}" />
  <meta name="twitter:description" content="{html.escape(c['mas_desc'])}" />
  <meta name="twitter:image" content="{img_url}" />

  <link rel="canonical" href="{page_url}" />
  <script src="{root_rel}store-config.js"></script>

  <style>
    * {{ box-sizing:border-box; }}
    body {{ margin:0; min-height:100vh; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; background:radial-gradient(circle at 50% 0%,#163640 0%,#0b1626 55%,#060b14 100%); color:#f3f7ff; display:flex; align-items:center; justify-content:center; padding:24px; }}
    .card {{ width:100%; max-width:740px; background:rgba(14,24,42,0.94); border:2px solid rgba(56,214,152,0.55); border-radius:22px; overflow:hidden; box-shadow:0 24px 64px rgba(0,0,0,0.6); }}
    .lang-bar {{ display:flex; justify-content:flex-end; align-items:center; gap:8px; padding:10px 18px; background:rgba(6,11,20,0.78); border-bottom:1px solid rgba(56,214,152,0.22); font-size:13px; color:#b8cbe6; }}
    .lang-bar select {{ background:#15243e; color:#fff; border:1px solid rgba(56,214,152,0.45); border-radius:8px; padding:5px 10px; font-size:13px; cursor:pointer; }}
    .banner {{ width:100%; display:block; aspect-ratio:1200/630; object-fit:cover; border-bottom:1px solid rgba(56,214,152,0.35); }}
    .body {{ padding:28px; text-align:center; }}
    h1 {{ margin:0 0 10px; font-size:26px; color:#ffe070; }}
    .meta-box {{ margin:14px auto 22px; padding:14px 18px; border-radius:14px; background:rgba(56,214,152,0.08); border:1px solid rgba(56,214,152,0.32); text-align:left; max-width:560px; line-height:1.65; color:#dce8ff; font-size:15px; }}
    .meta-box b {{ color:#7ef5c6; }}
    .store-row {{ display:flex; gap:14px; justify-content:center; flex-wrap:wrap; }}
    .store-btn {{ display:inline-flex; align-items:center; gap:12px; min-width:210px; padding:12px 22px; border-radius:14px; text-decoration:none; text-align:left; transition:transform 0.15s ease,filter 0.15s ease; }}
    .store-btn:hover {{ transform:translateY(-1px); filter:brightness(1.07); }}
    .store-btn svg {{ width:25px; height:25px; flex-shrink:0; }}
    .store-btn .lbl {{ display:flex; flex-direction:column; line-height:1.15; }}
    .store-btn .small {{ font-size:11px; opacity:0.85; font-weight:600; letter-spacing:0.03em; }}
    .store-btn .big {{ font-size:17px; font-weight:800; }}
    .btn-google {{ background:linear-gradient(180deg,#43d69b 0%,#1c9665 100%); color:#fff; box-shadow:0 8px 20px rgba(28,150,101,0.35); }}
    .btn-apple {{ background:linear-gradient(180deg,#273349 0%,#121a29 100%); color:#fff; border:1.5px solid rgba(255,255,255,0.34); }}
{QR_CSS}
  </style>
</head>
<body>
  <main class="card">
    {lang_bar}
    <img class="banner" src="{root_rel}assets/og-mascot.png" alt="{html.escape(c['mas_title'])}" />
    <div class="body">
      <h1>{html.escape(c['mas_h1'])}</h1>
      <div class="meta-box">
        <div id="nameRow"><b>{html.escape(c['mas_name_lbl'])}</b> {html.escape(c['mas_name_def'])}</div>
        <div id="descRow" style="display:none"></div>
        <div id="setRow" style="display:none"></div>
        <div id="timeRow" style="display:none"></div>
      </div>
      <div class="store-row">
        <a id="btnPlay" class="store-btn btn-google" href="{PLAY_URL}">
          {GOOGLE_SVG}
          <span class="lbl"><span class="small">{html.escape(c['get_on'])}</span><span class="big">Google Play</span></span>
        </a>
        <a id="btnApple" class="store-btn btn-apple" href="{IOS_URL}">
          {APPLE_SVG}
          <span class="lbl"><span class="small" id="appleSub">{html.escape(c['get_on'])}</span><span class="big">App Store</span></span>
        </a>
      </div>
      {build_qr_row(lang, root_rel)}
    </div>
  </main>
  <script>
    (function () {{
      var esc = function (s) {{ return s.replace(/</g, "&lt;").replace(/>/g, "&gt;"); }};
      var p = new URLSearchParams(window.location.search);
      var idx = p.get("idx"), name = p.get("name"), desc = p.get("desc"), setNo = p.get("set"), setTitle = p.get("title"), t = p.get("time");
      if (name) {{
        var tag = idx ? (" (#" + idx + "/624)") : "";
        document.getElementById("nameRow").innerHTML = "<b>" + {c['mas_name_lbl']!r} + "</b> " + esc(name) + esc(tag);
      }}
      if (desc) {{ var dr = document.getElementById("descRow"); dr.style.display = "block"; dr.innerHTML = "<b>" + {c['mas_desc_lbl']!r} + "</b> " + esc(desc); }}
      if (setNo || setTitle) {{ var sr = document.getElementById("setRow"); sr.style.display = "block"; sr.innerHTML = "<b>" + {c['mas_set_lbl']!r} + "</b> " + (setNo ? ("#" + esc(setNo) + "/52") : "") + (setTitle ? (" — " + esc(setTitle)) : ""); }}
      if (t) {{ var tr = document.getElementById("timeRow"); tr.style.display = "block"; tr.innerHTML = "<b>" + {c['mas_time_lbl']!r} + "</b> " + esc(t); }}
      if (window.OLYMPUS_STORE) {{
        var bp = document.getElementById("btnPlay"), ba = document.getElementById("btnApple"), as = document.getElementById("appleSub");
        if (bp) bp.href = window.OLYMPUS_STORE.playUrl;
        if (ba) ba.href = window.OLYMPUS_STORE.iosUrl;
        if (as && !window.OLYMPUS_STORE.hasIosAppId) as.textContent = {c['coming_on']!r};
      }}
    }})();
  </script>
</body>
</html>
"""


def render_privacy(lang, is_root=False):
    c = SITE_COPY[lang]
    l = LEGAL_COPY[lang]
    root_rel = "./" if is_root else "../"
    lang_bar = build_lang_select(lang, root_rel, "privacy-policy.html")
    body_parts = [f"<h1>{html.escape(l['priv_title'])}</h1>", f"<p>{l['priv_intro']}</p>"]
    for heading, bullets, para in l["priv_sections"]:
        body_parts.append(f"<h2>{html.escape(heading)}</h2>")
        if bullets:
            body_parts.append("<ul>" + "".join(f"<li>{b}</li>" for b in bullets) + "</ul>")
        if para:
            body_parts.append(f"<p>{para}</p>")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(l['priv_title'])}</title>
  <style>
    body {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; max-width:820px; margin:0 auto; padding:24px 20px 48px; line-height:1.7; color:#1b2430; background:#f8fafc; }}
    .topbar {{ display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; padding-bottom:14px; margin-bottom:24px; border-bottom:1px solid #d9e2ec; font-size:14px; }}
    .topbar nav a {{ color:#1d4ed8; text-decoration:none; margin-right:14px; font-weight:600; }}
    .topbar nav a:hover {{ text-decoration:underline; }}
    .lang-bar {{ display:flex; align-items:center; gap:8px; color:#486581; }}
    .lang-bar select {{ background:#fff; color:#102a43; border:1px solid #bcccdc; border-radius:8px; padding:5px 10px; font-size:13px; }}
    .sheet {{ background:#fff; border:1px solid #e2e8f0; border-radius:14px; padding:28px 30px; box-shadow:0 4px 18px rgba(15,23,42,0.05); }}
    h1 {{ font-size:26px; margin-top:0; color:#0f172a; }}
    h2 {{ margin-top:26px; font-size:18px; color:#1e293b; }}
    code {{ background:#eef2f7; padding:2px 6px; border-radius:4px; font-size:0.93em; }}
  </style>
</head>
<body>
  <div class="topbar">
    <nav>
      <a href="./index.html">{html.escape(c['nav_home'])}</a>
      <a href="./terms-of-service.html">{html.escape(c['nav_terms'])}</a>
    </nav>
    {lang_bar}
  </div>
  <article class="sheet">
    {''.join(body_parts)}
  </article>
</body>
</html>
"""


def render_terms(lang, is_root=False):
    c = SITE_COPY[lang]
    l = LEGAL_COPY[lang]
    root_rel = "./" if is_root else "../"
    lang_bar = build_lang_select(lang, root_rel, "terms-of-service.html")
    body_parts = [f"<h1>{html.escape(l['terms_title'])}</h1>", f"<p>{l['terms_intro']}</p>"]
    for heading, para in l["terms_sections"]:
        body_parts.append(f"<h2>{html.escape(heading)}</h2>")
        body_parts.append(f"<p>{para}</p>")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(l['terms_title'])}</title>
  <style>
    body {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; max-width:820px; margin:0 auto; padding:24px 20px 48px; line-height:1.7; color:#1b2430; background:#f8fafc; }}
    .topbar {{ display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; padding-bottom:14px; margin-bottom:24px; border-bottom:1px solid #d9e2ec; font-size:14px; }}
    .topbar nav a {{ color:#1d4ed8; text-decoration:none; margin-right:14px; font-weight:600; }}
    .topbar nav a:hover {{ text-decoration:underline; }}
    .lang-bar {{ display:flex; align-items:center; gap:8px; color:#486581; }}
    .lang-bar select {{ background:#fff; color:#102a43; border:1px solid #bcccdc; border-radius:8px; padding:5px 10px; font-size:13px; }}
    .sheet {{ background:#fff; border:1px solid #e2e8f0; border-radius:14px; padding:28px 30px; box-shadow:0 4px 18px rgba(15,23,42,0.05); }}
    h1 {{ font-size:26px; margin-top:0; color:#0f172a; }}
    h2 {{ margin-top:26px; font-size:18px; color:#1e293b; }}
  </style>
</head>
<body>
  <div class="topbar">
    <nav>
      <a href="./index.html">{html.escape(c['nav_home'])}</a>
      <a href="./privacy-policy.html">{html.escape(c['nav_privacy'])}</a>
    </nav>
    {lang_bar}
  </div>
  <article class="sheet">
    {''.join(body_parts)}
  </article>
</body>
</html>
"""


MASCOT_SPECIES_LIST = [
    ("Lion", "Golden Lion", "Kim Sư"),
    ("SerpentDragon", "Celestial Dragon", "Thiên Long"),
    ("Stag", "Lunar Stag", "Nguyệt Lộc"),
    ("Boar", "War Boar", "Chiến Trư"),
    ("Seahorse", "Sacred Seahorse", "Hải Mã"),
    ("EaglePhoenix", "Thunder Eagle", "Lôi Ưng"),
    ("Bull", "Cretan Bull", "Ngưu Vương"),
    ("Pegasus", "Divine Pegasus", "Thiên Mã"),
    ("Owl", "Wisdom Owl", "Minh Cú"),
    ("WolfCerberus", "Cerberus Hound", "Thần Khuyển"),
    ("Fox", "Hearth Fox", "Thần Hồ"),
    ("PeacockButterfly", "Royal Peacock", "Vương Khổng"),
    ("Dove", "Sacred Dove", "Bồ Câu Thánh"),
    ("Swan", "Silver Swan", "Thiên Nga"),
    ("Griffin", "Sky Griffin", "Điểu Sư"),
    ("Unicorn", "Star Unicorn", "Kỳ Lân"),
    ("SeaTurtle", "Ocean Turtle", "Thần Quy"),
    ("Dolphin", "Aegean Dolphin", "Hải Đồn"),
    ("KrakenOctopus", "Abyssal Kraken", "Tiểu Kraken"),
    ("CrabKarkinos", "Karkinos Crab", "Thần Giải"),
    ("GoldenRam", "Golden Ram", "Kim Dương"),
    ("Sphinx", "Oracle Sphinx", "Nhân Sư"),
    ("Chimera", "Flame Chimera", "Chimera"),
    ("BearCallisto", "Ursa Bear", "Thần Hùng"),
    ("Raven", "Oracle Raven", "Quạ Tiên Tri"),
    ("UnderworldBat", "Underworld Bat", "Dơi Âm Phủ"),
    ("Scorpion", "Shadow Scorpion", "Thần Hạt"),
    ("Panther", "Mystic Panther", "Thần Báo"),
    ("Hare", "Moon Hare", "Thỏ Ngọc"),
    ("GoatAmalthea", "Amalthea Goat", "Thần Dương"),
    ("Scarab", "Forge Scarab", "Thánh Trùng"),
    ("CatBastet", "Hearth Cat", "Mèo Lò Sưởi"),
    ("PhoenixChick", "Sun Phoenix", "Phượng Hoàng"),
    ("CobraOuroboros", "Ouroboros Cobra", "Thanh Xà"),
    ("Crane", "Immortal Crane", "Tiên Hạc"),
    ("Lynx", "Starlight Lynx", "Linh Miêu"),
]

CELEBRATION_SETS_LIST = [
    ("12 Kỳ Công Anh Hùng Hercules", "12 Labors of Hercules"),
    ("Cuộc Chiến Titanomachia", "War of Titanomachy"),
    ("Hành Trình Đoàn Thuyền Argonauts", "Voyage of the Argonauts"),
    ("Trận Chiến Thành Troy Rực Lửa", "Siege of Blazing Troy"),
    ("Thập Nhị Thử Thách Đỉnh Olympus", "Twelve Trials of Olympus"),
    ("Hành Trình Phiêu Lưu Của Odysseus", "Odyssey of Odysseus"),
    ("Cuộc Nổi Dậy Của Các Gigantes", "Rise of the Gigantes"),
    ("Bí Ẩn Đền Tiên Tri Delphi", "Mystery of the Oracle of Delphi"),
    ("Lửa Thiêng Thành Athens", "Sacred Flame of Athens"),
    ("Hải Chiến Vùng Biển Aegean", "Naval Battle of the Aegean"),
    ("Bóng Tối Vực Thẳm Tartarus", "Abyss of Tartarus"),
    ("Ánh Sáng Mặt Trời Vùng Rhodes", "Sunlit Colossus of Rhodes"),
    ("Lời Nguyền Của Nữ Vương Hera", "Curse of Queen Hera"),
    ("Thử Thách Của Sư Tử Nemea", "Trial of the Nemean Lion"),
    ("Khúc Hát Chiến Thắng Vùng Sparta", "Victory Hymn of Sparta"),
    ("Vườn Táo Vàng Hesperides", "Garden of the Hesperides"),
    ("Lò Rèn Thần Thoại Đảo Lemnos", "Mythic Forge of Lemnos"),
    ("Cơn Thịnh Nộ Của Poseidon", "Wrath of Poseidon"),
    ("Cuộc Săn Ánh Trăng Artemis", "Moonlight Hunt of Artemis"),
    ("Bữa Tiệc Rượu Vang Đảo Naxos", "Feast of Naxos"),
    ("Mùa Xuân Trở Lại Eleusis", "Return of Spring in Eleusis"),
    ("Bão Tuyết Mùa Đông Arcadia", "Winter Storm of Arcadia"),
    ("Đôi Cánh Sứ Giả Đỉnh Cyllene", "Herald Wings of Cyllene"),
    ("Chiến Trường Sông Scamander", "Battle of River Scamander"),
    ("Bí Mật Mê Cung Đảo Crete", "Labyrinth of Crete"),
    ("Đỉnh Núi Parnassus Huyền Bí", "Mystic Peak of Parnassus"),
    ("Hội Nghị Các Vị Thần Tối Cao", "Council of Supreme Gods"),
    ("Khúc Khải Hoàn Vùng Marathon", "Triumph of Marathon"),
    ("Sức Mạnh Khiên Aegis Thần Thánh", "Power of the Divine Aegis"),
    ("Thử Thách Cổng Địa Ngục Styx", "Gates of River Styx"),
    ("Ngọn Đuốc Bất Tử Prometheus", "Eternal Flame of Prometheus"),
    ("Chén Thánh Ambrosia Thiên Giới", "Chalice of Ambrosia"),
    ("Ánh Mắt Trăm Tròng Argus", "Hundred Eyes of Argus"),
    ("Sợi Chỉ Dẫn Đường Ariadne", "Golden Thread of Ariadne"),
    ("Lưỡi Hái Thời Gian Kronos", "Scythe of Kronos"),
    ("Cung Bạc Bách Phát Bách Trúng", "Silver Bow of Precision"),
    ("Chiến Hào Thành Mycenae", "Citadel of Mycenae"),
    ("Vòng Nguyệt Quế Vinh Quang", "Laurel Wreath of Glory"),
    ("Giấc Mơ Đảo Ogygia", "Dream of Isle Ogygia"),
    ("Sấm Sét Rền Vang Đỉnh Ida", "Thunder of Mount Ida"),
    ("Bản Hùng Ca Đồng Bằng Thessaly", "Epic of Thessaly"),
    ("Ngọn Giáo Đồng Sparta", "Bronze Spear of Sparta"),
    ("Đôi Giày Tốc Độ Atalanta", "Swift Boots of Atalanta"),
    ("Hộp Bí Ẩn Nàng Pandora", "Mystery of Pandora's Box"),
    ("Chiếc Mũ Tàng Hình Âm Phủ", "Helm of Darkness"),
    ("Vương Triều Hoàng Kim Phrygia", "Golden Kingdom of Phrygia"),
    ("Dòng Suối Thần Castalia", "Sacred Spring of Castalia"),
    ("Đấu Trường Cổ Đại Olympia", "Ancient Arena of Olympia"),
    ("Thử Thách Cầu Vồng Iris", "Rainbow Trial of Iris"),
    ("Lễ Hội Dionysia Huy Hoàng", "Grand Festival of Dionysia"),
    ("Bình Minh Mới Trên Đỉnh Thiên Giới", "New Dawn on Olympus"),
    ("Đại Chiến Chung Kết Bất Diệt", "Immortal Final Clash"),
]


def render_specific_og_card(page_url, img_url, img_rel, title, desc, heading, subtitle, accent_border):
    root_rel = "../../"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}" />

  <meta property="og:type" content="website" />{build_fb_app_meta()}
  <meta property="og:site_name" content="Olympus Ludo" />
  <meta property="og:locale" content="en_US" />
  <meta property="og:url" content="{page_url}" />
  <meta property="og:title" content="{html.escape(title)}" />
  <meta property="og:description" content="{html.escape(desc)}" />
  <meta property="og:image" content="{img_url}" />
  <meta property="og:image:secure_url" content="{img_url}" />
  <meta property="og:image:type" content="image/jpeg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="{html.escape(title)}" />

  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{html.escape(title)}" />
  <meta name="twitter:description" content="{html.escape(desc)}" />
  <meta name="twitter:image" content="{img_url}" />

  <link rel="canonical" href="{page_url}" />
  <script src="{root_rel}store-config.js"></script>

  <style>
    * {{ box-sizing:border-box; }}
    body {{ margin:0; min-height:100vh; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; background:radial-gradient(circle at 50% 0%,#1d2e4d 0%,#0b1425 55%,#060a14 100%); color:#f3f7ff; display:flex; align-items:center; justify-content:center; padding:24px; }}
    .card {{ width:100%; max-width:740px; background:rgba(14,24,42,0.94); border:2px solid {accent_border}; border-radius:22px; overflow:hidden; box-shadow:0 24px 64px rgba(0,0,0,0.6); }}
    .banner {{ width:100%; display:block; aspect-ratio:1200/630; object-fit:cover; border-bottom:1px solid {accent_border}; }}
    .body {{ padding:26px; text-align:center; }}
    h1 {{ margin:0 0 8px; font-size:26px; color:#ffe070; }}
    .sub {{ margin:0 0 20px; color:#c8daf5; font-size:15px; line-height:1.55; }}
    .store-row {{ display:flex; gap:14px; justify-content:center; flex-wrap:wrap; }}
    .store-btn {{ display:inline-flex; align-items:center; gap:12px; min-width:210px; padding:12px 22px; border-radius:14px; text-decoration:none; text-align:left; transition:transform 0.15s ease,filter 0.15s ease; }}
    .store-btn:hover {{ transform:translateY(-1px); filter:brightness(1.07); }}
    .store-btn svg {{ width:25px; height:25px; flex-shrink:0; }}
    .store-btn .lbl {{ display:flex; flex-direction:column; line-height:1.15; }}
    .store-btn .small {{ font-size:11px; opacity:0.85; font-weight:600; letter-spacing:0.03em; }}
    .store-btn .big {{ font-size:17px; font-weight:800; }}
    .btn-google {{ background:linear-gradient(180deg,#ffe27a 0%,#d49b28 100%); color:#1a1204; box-shadow:0 8px 20px rgba(212,155,40,0.35); }}
    .btn-apple {{ background:linear-gradient(180deg,#273349 0%,#121a29 100%); color:#fff; border:1.5px solid rgba(255,255,255,0.34); }}
{QR_CSS}
  </style>
</head>
<body>
  <main class="card">
    <img class="banner" src="{img_rel}" alt="{html.escape(title)}" />
    <div class="body">
      <h1>{html.escape(heading)}</h1>
      <p class="sub">{html.escape(subtitle)}</p>
      <div class="store-row">
        <a id="btnPlay" class="store-btn btn-google" href="{PLAY_URL}">
          {GOOGLE_SVG}
          <span class="lbl"><span class="small">GET IT ON</span><span class="big">Google Play</span></span>
        </a>
        <a id="btnApple" class="store-btn btn-apple" href="{IOS_URL}">
          {APPLE_SVG}
          <span class="lbl"><span class="small">GET IT ON</span><span class="big">App Store</span></span>
        </a>
      </div>
      {build_qr_row("en", root_rel)}
    </div>
  </main>
</body>
</html>
"""


def write_text(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


ELEMENTAL_VARIANTS = [
    ("Celestial", "Celestial", "Thiên Giới", "rgba(92,200,255,0.62)"),
    ("Inferno", "Inferno", "Hỏa Diệm", "rgba(255,112,48,0.68)"),
    ("Frost", "Frost", "Băng Tinh", "rgba(130,225,255,0.68)"),
    ("Obsidian", "Obsidian", "Hắc Ám", "rgba(194,108,255,0.68)"),
    ("Verdant", "Verdant", "Lục Bảo", "rgba(76,228,158,0.68)"),
    ("ImperialGold", "Imperial Gold", "Hoàng Kim", "rgba(255,212,72,0.72)"),
]


def main():
    count = 0
    # 1. Generate all 15 localized subtrees under docs/<lang>/
    for code, locale, _ in LANGS:
        base = os.path.join(ROOT_DIR, code)
        write_text(os.path.join(base, "index.html"), render_index(code, locale, is_root=False))
        write_text(os.path.join(base, "share", "celebration.html"), render_celebration(code, locale, is_root=False))
        write_text(os.path.join(base, "share", "mascot.html"), render_mascot(code, locale, is_root=False))
        write_text(os.path.join(base, "privacy-policy.html"), render_privacy(code, is_root=False))
        write_text(os.path.join(base, "terms-of-service.html"), render_terms(code, is_root=False))
        count += 5

    # 2. Generate root pages (English default for global store review/fallback, with full 15-language switcher)
    write_text(os.path.join(ROOT_DIR, "index.html"), render_index("en", "en_US", is_root=True))
    write_text(os.path.join(ROOT_DIR, "share", "celebration.html"), render_celebration("en", "en_US", is_root=True))
    write_text(os.path.join(ROOT_DIR, "share", "mascot.html"), render_mascot("en", "en_US", is_root=True))
    write_text(os.path.join(ROOT_DIR, "privacy-policy.html"), render_privacy("en", is_root=True))
    write_text(os.path.join(ROOT_DIR, "terms-of-service.html"), render_terms("en", is_root=True))
    count += 5

    # 3. Generate 36 base species + 216 (36 x 6 elemental variants) Mascot OG pages under docs/share/m/
    for sp_id, en_name, vi_name in MASCOT_SPECIES_LIST:
        page_url = f"{BASE_URL}/share/m/{sp_id}.html"
        img_url = f"{BASE_URL}/assets/mascots/og-{sp_id}.jpg"
        title = f"Olympus Ludo — Unlocked {en_name} ({vi_name})!"
        desc = f"Unique Divine Mascot unlocked in the 12 Labors of Mount Olympus! Collect 624 mythic mascots in Olympus Ludo."
        heading = f"{en_name.upper()} — {vi_name}"
        write_text(
            os.path.join(ROOT_DIR, "share", "m", f"{sp_id}.html"),
            render_specific_og_card(page_url, img_url, f"../../assets/mascots/og-{sp_id}.jpg",
                                    title, desc, heading, desc, "rgba(56,214,152,0.58)")
        )
        count += 1

        for var_id, var_en, var_vi, var_border in ELEMENTAL_VARIANTS:
            v_page_url = f"{BASE_URL}/share/m/{sp_id}_{var_id}.html"
            v_img_url = f"{BASE_URL}/assets/mascots/og-{sp_id}_{var_id}.jpg"
            v_title = f"Olympus Ludo — {var_en} {en_name} ({vi_name} {var_vi})!"
            v_desc = f"Unlocked {var_en} {en_name} ({vi_name} hệ {var_vi}) in the 12 Labors of Mount Olympus! Collect 624 unique mythic mascots."
            v_heading = f"{var_en.upper()} {en_name.upper()} — {vi_name} ({var_vi})"
            write_text(
                os.path.join(ROOT_DIR, "share", "m", f"{sp_id}_{var_id}.html"),
                render_specific_og_card(v_page_url, v_img_url, f"../../assets/mascots/og-{sp_id}_{var_id}.jpg",
                                        v_title, v_desc, v_heading, v_desc, var_border)
            )
            count += 1

    # 4. Generate 52 specific per-set Celebration OG pages under docs/share/c/set-<01..52>.html
    for idx, (vi_title, en_title) in enumerate(CELEBRATION_SETS_LIST):
        num = f"{idx + 1:02d}"
        page_url = f"{BASE_URL}/share/c/set-{num}.html"
        img_url = f"{BASE_URL}/assets/celebrations/og-set-{num}.jpg"
        title = f"Olympus Ludo — 12 Labors Conquered: Set #{idx + 1}/52 ({en_title})!"
        desc = f"12 Divine Mascots celebrate victory in Set #{idx + 1}/52: {en_title} ({vi_title})! Play Olympus Ludo now."
        heading = f"SET #{idx + 1}/52 — {en_title.upper()}"
        subtitle = f"{vi_title} • 12 Divine Mascots celebrate victory atop Mount Olympus!"
        write_text(
            os.path.join(ROOT_DIR, "share", "c", f"set-{num}.html"),
            render_specific_og_card(page_url, img_url, f"../../assets/celebrations/og-set-{num}.jpg",
                                    title, desc, heading, subtitle, "rgba(255,224,112,0.62)")
        )
        count += 1

    print(f"Generated {count} HTML pages (15 languages + root + 36 base + 216 elemental mascots + 52 celebration sets).")


if __name__ == "__main__":
    main()
