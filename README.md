# Quản trị thời gian lưu container (DEM/DET) và tránh phí phạt cảng

> **Nhóm chuyên môn:** Xuất Nhập Khẩu, Hải quan & Logistics | **Kho độc lập:** `vbc-official/xnk-demurrage-detention-container` | **Giấy phép:** MIT

Kiểm soát định mức ngày miễn phí lưu bãi tại cảng (DEM), lưu vỏ container tại kho (DET) và lưu bãi cảng (Storage), quy trình xin gia hạn Free Time và xử lý tối ưu để tránh chi phí phạt lũy tiến.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quản trị thời gian lưu container (DEM/DET) và tránh phí phạt cảng** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi đàm phán booking với hãng tàu/Forwarder cho lô hàng nhập khẩu hoặc xuất khẩu (đặc biệt hàng có kiểm tra chuyên ngành lâu).
- Khi lô hàng bị vướng thông quan, luồng Đỏ hoặc trễ lịch tàu có nguy cơ vượt quá số ngày miễn phí (Free Time).
- Khi cần tính toán phương án rút ruột hàng tại cảng hay kéo nguyên container về kho.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `xnk-demurrage-detention-container` để thực hiện: Quản trị thời gian lưu container (DEM/DET) và tránh phí phạt cảng."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quản trị thời gian lưu container (DEM/DET) và tránh phí phạt cảng."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quản trị thời gian lưu container (DEM/DET) và tránh phí phạt cảng."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Biểu phí DEM/DET và Quy định thời gian miễn phí tiêu chuẩn của từng hãng tàu (Maersk, MSC, CMA-CGM, COSCO, ONE, Evergreen...).
- Biểu giá dịch vụ lưu bãi, lưu kho của Cảng (Tân Cảng Cát Lái, Hải Phòng, Cái Mép...).
- Quy định về cược container (Container Deposit) và hoàn cược khi trả vỏ rỗng.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin lịch trình tàu (ETA/ETD)** | Ngày tàu cập cảng thực tế (ATA) hoặc ngày hạ bãi chờ xuất. |
| **Loại container & số lượng** | 20DC, 40DC, 40HC, hay container lạnh (Reefer - phí cắm điện và lưu cont rất cao). |
| **Chính sách Free Time trên Booking/Arrival Notice** | Số ngày miễn DEM, DET (hoặc gộp Combined DEM/DET) tại cảng đến/cảng đi. |
| **Tiến độ thông quan & năng lực rút hàng** | Thời gian dự kiến hoàn tất kiểm tra chuyên ngành, lấy hàng và trả vỏ rỗng. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin lịch trình tàu (ETA/ETD)": "<Ngày tàu cập cảng thực tế (ATA) hoặc ngày hạ bãi>",
  "Loại container & số lượng": "<20DC, 40DC, 40HC, hay container lạnh (Reefer - p>",
  "Chính sách Free Time trên Booking/Arrival Notice": "<Số ngày miễn DEM, DET (hoặc gộp Combined DEM/DET>",
  "Tiến độ thông quan & năng lực rút hàng": "<Thời gian dự kiến hoàn tất kiểm tra chuyên ngành>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân biệt rõ 3 loại phí lưu giữ: DEM, DET và Storage
  - DEM (Demurrage): Phí hãng tàu thu khi container đầy nằm tại bãi cảng quá hạn.
  - DET (Detention): Phí hãng tàu thu khi khách hàng giữ vỏ container ở ngoài cảng (từ lúc lấy cont ra khỏi cảng đến khi trả vỏ rỗng về depot) quá hạn.
  - Storage: Phí cảng thu trực tiếp cho việc sử dụng diện tích bãi cảng (khác với DEM của hãng tàu).

