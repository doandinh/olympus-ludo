# Olympus Ludo — GitHub Pages (15 Ngôn Ngữ, Open Graph, Privacy & Terms)

Thư mục `docs/` chứa toàn bộ trang web tĩnh đa ngôn ngữ (đồng bộ 15 ngôn ngữ hỗ trợ trong game: `vi`, `en`, `zh-CN`, `zh-TW`, `ja`, `ko`, `es`, `fr`, `de`, `pt`, `ru`, `id`, `th`, `it`, `tr`) cho:
- Trang tải game (`/<lang>/index.html`) — đủ thẻ Open Graph `1200×630` + nút **Google Play** & **App Store** + tự động chuyển hướng sang Store.
- Trang chia sẻ hoàn thành 12 Kỳ Công (`/<lang>/share/celebration.html`).
- Trang chia sẻ Linh Vật Độc Bản (`/<lang>/share/mascot.html`).
- Chính sách quyền riêng tư (`/<lang>/privacy-policy.html`).
- Điều khoản sử dụng (`/<lang>/terms-of-service.html`).

Mỗi trang đều có thanh chọn ngôn ngữ ở góc trên bên phải để người xem đổi giữa 15 ngôn ngữ, đồng thời game Unity (`SupabaseConfig.cs`) tự động mở đúng đường dẫn `/<lang>/...` theo ngôn ngữ hiện tại của người chơi.

## Tái tạo trang sau khi chỉnh sửa nội dung

```bash
python3 docs/build_pages.py
```

## Đổi GitHub username / repo (nếu cần)

```bash
bash docs/set-pages-url.sh https://<github-username>.github.io/<repo-name>
```

## Kiểm tra preview trên trình duyệt (không redirect)

- https://doandinh.github.io/olympus-ludo/vi/?preview=1
- https://doandinh.github.io/olympus-ludo/en/?preview=1
- https://doandinh.github.io/olympus-ludo/ja/privacy-policy.html
- https://doandinh.github.io/olympus-ludo/ko/terms-of-service.html
