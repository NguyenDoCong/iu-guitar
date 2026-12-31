# TÀI LIỆU ĐẶC TẢ YÊU CẦU PHẦN MỀM (SRS)

**Dự án:** Nền tảng Web MVP Học Guitar Cổ Điển cho Người Mới Bắt Đầu

**Phương pháp phát triển:** Agile Scrum

**Phiên bản:** 1.1 (Bản tinh gọn - Tập trung vào Tương tác Bản nhạc & Hình ảnh trực quan)

## 1. Tổng quan sản phẩm (Product Vision & Scope)

### 1.1. Tầm nhìn sản phẩm (Product Vision)

Xây dựng nền tảng web trực quan, nhẹ và phản hồi tức thì giúp người mới hoàn toàn làm quen với tư thế cầm đàn chuẩn, cách đọc bản nhạc (sheet music) cơ bản và tự độc tấu được bản nhạc cổ điển đầu tiên trong vòng 30 ngày thông qua hệ thống hướng dẫn tương tác trực quan (không phụ thuộc vào video nặng nề).

### 1.2. Đối tượng người dùng (Target Persona)

* **Người mới bắt đầu (Absolute Beginner):** Chưa biết nhạc lý, chưa từng chơi nhạc cụ, cần lộ trình từng bước rõ ràng, hướng dẫn tư thế bằng hình ảnh/sơ đồ trực quan và công cụ hỗ trợ luyện tập tích hợp sẵn trên trình duyệt.

### 1.3. Phạm vi MVP (In-Scope)

* **Hệ thống bài học tương tác dạng văn bản & hình ảnh minh họa (Interactive Illustrated Lessons):** Hướng dẫn tư thế ngồi, đặt tay, ký hiệu ngón tay ($p, i, m, a$) bằng sơ đồ trực quan kết hợp âm thanh mẫu ngắn.

* **Trình phát bản nhạc tương tác (Interactive Sheet Music & Tab):** Hiển thị song song khuông nhạc cổ điển và Tab, có con trỏ chạy theo nhịp, điều chỉnh tốc độ (Tempo) và khoanh vùng lặp đoạn (Loop).

* **Công cụ hỗ trợ tích hợp trên trình duyệt:** Máy lên dây đàn (Web Audio Tuner) và Máy đếm nhịp (Metronome).

* **Theo dõi tiến độ:** Lưu trạng thái hoàn thành từng bài học cơ bản.

### 1.4. Ngoài phạm vi MVP (Out-of-Scope)

* Hệ thống lưu trữ và phát Video bài giảng (Streaming).

* Chấm điểm bằng AI qua micro thời gian thực.

* Diễn đàn cộng đồng, đặt lịch học 1-1 với giảng viên.

* Cổng thanh toán phức tạp (mở khóa toàn bộ nội dung cơ bản cho bản thử nghiệm).

## 2. Cấu trúc Agile Scrum & Product Backlog

Dự án MVP được chia thành **3 Sprints (mỗi Sprint 2 tuần)**, ưu tiên giá trị cốt lõi theo mô hình MoSCoW (*Must-have* được đưa vào trước).

### Bảng Product Backlog (Ưu tiên cho MVP)

