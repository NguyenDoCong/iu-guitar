# ĐẶC TẢ GIAO DIỆN NGƯỜI DÙNG & WIREFRAME (UI_SPEC)

**Dự án:** Website MVP Học Guitar Cổ Điển cho Người Mới Bắt Đầu  
**Mục tiêu thiết kế:** Tối ưu khả năng đọc bản nhạc ở khoảng cách đặt thiết bị trên giá nhạc (60cm – 90cm), giảm mỏi mắt, thao tác điều khiển lớn và dễ chạm khi đang cầm đàn.

---

## 1. Design Tokens (Hệ thống nhận diện cơ bản)

### 1.1. Bảng màu (Color Palette)
*Ưu tiên tông màu giấy nhạc ấm (Warm Paper) kết hợp màu gỗ trầm của đàn guitar cổ điển để người dùng có thể nhìn màn hình liên tục 30–45 phút mà không bị lóa.*

* **Nền chính (Background Primary):** `#FAF8F5` (Trắng ngà ấm - mô phỏng màu giấy in bản nhạc).
* **Nền thẻ / Khung khuông nhạc (Surface):** `#FFFFFF` (Trắng tinh - tạo độ tương phản tối đa cho các dòng kẻ khuông nhạc và số Tab).
* **Màu chủ đạo (Primary Brand):** `#8B4513` (Nâu gỗ Tuyết tùng / Rosewood - dùng cho nút hành động chính, thanh tiến độ).
* **Màu nhấn tương tác (Accent / Active Cursor):** `#D97706` (Hổ phách - dùng cho con trỏ chạy nốt nhạc, vùng khoanh Loop và trạng thái "Chuẩn dây" trên Tuner).
* **Chữ chính (Text Primary):** `#1E293B` (Xám than đậm - dễ đọc hơn màu đen tuyệt đối `#000000`).
* **Chữ phụ (Text Secondary):** `#64748B` (Xám trung tính - dùng cho chú thích số ngón tay, mô tả phụ).
* **Trạng thái phản hồi (Semantic):**
  * Chuẩn dây / Hoàn thành: `#16A34A` (Xanh lá dịu)
  * Lệch dây (Cao/Thấp): `#DC2626` (Đỏ san hô)

### 1.2. Kiểu chữ (Typography)
* **Font tiêu đề & nội dung:** `Inter` hoặc `Plus Jakarta Sans` (rõ ràng, hiện đại, hỗ trợ tiếng Việt đầy đủ).
* **Font thông số kỹ thuật (BPM, Tuner Hz, Số ô nhịp):** `JetBrains Mono` (dạng monospace giúp các con số không bị nhảy giật khi tần số Tuner thay đổi liên tục).
* **Kích thước tối thiểu:** Nội dung hướng dẫn tối thiểu `16px` (`1rem`), nhãn nút điều khiển tối thiểu `14px` với vùng bấm (`padding`) tối thiểu `44x44px` để dễ chạm trên iPad/Tablet.

---

## 2. Wireframe Các Màn Hình Cốt Lõi (ASCII Layout)

### 2.1. Màn hình 1: Dashboard Lộ trình học (`/dashboard`)
*Giúp người mới thấy ngay mình đang ở đâu và bài tiếp theo cần tập là gì.*

```text
+-----------------------------------------------------------------------------+
| [Logo: ClassicGuitar]                     [Tiến độ: 3/12 bài]  [Avatar ▼]   |
+-----------------------------------------------------------------------------+
|                                                                             |
|  Tiếp tục bài đang tập:                                                     |
|  +-----------------------------------------------------------------------+  |
|  | Module 2 • Bài 4: Kỹ thuật gảy dây ép (Apoyando) với ngón i và m      |  |
|  | [====================================>               ]  Đang thực hiện |  |
|  |                                                [ Tiếp tục luyện tập ->]  |  |
|  +-----------------------------------------------------------------------+  |
|                                                                             |
|  Lộ trình học tập (Từ cơ bản đến bản nhạc đầu tiên)                         |
|                                                                             |
|  ▼ Module 1: Làm quen & Tư thế chuẩn (Hoàn thành 2/2)                       |
|    [✓] Bài 1: Tư thế ngồi cổ điển & cách đặt đàn lên đùi trái                |
|    [✓] Bài 2: Tên gọi 6 dây đàn & ký hiệu ngón tay (p, i, m, a)             |
|                                                                             |
|  ▼ Module 2: Kỹ thuật tay phải trên dây buông (Đang học 1/3)                |
|    [✓] Bài 3: Cách đặt ngón cái (p) trên các dây trầm (E, A, D)             |
|    [●] Bài 4: Kỹ thuật gảy dây ép (Apoyando) với ngón i và m  <-- Đang học  |
|    [ ] Bài 5: Bài tập phối hợp p - i - m - a trên hợp âm rải                |
|                                                                             |
|  ▶ Module 3: Đọc nốt nhạc cơ bản trên ngăn 1 - 3 (0/4)                      |
|  ▶ Module 4: Tác phẩm thực hành đầu tiên - Romance de Amor (0/3)            |
+-----------------------------------------------------------------------------+
```

---

### 2.2. Màn hình 2: Không gian Luyện tập - Practice Workspace (`/lessons/[id]`)
*Màn hình quan trọng nhất. Chia bố cục 2 phần rõ rệt: Phần hướng dẫn tĩnh (có thể thu gọn sau khi đã hiểu) và Phần bản nhạc tương tác chiếm diện tích lớn nhất.*

