# Nhận diện và giọng văn MTL

Bản đề xuất dựa trên hình ảnh và giao diện MTL đã sử dụng. Chủ thương hiệu cần duyệt trước khi áp dụng trên toàn hệ thống.

## 1. Dùng tên nào?

| Bối cảnh | Tên nên dùng | Chi tiết |
|---|---|---|
| Trang Giới thiệu của ứng dụng, tài liệu công nghệ | MTL Technology | Dùng làm tên hiển thị cho công nghệ. Khi đã giới thiệu tên đầy đủ, có thể viết ngắn là MTL. |
| Trang bán máy, phiếu tiếp nhận, video hướng dẫn khách hàng | Mỹ Tho Laptop | Có thể đi cùng “Tận tâm – Uy tín – Chất lượng” và đầu mối hỗ trợ theo dịch vụ. |
| Hóa đơn, hợp đồng | Đơn vị được cấu hình trong hệ thống nghiệp vụ | Tên thương hiệu chỉ phục vụ nhận diện. Giữ nguyên tên pháp lý và thông tin đã lưu trên chứng từ. |
| Một sản phẩm mới | Tên sản phẩm trước, đơn vị phát triển sau | Ví dụ cho trang giới thiệu ứng dụng là “MTL Diagnostic Tool” và dòng dưới “Phát triển bởi MTL Technology”. Xác nhận đơn vị phát triển trước khi công bố. |

**Định vị thử nghiệm.** Khách hàng cần biết máy nào phù hợp và khi gặp lỗi thì nên làm gì tiếp theo. Đội kỹ thuật cần giải thích rõ căn cứ, chi phí và lựa chọn. Với phần mềm, ưu tiên thao tác nhanh, thông tin dễ kiểm tra và nhất quán giữa các màn hình.

Khi duyệt định vị, chọn ba tình huống khách hàng thường gặp. Với mỗi tình huống, ghi điều khách cần, hành động cụ thể của MTL và một bằng chứng có thể công bố. Từ đó viết giới thiệu một câu, đoạn 50 từ và trang giới thiệu chi tiết. Chỉ dùng mốc thành lập, cam kết chất lượng và số liệu khách hàng khi có nguồn đúng thương hiệu.

## 2. Logo

| Mẫu lấy từ MTL-V2 | Cách dùng đề xuất |
|---|---|
| <img src="../assets/mtl-technology.png" width="168" alt="MTL Technology"> | [PNG công nghệ](../assets/mtl-technology.png) có chữ đỏ, bóng hồng và chữ TECHNOLOGY đen. Bảo toàn cả ba thành phần. |
| <img src="../assets/my-tho-laptop.png" width="168" alt="Mỹ Tho Laptop"> | [PNG bán lẻ](../assets/my-tho-laptop.png) có khung laptop, tên cửa hàng và đuôi .vn. Dùng nguyên bản cho đến khi có biến thể được duyệt. |

- Giữ tỷ lệ, dùng `object-fit: contain` và nền trắng để đọc rõ phần chữ đen. Trên nền tối, đặt logo trong một vùng trắng. Không tự đảo màu hoặc ghép hai logo thành một.
- Thử khoảng trống quanh hình nhìn thấy bằng 1/4 chiều cao chữ M. Thử logo đầy đủ ở chiều rộng 144 px trên web và 30 mm trên giấy. Đây là kích thước thử nghiệm. Nếu mất nét hoặc chữ khó đọc, tăng kích thước.
- Với favicon 16–32 px và biểu tượng ứng dụng, yêu cầu biến thể rút gọn được duyệt. Dùng tên dạng chữ khi chưa có mẫu phù hợp. Không nén logo nhiều chữ vào ô nhỏ.
- Tìm SVG gốc từ người thiết kế, bản đơn sắc, âm bản và quy cách in thử trước khi đưa vào bộ chuẩn. Giữ nguyên tệp nguồn và lưu mã kiểm tra, kích thước, xuất xứ, phạm vi sử dụng. Không suy ra mã màu in từ ảnh màn hình khi chưa in thử.

## 3. Bảng màu

![Bảng màu lấy từ hồ sơ](bang-mau.svg)

Hàng trên là các màu thường gặp trong vùng ảnh không trong suốt của hai PNG. Hàng dưới là lựa chọn cho giao diện. Màu đỏ của logo công nghệ khi đặt cạnh chữ trắng đạt 3,90 trên 1. Màu nút chính hiện tại đạt 5,48 trên 1. Đó là lý do tách màu thương hiệu khỏi màu nút.

| Vai trò trong dữ liệu | Cách dùng |
|---|---|
| `technologyRed`, `technologyShadow`, `retailRed`, `black`, `white` | Mẫu đối chiếu logo. Không dùng bộ lọc để nhuộm lại ảnh. |
| `primary` | Một thao tác quan trọng trên mỗi vùng, chẳng hạn “Lưu phiếu”. |
| `money` | Tổng tiền, giá bán. Thêm nhãn và đơn vị. Tránh dùng màu tiền để suy ra còn nợ hay đã thu. |
| `ink`, `muted`, `link` | Tên khách hàng đậm, chú thích dịu hơn, số điện thoại có thể bấm dùng màu liên kết và gạch chân. |
| `surface`, `canvas`, `line` | Nền thẻ, nền trang và đường phân cách. Viền nhạt chỉ để phân nhóm. Dùng màu tương phản rõ cho tiêu điểm bàn phím. |
| `success`, `warning` | Luôn có nhãn như “Đã thu đủ” hay “Còn phải thu”. Hình thức thu tiền là một trường khác. |

