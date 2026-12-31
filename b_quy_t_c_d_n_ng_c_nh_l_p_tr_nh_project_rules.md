# BỘ QUY TẮC DỰ ÁN & NGỮ CẢNH LẬP TRÌNH (PROJECT_RULES)

**Dự án:** Website MVP Học Guitar Cổ Điển cho Người Mới Bắt Đầu
**Mục đích:** Làm file cấu hình ngữ cảnh gốc (`.cursorrules` / `CLAUDE.md` / `PROJECT_RULES.md`) giúp giữ sự nhất quán về kiến trúc, hiệu năng âm thanh và giao diện trong suốt quá trình phát triển.

---

## 1. Cấu trúc Thư mục Chuẩn (Feature-Based Architecture)

Sử dụng Next.js App Router kết hợp tổ chức theo tính năng (`src/features/`) để tách biệt logic âm thanh phức tạp khỏi giao diện hiển thị:

```text
src/
├── app/                          # Next.js App Router (Pages & Layouts)
│   ├── (auth)/login/page.tsx     # Đăng nhập / Đăng ký
│   ├── dashboard/page.tsx        # Lộ trình học tập (Modules)
│   ├── lessons/[id]/page.tsx     # Không gian luyện tập (Practice Workspace)
│   └── layout.tsx                # Root layout (Font, Global Providers)
├── components/                   # UI Components dùng chung (Button, Drawer, Skeleton)
│   └── ui/
├── features/                     # Các module tính năng cốt lõi
│   ├── lessons/                  # Hiển thị bước hướng dẫn hình ảnh & audio mẫu
│   ├── sheet-player/             # Wrapper tích hợp AlphaTab, con trỏ & Loop
│   ├── tuner/                    # Web Audio Tuner + thuật toán Pitchy
│   └── metronome/                # Metronome chính xác cao (Lookahead Scheduler)
├── lib/                          # Cấu hình thư viện bên thứ ba
│   ├── supabase/                 # Supabase Client (Server & Browser)
│   └── audio/                    # Tiện ích quản lý AudioContext an toàn
├── stores/                       # Zustand global stores
│   └── usePracticeStore.ts       # Quản lý trạng thái luyện tập đồng bộ
└── types/                        # Định nghĩa TypeScript interfaces (Database, Audio)
```

---

## 2. Quy tắc Bắt buộc về Web Audio API & Âm thanh (Audio Rules)

1. **Quản lý vòng đời `AudioContext`:**
   * **KHÔNG BAO GIỜ** khởi tạo `new AudioContext()` ở cấp độ module hoặc ngay khi component mount (`useEffect` lúc load trang) để tránh lỗi bị trình duyệt chặn Autoplay (đặc biệt trên Safari/iOS).
   * Chỉ khởi tạo hoặc gọi `audioContext.resume()` bên trong trình xử lý sự kiện tương tác trực tiếp của người dùng (`onClick`, `onKeyDown`).
2. **Chống rò rỉ tài nguyên (Cleanup):**
   * Mọi hook sử dụng Micro (`useTuner`) hoặc bộ đếm thời gian (`useMetronome`) **bắt buộc** phải có hàm cleanup trong `useEffect` để dừng toàn bộ `MediaStreamTrack` (`track.stop()`), ngắt kết nối các `AudioNode` và đóng `AudioContext` khi component unmount.
3. **Độ chính xác nhịp điệu:**
   * **TUYỆT ĐỐI KHÔNG** dùng `setInterval` hoặc `setTimeout` thông thường để kích hoạt trực tiếp âm thanh Metronome. Phải sử dụng đồng hồ phần cứng `audioContext.currentTime` theo kỹ thuật Lookahead Scheduler đã đặc tả trong `ARCHITECTURE.md`.
4. **Độc quyền nguồn phát (Audio Exclusivity):**
   * Khi trình phát bản nhạc (`AlphaTab`) chuyển sang trạng thái `isPlaying = true`, tự động dừng `Metronome` và đóng `Tuner` (nếu đang mở) để tránh xung đột âm thanh và micro thu nhầm tiếng loa ngoài.

---

## 3. Quy tắc Tích hợp AlphaTab (Sheet Music Engine)

1. **Client-Side Rendering Only:**
   * Thư viện `AlphaTab` phụ thuộc vào DOM và Web Workers của trình duyệt. Luôn bọc component `SheetPlayer` bằng `next/dynamic` với tùy chọn `{ ssr: false }`.
2. **Tránh Re-render làm mất trạng thái bản nhạc:**
   * Instance của `AlphaTabApi` phải được lưu trong `useRef` (không lưu trong `useState`).
   * Việc thay đổi tốc độ (`playbackSpeed`) hoặc vùng lặp (`loopRange`) phải gọi trực tiếp API của AlphaTab (`api.playbackSpeed = ...`) thông qua `useEffect` riêng biệt, không khởi tạo lại toàn bộ khung render SVG.
3. **Tài nguyên tĩnh (SoundFont):**
   * File SoundFont (`.sf2`) và các file Worker của AlphaTab phải được đặt trong thư mục `public/alphatab/` để tải cục bộ nhanh nhất, tránh lỗi CORS.

---

## 4. Quy chuẩn Code & Giao diện (Coding & UI Standards)

* **TypeScript Strict Mode:** Bật `"strict": true`. Cấm sử dụng `any`; định nghĩa rõ kiểu dữ liệu cho JSONB `steps_content` của bài học và các sự kiện của AlphaTab.
* **Tuân thủ Design Tokens (`UI_SPEC.md`):**
  * Nền chính sử dụng màu giấy ấm (`#FAF8F5`), vùng khuông nhạc nền trắng (`#FFFFFF`), con trỏ/điểm nhấn màu hổ phách (`#D97706`).
  * Các thông số thay đổi liên tục (BPM, tần số Hz, số ô nhịp) bắt buộc dùng class `font-mono tabular-nums` để chống giật khung hình.
* **Kích thước vùng chạm (Accessibility):**
  * Mọi nút điều khiển trên màn hình luyện tập (Play/Pause, Tempo, Tuner, Metronome) phải có kích thước tối thiểu `44x44px` (`min-h-[44px] min-w-[44px]`) để người tập dễ bấm trên iPad đặt trên giá nhạc.
* **Quản lý dữ liệu Server:**
  * Sử dụng Server Components của Next.js để fetch dữ liệu danh sách bài học (`lessons`) từ Supabase nhằm tối ưu tốc độ tải trang ban đầu (< 1.5s). Chỉ dùng Client Components cho phần tương tác bản nhạc và cập nhật tiến độ (`user_progress`).

---

## 5. Quy trình Git & Kiểm thử Trước Khi Commit

1. **Nhánh làm việc:** Tạo nhánh theo mã User Story trong SRS (ví dụ: `feat/us-04-web-audio-tuner`, `feat/us-06-sheet-player`).
2. **Checklist trước khi hoàn thành tính năng:**
   * Đã chạy `npm run type-check` và `npm run lint` không có cảnh báo lỗi.
   * Đã kiểm tra giải phóng Micro (đèn báo ghi âm trên tab trình duyệt tắt hẳn sau khi đóng Tuner).
   * Đã test responsive ở hai kích thước chuẩn: Laptop (`1280x800`) và Tablet ngang (`1024x768`).