```text
+-----------------------------------------------------------------------------+
| [<- Lộ trình]  Bài 4: Kỹ thuật gảy dây ép (Apoyando)    [✓ Đánh dấu xong]   |
+-----------------------------------------------------------------------------+
|  [▼ Thu gọn hướng dẫn]                                                      |
|  +-----------------------------------+-----------------------------------+  |
|  |  [ Hình minh họa SVG/WebP ]       |  Bước 1: Đặt ngón trỏ (i) vuông   |  |
|  |  Cận cảnh góc nghiêng ngón i, m   |  góc với dây số 1 (E4).           |  |
|  |  tựa vào dây số 2 sau khi gảy.    |  Bước 2: Gảy dứt khoát và để đầu  |  |
|  |                                   |  ngón tựa nghỉ lên dây số 2 (B3). |  |
|  |  [ ◀ Bước 1/3 ▶ ]  [🔊 Nghe mẫu] |  *Lưu ý: Không gồng cổ tay phải.   |  |
|  +-----------------------------------+-----------------------------------+  |
|                                                                             |
|  Bản nhạc thực hành (Khuông nhạc + Tab)                                     |
|  +-----------------------------------------------------------------------+  |
|  |  Tốc độ: [0.5x] [0.75x] [1.0x]   |  Lặp đoạn: [ Từ ô: 1 ] [ Đến: 4 ]  |  |
|  |  [ ▶ Phát / Tạm dừng ] [ ↺ Làm lại ]         [ Bật/Tắt Loop: OFF ]    |  |
|  +-----------------------------------------------------------------------+  |
|  |                                                                       |  |
|  |   4/4   |-------0-------0-------|-------0-------0-------|             |  |
|  |  -------|---1-------1-------1---|---0-------0-------0---|             |  |
|  |  -------|-----2-------2---------|-----1-------1---------|             |  |
|  |         ^ (Con trỏ màu hổ phách di chuyển mượt theo từng nốt)         |  |
|  |                                                                       |  |
|  |   TAB   |-------0-------0-------|-------0-------0-------|             |  |
|  |         |---1-------1-------1---|---0-------0-------0---|             |  |
|  |         |-----2-------2---------|-----1-------1---------|             |  |
|  +-----------------------------------------------------------------------+  |
|                                                                             |
|                     +-----------------------------------+                   |
|   (Floating Bar)    |  [ 🎸 Tuner ]  |  [ ⏱ Metronome ] |                   |
|                     +-----------------------------------+                   |
+-----------------------------------------------------------------------------+
```

---

### 2.3. Component Dạng Drawer / Modal: Công cụ Luyện tập Nổi
*Khi người dùng bấm vào `[ 🎸 Tuner ]` hoặc `[ ⏱ Metronome ]` ở thanh Floating Bar dưới đáy, một bảng điều khiển gọn nhẹ sẽ trượt lên (hoặc mở dạng thẻ nổi góc phải) mà **không làm mất vị trí bản nhạc đang xem**.*

#### A. Giao diện Web Audio Tuner
```text
+---------------------------------------+
|  Máy Lên Dây Đàn (Standard Tuning) [X]|
|                                       |
|        Thấp (-50)   0    Cao (+50)    |
|        [----|-------|----▲----|----]  |
|                                       |
|                  [ E2 ]               |
|               82.4 Hz (Chuẩn)         |
|                                       |
|  Chọn nhanh dây mẫu (Nghe tham chiếu):|
|   [E2]   [A2]   [D3]   [G3]   [B3] [E4]|
+---------------------------------------+
```

#### B. Giao diện Metronome
```text
+---------------------------------------+
|  Máy Đếm Nhịp (Metronome)          [X]|
|                                       |
|           [ ● ]  [ ○ ]  [ ○ ]  [ ○ ]  |  <-- Đèn nháy theo phách (Phách 1 nhấn)
|                                       |
|              [ - ]  72 BPM  [ + ]     |
|        [=======●================]     |
|                                       |
|  Loại nhịp:  [ 2/4 ]  [ 3/4 ]  [ 4/4 ]|
|              [  ▶ Bắt đầu đếm nhịp  ] |
+---------------------------------------+
```

---

## 3. Quy tắc Trải nghiệm & Trạng thái Giao diện (UI States)

1. **Chế độ Tập trung (Focus Mode):** Khi người dùng nhấn nút `Thu gọn hướng dẫn` ở màn hình Practice Workspace, khung bản nhạc tự động mở rộng chiều cao tối đa để hiển thị được nhiều dòng nhạc hơn, hạn chế việc phải cuộn trang khi hai tay đang bận cầm đàn.
2. **Phím tắt bàn phím (Keyboard Shortcuts cho Laptop):**
   * `Space`: Phát / Tạm dừng bản nhạc tương tác.
   * `R`: Quay lại đầu bài hoặc đầu đoạn Loop.
   * `M`: Bật / Tắt nhanh Metronome.
3. **Trạng thái Lỗi / Biên (Empty & Error States):**
   * **Từ chối quyền Micro (Tuner):** Hiển thị thông báo thân thiện hướng dẫn cách mở khóa biểu tượng ổ khóa trên thanh địa chỉ trình duyệt, đồng thời vẫn cho phép bấm vào 6 nút `[E2] - [E4]` để nghe âm thanh mẫu lên dây bằng tai.
   * **Đang tải bản nhạc (Loading):** Hiển thị khung xương (Skeleton loader) mô phỏng 5 dòng kẻ khuông nhạc để tránh giật bố cục (Layout Shift).