### Bước 2: Đàm phán xin thêm Free Time trước khi tàu chạy
  - Đối với hàng nhập có kiểm tra chuyên ngành hoặc hàng nhiều container, yêu cầu Forwarder/hãng tàu cấp tối thiểu 10-14 ngày Combined DEM/DET (hoặc 7 ngày DEM + 7 ngày DET) ngay trên Booking.
  - Yêu cầu xác nhận chính sách Free Time bằng văn bản hoặc ghi rõ trên Booking Confirmation để làm căn cứ đối soát khi tàu cập cảng.

### Bước 3: Lập bảng theo dõi đếm ngược (Countdown) từ ngày tàu cập (ATA)
  - Ghi nhận ngày bắt đầu tính DEM (thường là ngày tàu cập hoặc ngày dỡ hàng xong) và ngày hết hạn miễn phí (Last Free Day).
  - Thiết lập cảnh báo trước 48 giờ khi sắp hết hạn DEM để thúc đẩy thông quan hoặc xin Mang hàng về bảo quản.

### Bước 4: Tối ưu phương án rút hàng và trả vỏ rỗng
  - Nếu kẹt thông quan tại cảng quá lâu với hàng rời/hàng không cần nguyên seal, cân nhắc phương án rút ruột sang xe tải tại cảng (nếu được phép) để giải phóng vỏ cont.
  - Kiểm tra đúng Depot chỉ định trả vỏ rỗng trên Lệnh hạ rỗng, vệ sinh sạch sẽ và chụp ảnh vỏ trước khi giao để tránh bị phạt phí sửa chữa/vệ sinh vô lý.

### Bước 5: Quyết toán phí phát sinh và thu hồi tiền cược container
  - Đối chiếu hóa đơn DEM/DET/Storage của hãng tàu và cảng trước khi thanh toán để tránh tính trùng ngày lễ hoặc sai mức bậc thang.
  - Nộp phiếu hạ rỗng (EIR) và biên lai cược vỏ để làm thủ tục hoàn tiền Container Deposit đúng hạn.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Biểu phí DEM/DET luôn tính theo BẬC THANG LŨY TIẾN (ví dụ: ngày 1-5 giá X USD/ngày, ngày 6-10 giá 2X USD/ngày, từ ngày 11 giá 3X USD/ngày).
- Phí DEM/DET với container lạnh (Reefer) hoặc container đặc biệt (Open Top, Flat Rack) thường cao gấp 2-4 lần container khô (Dry).
- Combined DEM/DET có lợi hơn tách rời vì tổng số ngày được dùng linh hoạt giữa lưu cảng và lưu ngoài cảng.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nhầm lẫn giữa DEM của hãng tàu và phí lưu bãi (Storage) của cảng, dẫn đến dự toán thiếu chi phí.
- [!] Đợi hàng về đến cảng rồi mới xin gia hạn Free Time (lúc này hãng tàu gần như không duyệt hoặc chỉ giảm rất ít).
- [!] Quên làm thủ tục hoàn tiền cược container (Container Deposit) sau khi trả vỏ rỗng đúng hạn.

### Checklist đầu ra bắt buộc
- [ ] Bảng theo dõi hạn DEM/DET/Storage (Countdown Tracker) cho từng lô hàng.
- [ ] Mẫu email đàm phán xin gia hạn Free Time gửi hãng tàu/Forwarder.
- [ ] Bảng so sánh chi phí giữ container tại cảng vs kéo về kho bảo quản.
- [ ] Checklist trả vỏ rỗng tại Depot và thu hồi tiền cược container.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/xnk-demurrage-detention-container.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\xnk-demurrage-detention-container` (Windows) hoặc `~/.gemini/config/plugins/xnk-demurrage-detention-container` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/xnk-demurrage-detention-container/` vào `.agents/skills/xnk-demurrage-detention-container` hoặc `.claude/skills/xnk-demurrage-detention-container`.

### Cấu trúc tệp trong Repository
```text
xnk-demurrage-detention-container/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/xnk-demurrage-detention-container/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
