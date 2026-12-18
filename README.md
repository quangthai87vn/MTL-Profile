# MTL Technology · Hồ sơ thương hiệu

**Dự thảo 0.1.0** · Dữ liệu công khai để thiết kế giao diện, xây dựng ứng dụng và soạn nội dung. Bản này dùng để đối chiếu và thử nghiệm. Chưa có phê duyệt áp dụng trên toàn hệ thống.

[**Kế hoạch P0–P5**](docs/KE-HOACH.md) · [Hướng dẫn nhận diện](docs/NHAN-DIEN.md) · [Tích hợp và cập nhật](docs/TICH-HOP.md) · [Dữ liệu JSON](data/mtl.json)

| MTL Technology | Mỹ Tho Laptop |
|:---:|:---:|
| <img src="assets/mtl-technology.png" width="190" alt="Logo MTL Technology"> | <img src="assets/my-tho-laptop.png" width="190" alt="Logo Mỹ Tho Laptop"> |
| Đề xuất dùng cho ứng dụng và tài liệu công nghệ | Đề xuất dùng cho bán lẻ và hỗ trợ khách hàng |

Hai ảnh lấy nguyên bản từ kho MTL-V2 công khai. Cách dùng tên trên đây phục vụ thiết kế. Xác nhận riêng tên đơn vị trên chứng từ.

## Xem thử trên máy

[Tải bộ hồ sơ ZIP](https://github.com/quangthai87vn/MTL-Profile/archive/refs/heads/main.zip), giải nén toàn bộ và mở [preview/index.html](preview/index.html). Chọn thương hiệu, bấm vào màu để sao chép mã HEX hoặc tải logo, JSON và CSS. Bản xem ngoại tuyến hoạt động ngay trong trình duyệt.

![Màu logo và giao diện MTL](docs/bang-mau.svg)

## Sửa ở đâu?

| Muốn thay đổi | Vị trí trong [data/mtl.json](data/mtl.json) |
|---|---|
| Tên, khẩu hiệu, nguồn và tệp logo | `brands` và thư mục [assets](assets/) |
| Website, địa chỉ, kênh liên hệ, chính sách | `retail.website`, `retail.address`, `retail.channels`, `retail.policies` |
| Số bán hàng và số kỹ thuật | `retail.contacts.sales`, `retail.contacts.support` |
| Nhóm dịch vụ và bộ phận tiếp nhận | `retail.offerings` |
| Màu, kiểu chữ, bo góc và khoảng cách | `theme` |
| Lời giới thiệu, giọng văn và câu mời liên hệ | `content` |

Ví dụ, nhóm nâng cấp SSD tham chiếu đến `support`. Khi số kỹ thuật thay đổi, chỉ chỉnh một trường. Các ứng dụng nhận số mới khi nâng phiên bản hồ sơ. Nút bán hàng vẫn dùng `sales`.

## Dành cho người duy trì

- Chỉnh dữ liệu gốc, cập nhật [nhật ký](CHANGELOG.md) và làm theo [quy trình kiểm tra](docs/TICH-HOP.md). Các tệp trong [dist](dist/) và bảng màu SVG được tạo lại tự động khi chạy lệnh `python scripts/build.py --write`.
- Kiểm tra dữ liệu theo [lược đồ](schema/mtl.schema.json). Giá trị `null` là thông tin chưa cung cấp hoặc chưa xác nhận. Ẩn trường đó khi hiển thị.
- Ứng dụng dùng một phiên bản đã duyệt và đóng gói cục bộ. Giữ thiết lập riêng từng doanh nghiệp. Không tự đồng bộ nhánh chính vào hệ thống đang chạy.
- **Repo công khai.** Chỉ lưu thông tin có thể công bố. Không đưa dữ liệu khách hàng, tài khoản, khóa truy cập, hồ sơ pháp lý nội bộ hay chứng từ thật lên GitHub.
