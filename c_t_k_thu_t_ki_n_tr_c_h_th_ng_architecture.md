# ĐẶC TẢ KỸ THUẬT & KIẾN TRÚC HỆ THỐNG (ARCHITECTURE)

**Dự án:** Website MVP Học Guitar Cổ Điển cho Người Mới Bắt Đầu  
**Tech Stack cốt lõi:** Next.js (App Router) + TypeScript + Tailwind CSS + Supabase + AlphaTab + Web Audio API

---

## 1. Kiến trúc Tổng thể (System Architecture)

Hệ thống được thiết kế theo mô hình **Client-Heavy / Serverless BaaS** nhằm tối ưu chi phí vận hành và đạt độ trễ âm thanh thấp nhất (xử lý toàn bộ âm thanh và render bản nhạc ngay trên trình duyệt người dùng).

```
+-------------------------------------------------------------------+
|                     CLIENT (Next.js Browser)                      |
|                                                                   |
|  +-----------------------+  +-----------------+  +-------------+  |
|  | Sheet Music Engine    |  | Web Audio Tuner |  | Metronome   |  |
|  | (AlphaTab + SoundFont)|  | (Pitchy + Mic)  |  | (Lookahead) |  |
|  +-----------------------+  +-----------------+  +-------------+  |
|              ▲                       ▲                  ▲         |
|              |                       |                  |         |
|              +-----------------------+------------------+         |
|                                      |                            |
|                         [ Zustand Practice Store ]                |
+--------------------------------------|----------------------------+
                                       │ HTTPS / REST / Auth
                                       ▼
+-------------------------------------------------------------------+
|                    BACKEND AS A SERVICE (Supabase)                |
|                                                                   |
|  +----------------+   +--------------------+   +---------------+  |
|  | Supabase Auth  |   | PostgreSQL + RLS   |   | Cloud Storage |  |
|  | (Email/Google) |   | (Lessons/Progress) |   | (MusicXML/SVG)|  |
|  +----------------+   +--------------------+   +---------------+  |
+-------------------------------------------------------------------+
```

---

## 2. Thiết kế Cơ sở Dữ liệu & Bảo mật (PostgreSQL Schema & RLS)

Dưới đây là mã SQL chuẩn để khởi tạo Database và thiết lập **Row Level Security (RLS)** trên Supabase:

```sql
-- 1. Bảng lưu thông tin bài học
CREATE TABLE public.lessons (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    module_number INTEGER NOT NULL,
    module_title TEXT NOT NULL,
    order_index INTEGER NOT NULL,
    title TEXT NOT NULL,
    summary TEXT,
    -- Lưu mảng JSON các bước hướng dẫn: [{ "step": 1, "text": "...", "image_url": "...", "audio_url": "..." }]
    steps_content JSONB NOT NULL DEFAULT '[]'::jsonb,
    sheet_file_url TEXT, -- URL file .musicxml hoặc .gp trên Supabase Storage
    default_bpm INTEGER DEFAULT 70,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Index hỗ trợ truy vấn lộ trình theo thứ tự nhanh
CREATE INDEX idx_lessons_order ON public.lessons (module_number, order_index);

-- 2. Bảng lưu tiến độ học tập của người dùng
CREATE TABLE public.user_progress (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    lesson_id UUID NOT NULL REFERENCES public.lessons(id) ON DELETE CASCADE,
    is_completed BOOLEAN DEFAULT FALSE,
    last_practiced_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(user_id, lesson_id)
);

-- 3. Thiết lập bảo mật Row Level Security (RLS)
ALTER TABLE public.lessons ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.user_progress ENABLE ROW LEVEL SECURITY;

-- Ai cũng có thể đọc danh sách bài học (hoặc chỉ user đã đăng nhập)
CREATE POLICY "Cho phép đọc bài học công khai" 
ON public.lessons FOR SELECT USING (true);

-- Người dùng chỉ được xem và cập nhật tiến độ của chính mình
CREATE POLICY "Quản lý tiến độ cá nhân" 
ON public.user_progress FOR ALL 
USING (auth.uid() = user_id) 
WITH CHECK (auth.uid() = user_id);
```

---

## 3. Luồng Xử lý Âm thanh & Bản nhạc (Audio & Rendering Pipelines)