| ID | Epic | User Story (Là \[vai trò\], tôi muốn \[mục tiêu\] để \[lợi ích\]) | Độ ưu tiên | Story Points | Sprint | 
| ----- | ----- | ----- | ----- | ----- | ----- | 
| **US-01** | Quản lý tài khoản | Là người mới, tôi muốn đăng ký/đăng nhập nhanh bằng Email hoặc Google để lưu lại tiến độ học tập của mình. | Must-have | 3 | Sprint 1 | 
| **US-02** | Lộ trình học tập | Là người mới, tôi muốn xem danh sách bài học sắp xếp theo thứ tự từ dễ đến khó (Tư thế -> Gảy dây buông -> Đọc nốt -> Bài thực hành) để không bị ngợp. | Must-have | 5 | Sprint 1 | 
| **US-03** | Nội dung bài học trực quan | Là học viên, tôi muốn xem hướng dẫn kỹ thuật qua các bước ngắn gọn kèm hình ảnh minh họa góc đặt tay/ngón đàn và nút nghe thử âm thanh mẫu để dễ dàng tự tập theo. | Must-have | 5 | Sprint 1 | 
| **US-04** | Công cụ luyện tập | Là người mới, tôi muốn dùng Tuner ngay trên web qua micro thiết bị để tự lên dây đàn chuẩn trước khi tập. | Must-have | 8 | Sprint 2 | 
| **US-05** | Công cụ luyện tập | Là học viên, tôi muốn bật Metronome (tùy chỉnh BPM và nhịp 2/4, 3/4, 4/4) ngay trong trang bài học để giữ đúng nhịp. | Must-have | 5 | Sprint 2 | 
| **US-06** | Bản nhạc tương tác | Là người chưa biết đọc nhạc, tôi muốn xem bản nhạc kết hợp Tab có con trỏ chạy theo tiếng đàn mẫu và chỉnh được tốc độ (0.5x, 0.75x, 1x) để tập từng đoạn chậm. | Must-have | 13 | Sprint 2 | 
| **US-07** | Theo dõi tiến độ | Là học viên, tôi muốn đánh dấu "Hoàn thành bài học" và thấy thanh tiến độ tổng quan trên Dashboard để có động lực duy trì thói quen. | Should-have | 3 | Sprint 3 | 
| **US-08** | Luyện tập thông minh | Là học viên, tôi muốn khoanh vùng (Loop) 2–4 ô nhịp khó trong bản nhạc để lặp đi lặp lại cho đến khi đánh trôi chảy. | Should-have | 5 | Sprint 3 | 

## 3. Chi tiết Tiêu chí chấp nhận (Acceptance Criteria) & Phi chức năng

### 3.1. Tiêu chí chấp nhận mẫu (Acceptance Criteria)

* **US-03 (Nội dung bài học trực quan):**

  * *Given* người dùng mở một bài học lý thuyết/kỹ thuật (ví dụ: *Cách gảy dây ép - Apoyando*).

  * *When* trang bài học hiển thị.

  * *Then* nội dung được chia thành các thẻ bước (Step-by-step cards) với hình minh họa SVG/PNG sắc nét, chú thích rõ ngón tay ($p, i, m, a$) và có nút phát file âm thanh mẫu (`.mp3`/`.wav`) dưới 5 giây cho từng ví dụ.

* **US-04 (Web Audio Tuner):**

  * *Given* người dùng cấp quyền truy cập Micro cho trình duyệt.

  * *When* người dùng gảy một dây buông bất kỳ trên đàn guitar.

  * *Then* hệ thống nhận diện tần số trong vòng dưới 300ms, hiển thị tên nốt chuẩn ($E_2, A_2, D_3, G_3, B_3, E_4$) và thanh báo độ lệch (thấp hơn/chuẩn/cao hơn) với sai số không quá $\pm 2\text{ cents}$.

* **US-06 (Interactive Sheet Music):**

  * *Given* người dùng đang mở một bài thực hành (ví dụ: *Romance de Amor - đoạn 1*).

  * *When* người dùng chọn tốc độ `0.75x` và nhấn `Play`.

  * *Then* âm thanh MIDI/SoundFont phát ra đúng cao độ gốc (không bị méo tiếng), con trỏ dọc di chuyển khớp từng nốt nhạc trên khuông nhạc và dòng Tab tương ứng.

### 3.2. Yêu cầu phi chức năng (Non-Functional Requirements)

1. **Độ trễ âm thanh (Audio Latency):** Xử lý âm thanh Web Audio API (Metronome, phát bản nhạc) phải đảm bảo độ trễ dưới $50\text{ms}$ để không gây lệch nhịp cho người tập.

2. **Tương thích thiết bị (Responsive Design):** Giao diện tối ưu cho màn hình Laptop/Tablet (thiết bị phổ biến đặt trên giá nhạc khi tập đàn), hỗ trợ tốt Chrome, Safari, Edge phiên bản mới nhất.

3. **Hiệu năng tải trang (Performance):** Do không sử dụng video nặng, thời gian tải trang bài học (bao gồm hình ảnh minh họa và khởi tạo trình render bản nhạc) phải dưới **1.5 giây** trên kết nối 4G/Wi-Fi tiêu chuẩn.

