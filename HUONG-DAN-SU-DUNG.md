# Hướng dẫn sử dụng skill `profile-backlink`

> "Agent" trong tài liệu này là trợ lý AI chạy skill (ví dụ Claude Code hoặc agent khác có trình duyệt tự động và quyền đọc hộp thư công ty).

Skill này giúp agent đăng ký hồ sơ doanh nghiệp/thương hiệu (profile) hàng loạt trên các trang directory, profile và mạng xã hội để xây dựng hệ thống backlink/entity cho thương hiệu. Tài liệu này dành cho **chủ doanh nghiệp (người ra lệnh)** — còn quy trình chi tiết cho agent nằm ở `SKILL.md`.

## 1. Cần chuẩn bị gì trước khi bắt đầu

Chuẩn bị một lần, dùng cho mọi đợt đăng ký:

- Tên pháp nhân đầy đủ đúng giấy đăng ký kinh doanh + năm thành lập theo giấy đăng ký.
- Mã số thuế, địa chỉ trụ sở + chi nhánh, email công khai, hotline, giờ làm việc, slogan, danh sách dịch vụ.
- Một tài khoản **Gmail công ty** dùng cho mọi đăng ký, **đã bật xác minh 2 bước** (agent tự lấy mã xác minh từ hộp thư này; mật khẩu không cần đưa cho agent).
- Một **trình quản lý mật khẩu** (Bitwarden, 1Password, KeePassXC hoặc trình quản lý của trình duyệt) để tạo mật khẩu riêng cho từng trang.
- File logo vuông (PNG, từ 400×400) và brochure PDF nếu có.
- Username ưu tiên + 2 phương án dự phòng; ngày sinh của chủ tài khoản nếu có nền tảng yêu cầu.

Thiếu mục nào Agent sẽ hỏi đúng mục đó trước khi bắt đầu — không nên bắt đầu khi hồ sơ còn thiếu.

## 2. Cách ra lệnh cho agent

Chỉ cần nói tự nhiên, ví dụ:

- “Dùng skill profile-backlink đăng ký profile cho công ty [tên công ty].”
- “Đăng ký tiếp các nền tảng chưa làm trong pool cho [thương hiệu].”
- “Kiểm tra các profile đã tạo của [thương hiệu] còn sống không.”

Khi bắt đầu một đợt mới, Agent sẽ tự sinh **file sheet thông tin hồ sơ** (`Mau-Thong-Tin-Ho-So-<Thương hiệu>.xlsx`) gồm sheet mẫu thông tin đã khóa và sheet 2 cột **Profile | Thông tin hồ sơ** — mọi lần đăng ký đều chép thông tin y nguyên từ file này.

## 3. Agent sẽ làm gì

1. Khóa danh tính từ giấy đăng ký, sinh file sheet thông tin hồ sơ (bio viết sẵn 4 cỡ: 80 / 150 / 300 / 1.000 ký tự, tiếng Việt + tiếng Anh).
2. Thu thập các hồ sơ đã tồn tại sẵn (mạng xã hội chính thức, listing bản đồ, bản ghi dữ liệu) — cái nào có rồi thì đồng bộ, không tạo trùng.
3. Đăng ký theo đợt, mỗi phiên tối đa 2 trang, ~5 phút/trang, ưu tiên đăng nhập Google bằng Gmail công ty; rải đều theo ngày thay vì dồn hàng trăm hồ sơ một buổi.
4. Mỗi profile chỉ được tính khi link công khai mở được ở chế độ chưa đăng nhập, hiển thị đúng tên/bio/logo; đồng thời ghi nhận link website là dofollow hay nofollow.
5. Liên kết chéo: mọi profile trỏ về website chính + trang hub (About.me).
6. Hỗ trợ index: gắn link các profile chính + mã `sameAs` (file `templates/organization-schema.jsonld`) lên website chính, rồi gửi index trang đó qua Google Search Console / IndexNow; thêm 1–2 trang tổng hợp link. Chạy `scripts/verify_profiles.py` để kiểm tra hàng loạt link còn sống và dofollow/nofollow.
7. Báo cáo theo **tổng số profile** trước, chi tiết sau; các trang bị chặn/gác lại được gom báo cáo cuối đợt, không hỏi lẻ từng trang.

## 4. Phần việc chỉ chủ doanh nghiệp làm được

Agent sẽ gom các việc này thành **một danh sách bàn giao duy nhất** cuối đợt:

- **Nhập mật khẩu:** trang nào không có đăng nhập Google sẽ hiện thẻ nhập bảo mật — chủ doanh nghiệp tạo **mỗi trang một mật khẩu riêng** trong trình quản lý mật khẩu rồi dán vào thẻ, một lần cho mỗi trang. Không nên dùng chung một mật khẩu cho mọi trang: chỉ cần một trang bị lộ là kẻ xấu thử được trên tất cả các trang còn lại. Agent **không nhìn thấy, không tự sinh và không tự gõ** mật khẩu. Các thẻ được gom lại để nhập trong một buổi ngồi (~10 phút) thay vì hỏi lẻ.
- **Xác minh chủ sở hữu:** Google Business Profile, mã PIN Bing Places, kích hoạt Trustpilot qua email tên miền.
- **Tài khoản cá nhân / giấy tờ:** LinkedIn Company Page (cần tài khoản LinkedIn cá nhân làm admin), Zalo OA (cần Zalo cá nhân + file giấy phép kinh doanh), xác minh nhà tuyển dụng trên TopCV/VietnamWorks (tải giấy phép + OTP điện thoại).
- **Website chính** (nếu agent không có quyền sửa website): thêm khối "Tìm chúng tôi trên" + mã `sameAs`, rồi bấm Yêu cầu lập chỉ mục trong Google Search Console.
- **Duyệt nội dung:** bài giới thiệu đầu tiên trên các nền tảng xuất bản (Medium, WordPress…) phải được duyệt trước khi đăng.

## 5. Giới hạn cần biết

- Chỉ dùng gói miễn phí của các nền tảng: không nhập thông tin thanh toán, không trả phí claim, không nối phương thức nhận tiền.
- Một số trang chặn bot (Cloudflare tự tick, chặn theo quốc gia, bắt xác minh SMS) sẽ bị gác lại — agent báo cáo rõ lý do, không cố vượt.
- Index của Google/Bing đến sau vài ngày tới vài tuần — không có cách "ép" Google index trang trên domain của người khác. Ping (Ping-O-Matic) không báo cho Google; giá trị chính của bộ profile là thông tin doanh nghiệp nhất quán (entity), phần lớn link là nofollow.
- Agent không đăng bài, sự kiện hay tin tuyển dụng thay — skill này chỉ tạo và đồng bộ hồ sơ, trừ khi được ra lệnh riêng.

## 6. Kết quả nhận được

- **Master list**: một file danh sách duy nhất chứa mọi link profile đã kiểm chứng + trạng thái.
- **File sheet thông tin hồ sơ** (XLSX) như mục 2.
- **Danh sách bàn giao** các việc chỉ chủ doanh nghiệp làm được (mục 4), theo mẫu `templates/owner-handoff.md`.
- **Báo cáo kiểm tra** do `scripts/verify_profiles.py` sinh ra: link nào sống, link nào chết, link nào dofollow/nofollow.
- Skill này đã chạy thực tế cho một doanh nghiệp dịch vụ tại Việt Nam: hơn 100 profile (11/2026). Danh sách mẫu (đã ẩn danh) nằm ở `references/example-master-list.md`, pool nền tảng ở `references/platform-pool.md`, và 283 nền tảng ứng viên chưa thử ở `references/untried-candidates.md`.
