# Olympus Ludo — GitHub Pages OpenGraph & Share Redirect

Thư mục `docs/` chứa các trang trung gian Open Graph để chia sẻ **Olympus Ludo** lên Facebook, Messenger, Zalo, X/Twitter có đủ **ảnh banner 1200×630 + tiêu đề + mô tả**, đồng thời tự động chuyển hướng người dùng thật sang **Google Play / App Store** bằng JavaScript `window.location.replace(...)` (bot Facebook không chạy JS nên vẫn đọc đủ meta tags `og:*`).

## Cấu trúc file

- `docs/index.html` — Trang chia sẻ link tải game (`og-banner.png`)
- `docs/share/celebration.html` — Trang chia sẻ hoàn thành 12 Kỳ Công (`og-celebration.png`)
- `docs/share/mascot.html` — Trang chia sẻ Linh Vật Độc Bản (`og-mascot.png`)
- `docs/assets/og-banner.png`, `og-celebration.png`, `og-mascot.png` — Ảnh Open Graph chuẩn `1200×630`
- `docs/privacy-policy.html`, `docs/terms-of-service.html` — Chính sách bảo mật & Điều khoản sử dụng

## Cách kích hoạt GitHub Pages (3 bước)

1. **Đẩy repo lên GitHub** (đảm bảo thư mục `docs/` nằm trên nhánh `main` của repository public, ví dụ `https://github.com/dinhmanhdoan2008/olympus-ludo`).
   - Nếu tên GitHub username hoặc tên repo khác `dinhmanhdoan2008/olympus-ludo`, chạy lệnh sau để cập nhật đồng bộ tất cả file HTML và `SupabaseConfig.cs`:
     ```bash
     bash docs/set-pages-url.sh https://<github-username>.github.io/<repo-name>
     ```
2. **Bật GitHub Pages**:
   - Vào GitHub Repository → **Settings** → **Pages**.
   - Ở mục **Build and deployment** → Source: **Deploy from a branch**.
   - Branch: **`main`**, Folder: **`/docs`** → bấm **Save**.
   - Chờ 1–2 phút, mở thử `https://<username>.github.io/<repo>/?preview=1` để kiểm tra trang hiển thị đẹp mà không bị redirect.
3. **Xóa cache & kiểm tra preview trên Facebook Sharing Debugger**:
   - Mở: <https://developers.facebook.com/tools/debug/>
   - Dán lần lượt 3 URL rồi bấm **Debug** → **Scrape Again**:
     - `https://<username>.github.io/<repo>/`
     - `https://<username>.github.io/<repo>/share/celebration.html`
     - `https://<username>.github.io/<repo>/share/mascot.html`
   - Kiểm tra xem Facebook đã hiển thị đúng ảnh banner `1200×630`, `og:title` và `og:description`.