## 4. Phân tích Thiết kế Hệ thống (System Architecture & UI Flow)

### 4.1. Luồng trải nghiệm người dùng (User Flow MVP)

```
[Trang chủ / Landing Page] 
       │
       ▼ (Đăng nhập / Học thử ngay)
[Dashboard Lộ trình học (Modules 1 -> 5)]
       │
       ▼ (Chọn 1 bài học)
[Không gian Luyện tập (Practice Workspace)]
  ├── Khu vực 1 (Trên/Trái): Hướng dẫn kỹ thuật từng bước (Hình ảnh minh họa + Audio mẫu ngắn)
  ├── Khu vực 2 (Chính/Dưới): Bản nhạc tương tác (Sheet + Tab) + Bộ điều khiển (Play/Pause, Tempo, Loop)
  └── Thanh công cụ nổi (Floating Bar): [Tuner] | [Metronome] | [Hoàn thành bài]

```

### 4.2. Kiến trúc kỹ thuật đề xuất (Tech Stack tối ưu cho tốc độ MVP)

* **Frontend:** Next.js (React) + Tailwind CSS (xây dựng UI nhanh, tối ưu SEO, tải trang tĩnh cực nhanh).

* **Render Bản nhạc & Xử lý Âm thanh:**

  * **AlphaTab** hoặc **OSMD (OpenSheetMusicDisplay):** Thư viện mã nguồn mở chuyên dụng để render file Guitar Pro (`.gp`, `.gpx`) hoặc MusicXML thành khuông nhạc + Tab tương tác, tích hợp sẵn trình phát SoundFont/MIDI và con trỏ chạy theo nhịp.

  * **Pitchy / Web Audio API:** Bắt tần số âm thanh từ micro cho tính năng Tuner hoàn toàn ở phía Client (trình duyệt), không tốn tài nguyên Server.

* **Backend & Database (BaaS):** Supabase hoặc Firebase:

  * **Auth:** Quản lý đăng nhập Email/Google.

  * **Database (PostgreSQL/Firestore):** Lưu cấu trúc bài học, nội dung Markdown và tiến độ học viên.

  * **Storage:** Lưu trữ hình ảnh minh họa kỹ thuật (SVG/WebP), file âm thanh mẫu ngắn và file bản nhạc (`.musicxml` / `.gp`).

### 4.3. Thiết kế Cơ sở dữ liệu tối giản (ERD)

* **`users`**

  * `id` (UUID, PK)

  * `email` (String, Unique)

  * `full_name` (String)

  * `created_at` (Timestamp)

* **`lessons`**

  * `id` (UUID, PK)

  * `module_number` (Integer) — *Ví dụ: 1 (Tư thế), 2 (Dây buông)...*

  * `order_index` (Integer) — *Thứ tự bài học trong module*

  * `title` (String)

  * `content_markdown` (Text) — *Nội dung hướng dẫn kèm link ảnh minh họa & audio mẫu*

  * `sheet_file_url` (String) — *Đường dẫn file MusicXML/GuitarPro*

  * `default_bpm` (Integer) — *Nhịp độ chuẩn của bài*

* **`user_progress`**

  * `id` (UUID, PK)

  * `user_id` (UUID, FK -> `users.id`)

  * `lesson_id` (UUID, FK -> `lessons.id`)

  * `is_completed` (Boolean)

  * `last_practiced_at` (Timestamp)

## 5. Definition of Done (DoD) cho mỗi Sprint

Một User Story chỉ được xem là hoàn thành (Done) khi thỏa mãn đầy đủ các điều kiện sau:

1. Code đã được review và merge vào nhánh `staging`.

2. Đáp ứng 100% Acceptance Criteria của Story đó.

3. Đã kiểm thử thực tế với đàn guitar thật (đặc biệt kiểm tra độ nhạy của Tuner và âm lượng Metronome khi phát qua loa thiết bị).

4. Giao diện hiển thị chuẩn xác trên màn hình Tablet (iPad) và Laptop ở trình duyệt Chrome và Safari, không có lỗi nghiêm trọng (Critical/Blocker bugs).