### 3.1. Trình phát Bản nhạc Tương tác (AlphaTab Engine)
* **Input:** File `.musicxml` hoặc `.gp` tải từ Supabase Storage + File âm thanh mẫu guitar cổ điển (`Acoustic_Nylon.sf2`).
* **Cơ chế hoạt động:**
  1. AlphaTab khởi tạo Web Worker để parse file bản nhạc và render thành định dạng SVG (khuông nhạc chuẩn + dòng Tab bên dưới) mà không làm đơ luồng UI chính.
  2. Khi người dùng đổi tốc độ (`0.5x`, `0.75x`, `1.0x`), thuộc tính `api.playbackSpeed` được cập nhật trực tiếp; bộ tổng hợp âm thanh tự động kéo giãn thời gian (Time-stretching) mà vẫn giữ nguyên cao độ nốt nhạc.
  3. **Chế độ Loop:** Gán `api.playbackRange = { startTick, endTick }` dựa trên số thứ tự ô nhịp đầu và cuối mà người dùng chọn.

### 3.2. Web Audio Tuner (Nhận diện tần số)
* **Luồng dữ liệu:** `navigator.mediaDevices.getUserMedia({ audio: true })` $\rightarrow$ `AudioContext` $\rightarrow$ `AnalyserNode` (FFT Size: `2048`) $\rightarrow$ Thư viện `Pitchy` (thuật toán McLeod Pitch Method).
* **Quy tắc giải phóng tài nguyên:** Khi đóng Drawer Tuner hoặc rời khỏi trang bài học, bắt buộc gọi `mediaStream.getTracks().forEach(track => track.stop())` và `audioContext.close()` để tắt biểu tượng ghi âm trên trình duyệt và tiết kiệm pin.

### 3.3. Metronome Độ chính xác cao (Lookahead Scheduler)
* **Vấn đề cần tránh:** Không dùng `setInterval` thuần túy của JavaScript để phát tiếng "tích-tắc" vì `setInterval` bị trễ khi trình duyệt bận render UI.
* **Giải pháp:** Sử dụng kỹ thuật **Chris Wilson's Lookahead Scheduler**: dùng `setInterval` (mỗi `25ms`) để kiểm tra đồng hồ phần cứng `audioContext.currentTime` và lên lịch phát `OscillatorNode` (tần số `1000Hz` cho phách mạnh đầu ô nhịp, `800Hz` cho phách nhẹ) trước `100ms`.

---

## 4. Quản lý Trạng thái Toàn cục (Client State - Zustand)

Tách biệt trạng thái luyện tập (`usePracticeStore`) để các component (Sheet Player, Floating Bar, Metronome) giao tiếp mượt mà mà không gây re-render toàn bộ khuông nhạc:

```typescript
interface PracticeState {
  // Trạng thái công cụ nổi
  activeTool: 'none' | 'tuner' | 'metronome';
  setActiveTool: (tool: 'none' | 'tuner' | 'metronome') => void;

  // Trạng thái bản nhạc
  isPlaying: boolean;
  playbackSpeed: 0.5 | 0.75 | 1.0;
  isLooping: boolean;
  loopRange: { startBar: number; endBar: number } | null;

  // Trạng thái Metronome (tự động đồng bộ BPM mặc định của bài học)
  bpm: number;
  timeSignature: '2/4' | '3/4' | '4/4';
  
  // Actions
  togglePlay: () => void;
  setPlaybackSpeed: (speed: 0.5 | 0.75 | 1.0) => void;
  setLoopRange: (startBar: number, endBar: number) => void;
  resetPracticeState: (defaultBpm: number) => void;
}
```

---

## 5. Xử lý Các Trường hợp Biên (Edge Cases)

1. **Chính sách Autoplay của trình duyệt (Safari / Chrome):** Trình duyệt chặn phát âm thanh nếu chưa có tương tác người dùng. Mọi `AudioContext` chỉ được khởi tạo hoặc gọi `audioContext.resume()` bên trong sự kiện `onClick` đầu tiên của người dùng (nhấn Play, mở Tuner hoặc bật Metronome).
2. **Xung đột âm thanh:** Khi người dùng bật `Play` bản nhạc tương tác, hệ thống tự động tạm dừng `Metronome` (nếu đang chạy) và ngược lại, tránh tình trạng hai nguồn nhịp chạy chồng chéo gây rối tai người tập.