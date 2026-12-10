# Bài tập thực hành: Hệ thống Đăng ký môn học (Publish - Subscribe với RabbitMQ)

### Câu 1: Đăng ký 1 môn - Cả 3 bên có đều nhận được không? Vì sao?
- **Trả lời:** Có, cả 3 dịch vụ (Email, Học phí, Thời khóa biểu) đều nhận được thông báo cùng lúc
- **Giải thích:** Vì Đăng ký gửi tin lên Exchange kiểu `fanout`, mỗi dịch vụ tạo một hàng đợi (`queue`) riêng gắn (`bind`) vào Exchange này nên RabbitMQ tự động nhân bản tin nhắn gửi tới cả 3 bên

---

### Câu 2: Nếu cả 3 chương trình cùng đọc 1 hàng đợi thì chuyện gì xảy ra?
- **Trả lời:** Mỗi thông báo chỉ được giao cho duy nhất 1 trong 3 chương trình theo cơ chế chia đều vòng tròn (Round-Robin)
- **Giải thích:** Vì một tin nhắn sau khi được một Consumer lấy ra và xác nhận (`ack`) sẽ bị RabbitMQ xóa khỏi hàng đợi nên hai chương trình còn lại không còn tin để nhận

---

### Câu 3: Tắt Học phí, đăng ký 5 môn rồi bật lại - Có nhận đủ 5 không? Làm sao để tin nhắn không mất khi tắt chương trình nhận?
- **Trả lời:** Có, khi bật lại chương trình Học phí nhận đủ cả 5 thông báo
- **Giải thích:** Để không mất tin nhắn cần cấu hình 3 yếu tố: hàng đợi bền vững (`queue durable=True`), lưu tin nhắn xuống ổ cứng (`delivery_mode=2`), và xác nhận thủ công (`manual ack`) để chỉ xóa tin sau khi xử lý xong

---

### Câu 4: Thêm chương trình Thống kê sĩ số - Có phải sửa chương trình Đăng ký không?
- **Trả lời:** Không cần sửa code hay khởi động lại chương trình Đăng ký
- **Giải thích:** Vì bên gửi hoàn toàn độc lập với bên nhận; chỉ cần tạo hàng đợi mới (`queue_thong_ke`) và bind vào Exchange `dang_ky_mon` là tự động nhận được sự kiện

---

### Câu 5: Gửi lại thông báo 2 lần - Học phí có bị cộng 2 lần không? Làm sao tránh?
- **Trả lời:** Không bị cộng 2 lần
- **Giải thích:** Để tránh cộng đúp, chương trình Học phí xử lý lũy đẳng (Idempotent) bằng cách gắn mã định danh riêng (`ma_thong_bao`) cho mỗi tin nhắn và lưu danh sách mã đã xử lý; nếu gặp lại mã cũ thì bỏ qua không cộng tiền và chỉ gửi `ack`