Đề xuất dùng nền sáng làm chủ đạo. Giữ nhiều khoảng trắng để màu đỏ tập trung vào logo, giá hoặc hành động chính. Với chế độ tối, giữ thiết lập hiện hữu của ứng dụng đến khi có bảng màu tối đã kiểm tra.

## 4. Chữ, hình ảnh và nội dung

- **Kiểu chữ.** Ưu tiên Roboto, dự phòng Arial và sans-serif. Dùng 16 px cho nội dung, 13 px cho chú thích, 24 px cho tiêu đề mục và 36 px cho tiêu đề lớn. Kiểm tra dấu trong “Mỹ Tho”, “kỹ thuật”, “Đồng Tháp”. Dùng chữ số thẳng cột cho giá và tổng tiền. Bộ này chưa phân phối tệp phông.
- **Bố cục.** Bo góc 8 px, dùng khoảng cách 4, 8, 12, 16, 24 và 32 px. Dành vùng thoáng quanh tên máy, giá và nút liên hệ. Thiết kế bản in riêng, thử đen trắng và tránh phụ thuộc màu để truyền đạt trạng thái.
- **Ảnh.** Dùng ảnh máy thật trên nền gọn. Chụp toàn máy, cổng kết nối và tình trạng thực tế. Trước khi đăng, kiểm tra số sê-ri, tem khách, màn hình, thông báo và dữ liệu ẩn trong ảnh.
- **Mẫu kênh.** Thử bài vuông 1080 × 1080 với một lợi ích chính, một ảnh và một hành động. Với video dọc 1080 × 1920, mở bằng vấn đề thực tế, quay thao tác, cho thấy kết quả rồi mời liên hệ. Giữ phụ đề khỏi vùng nút của nền tảng.

| Tình huống | Lời mẫu đề xuất |
|---|---|
| Tư vấn mua máy | “Bạn thường mở bao nhiêu tab và dùng phần mềm nào mỗi ngày? Gửi thêm ngân sách để mình chọn cấu hình phù hợp.” |
| Tiếp nhận sửa chữa | “Máy có lên đèn khi cắm sạc không? Bạn gửi giúp mình tên máy và ảnh đèn báo để kỹ thuật viên kiểm tra bước đầu.” |
| Video kiến thức | “Máy chậm khi mở nhiều tab? Mở Task Manager, vào Performance rồi xem mục Memory trước khi quyết định nâng RAM.” |

Nội dung có thể dùng lại nằm trong `content` của [hồ sơ](../data/mtl.json). Giá, tình trạng hàng và thời hạn bảo hành phải đến từ nguồn nghiệp vụ đúng sản phẩm. Khi thiếu thông tin, đề nghị kiểm tra thay vì đoán.

## 5. Nguồn và phạm vi xác minh

- [Logo MTL Technology](https://github.com/quangthai87vn/MTL-V2/blob/ad3ac8a2714ded4e3519392d20e61f262f4bceab/APP.MTL/wwwroot/Images/logo.png) và [logo Mỹ Tho Laptop](https://github.com/quangthai87vn/MTL-V2/blob/ad3ac8a2714ded4e3519392d20e61f262f4bceab/APP.MTL/wwwroot/Images/logo/logo_mytholaptop.png) được giữ nguyên từng byte. Chúng là mẫu tham chiếu công khai, chưa được xác nhận là bản chuẩn cuối.
- Màu nút lấy từ [thiết lập MTL.V2](https://github.com/quangthai87vn/MTL-V2/blob/ad3ac8a2714ded4e3519392d20e61f262f4bceab/MTL.V2/src/MTL.Web/src/lib/appearance.ts#L4). Màu tiền và màu nền lấy từ [giao diện MTL.V2](https://github.com/quangthai87vn/MTL-V2/blob/ad3ac8a2714ded4e3519392d20e61f262f4bceab/MTL.V2/src/MTL.Web/src/flat.css#L1-L14). Màu liên kết tham khảo [MTL-Invoice](https://github.com/quangthai87vn/MTL-Invoice/blob/2000886a54da0d040197113eae3b0d5c61a04c01/web/wwwroot/app.css#L2).
- Đối chiếu [trang liên hệ](https://mytholaptop.vn/lien-he/), [giới thiệu](https://mytholaptop.vn/gioi-thieu/) và [trang chủ](https://mytholaptop.vn/) ngày 18/12/2026. Các liên kết mạng xã hội và bản đồ lấy theo trang liên hệ. Cần kiểm tra đích thực trên thiết bị trước khi in QR hoặc đưa vào sản phẩm. Chưa thử gọi, gửi tin hay xác minh quyền sở hữu các kênh.
