---
name: xnk-demurrage-detention-container
description: >-
  Kích hoạt khi: Khi đàm phán booking với hãng tàu/Forwarder cho lô hàng nhập khẩu hoặc xuất khẩu (đặc biệt hàng có kiểm tra chuyên ngành lâu). Kiểm soát định mức ngày miễn phí lưu bãi tại cảng (DEM), lưu vỏ container tại kho (DET) và lưu bãi cảng (Storage), quy trình xin gia hạn Free Time và xử lý tối ưu để tránh chi phí phạt lũy tiến. Đầu ra: Bảng theo dõi hạn DEM/DET/Storage (Countdown Tracker) cho từng lô hàng.
---

# Quản trị thời gian lưu container (DEM/DET) và tránh phí phạt cảng

> **Nhóm chuyên môn:** Xuất Nhập Khẩu, Hải quan & Logistics | **Repository:** `vbc-official/xnk-demurrage-detention-container`

## 1. Khi nào kích hoạt
- Khi đàm phán booking với hãng tàu/Forwarder cho lô hàng nhập khẩu hoặc xuất khẩu (đặc biệt hàng có kiểm tra chuyên ngành lâu).
- Khi lô hàng bị vướng thông quan, luồng Đỏ hoặc trễ lịch tàu có nguy cơ vượt quá số ngày miễn phí (Free Time).
- Khi cần tính toán phương án rút ruột hàng tại cảng hay kéo nguyên container về kho.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Biểu phí DEM/DET và Quy định thời gian miễn phí tiêu chuẩn của từng hãng tàu (Maersk, MSC, CMA-CGM, COSCO, ONE, Evergreen...).
- Biểu giá dịch vụ lưu bãi, lưu kho của Cảng (Tân Cảng Cát Lái, Hải Phòng, Cái Mép...).
- Quy định về cược container (Container Deposit) và hoàn cược khi trả vỏ rỗng.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin lịch trình tàu (ETA/ETD)** | Ngày tàu cập cảng thực tế (ATA) hoặc ngày hạ bãi chờ xuất. |
| **Loại container & số lượng** | 20DC, 40DC, 40HC, hay container lạnh (Reefer - phí cắm điện và lưu cont rất cao). |
| **Chính sách Free Time trên Booking/Arrival Notice** | Số ngày miễn DEM, DET (hoặc gộp Combined DEM/DET) tại cảng đến/cảng đi. |
| **Tiến độ thông quan & năng lực rút hàng** | Thời gian dự kiến hoàn tất kiểm tra chuyên ngành, lấy hàng và trả vỏ rỗng. |

## 4. Quy trình thực hiện từng bước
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

## 5. Công thức & Quy tắc kiểm soát
- Biểu phí DEM/DET luôn tính theo BẬC THANG LŨY TIẾN (ví dụ: ngày 1-5 giá X USD/ngày, ngày 6-10 giá 2X USD/ngày, từ ngày 11 giá 3X USD/ngày).
- Phí DEM/DET với container lạnh (Reefer) hoặc container đặc biệt (Open Top, Flat Rack) thường cao gấp 2-4 lần container khô (Dry).
- Combined DEM/DET có lợi hơn tách rời vì tổng số ngày được dùng linh hoạt giữa lưu cảng và lưu ngoài cảng.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Nhầm lẫn giữa DEM của hãng tàu và phí lưu bãi (Storage) của cảng, dẫn đến dự toán thiếu chi phí.
- [!] Đợi hàng về đến cảng rồi mới xin gia hạn Free Time (lúc này hãng tàu gần như không duyệt hoặc chỉ giảm rất ít).
- [!] Quên làm thủ tục hoàn tiền cược container (Container Deposit) sau khi trả vỏ rỗng đúng hạn.

### Checklist đầu ra bắt buộc
- [ ] Bảng theo dõi hạn DEM/DET/Storage (Countdown Tracker) cho từng lô hàng.
- [ ] Mẫu email đàm phán xin gia hạn Free Time gửi hãng tàu/Forwarder.
- [ ] Bảng so sánh chi phí giữ container tại cảng vs kéo về kho bảo quản.
- [ ] Checklist trả vỏ rỗng tại Depot và thu hồi tiền cược container.
