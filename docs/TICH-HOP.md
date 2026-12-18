# Tích hợp hồ sơ vào ứng dụng

## Chọn cách dùng

| Nhu cầu | Tệp cần đọc hoặc đóng gói |
|---|---|
| Ứng dụng web, máy tính, dịch vụ, công cụ tạo nội dung | [data/mtl.json](../data/mtl.json) là nguồn dữ liệu. [schema/mtl.schema.json](../schema/mtl.schema.json) mô tả cấu trúc và kiểu dữ liệu. |
| Trang HTML không cần bước biên dịch | Nạp [dist/mtl.js](../dist/mtl.js) từ bản đóng gói tin cậy để đọc `globalThis.MTL_PROFILE`. |
| Thành phần giao diện web | Nạp [dist/mtl.css](../dist/mtl.css) để có biến `--mtl-*`. Tệp này chỉ khai báo biến, không tự đổi bố cục. |
| Ảnh đại diện | Lấy theo `brands[id].logo.path` tính từ gốc bộ hồ sơ. Sao chép thư mục [assets](../assets/) cùng phiên bản. |

Chọn một mã commit đầy đủ hoặc thẻ phiên bản đã duyệt. Đóng gói các tệp cần thiết tại bước build. Tránh tải nhánh `main` mỗi lần mở app hoặc in phiếu. Khi cập nhật dữ liệu, nâng phiên bản mà ứng dụng dùng và phát hành lại. Nếu bản mới lỗi, quay lại đúng bộ tệp trước đó.

## Ví dụ dùng trên web

Giả sử ứng dụng chép `assets/` và `dist/` vào thư mục `vendor/mtl/` cạnh trang HTML. Đoạn sau cho phép xem bản nháp trên máy thử. Khi đưa vào sản phẩm, đặt `preview` thành `false` và kiểm tra tại bước build bằng `python scripts/build.py --production`.

```html
<link rel="stylesheet" href="./vendor/mtl/dist/mtl.css">
<style>
  .mtl-contact { font: var(--mtl-size-body) var(--mtl-font); color: var(--mtl-ink); }
  .mtl-contact img { object-fit: contain; background: var(--mtl-white); }
  .mtl-contact a { color: var(--mtl-link); }
</style>
<section class="mtl-contact" hidden>
  <img alt="" width="144" height="144">
  <h2></h2>
  <a></a>
</section>
<script src="./vendor/mtl/dist/mtl.js"></script>
<script>
  const preview = true;
  const profile = globalThis.MTL_PROFILE;
  if (profile?.schemaVersion === 1 && (preview || profile.status === "approved")) {
    const shop = profile.retail;
    const brand = profile.brands[shop.brandId];
    const service = shop.offerings.find(item => item.id === "upgrades");
    const contact = service && shop.contacts[service.contact];
    if (brand && contact) {
      const card = document.querySelector(".mtl-contact");
      const logo = card.querySelector("img");
      logo.src = "./vendor/mtl/" + brand.logo.path;
      logo.alt = "Logo " + brand.name;
      card.querySelector("h2").textContent = brand.name;
      const link = card.querySelector("a");
      link.href = "tel:" + contact.phone;
      link.textContent = contact.label + " · " + contact.phone;
      card.hidden = false;
    }
  }
</script>
```

Đổi mã nhóm sang `computers` để kiểm tra nút tư vấn mua máy. Với tên hoặc logo của một doanh nghiệp khác, không dùng mặc định MTL. Ưu tiên thiết lập đúng doanh nghiệp. Thiếu dữ liệu thì ẩn mục tùy chọn hoặc dùng tên dạng chữ. Giá trị `null` có nghĩa là chưa cung cấp hoặc chưa xác nhận.

## Áp dụng theo từng dự án

| Dự án | Thử trước | Điều cần giữ nguyên |
|---|---|---|
| MTL.V2 | Trang Giới thiệu, thẻ hỗ trợ và màu mặc định khi chưa có tùy chọn riêng | [Logo theo doanh nghiệp](https://github.com/quangthai87vn/MTL-V2/blob/ad3ac8a2714ded4e3519392d20e61f262f4bceab/MTL.V2/src/MTL.Web/src/lib/branding.ts), màu do người dùng chọn, phân quyền, in ấn và Excel. |
| Website WordPress | Đọc JSON cục bộ khi dựng chân trang và nút liên hệ. Bọc CSS vào phạm vi thành phần. | Đường dẫn, dữ liệu WooCommerce, giao diện ngoài khu vực thử, giá và tồn kho. |
| Ứng dụng Windows | Đóng gói JSON và PNG làm tài nguyên. Đọc bằng System.Text.Json ở trang Giới thiệu. | Khởi động ngoại tuyến. Số phiên bản phần mềm và phiên bản hồ sơ là hai giá trị riêng. |
| Hóa đơn và phiếu sửa chữa | Chỉ thử nhận diện trên mẫu mới. Lưu bản thông tin tại thời điểm phát hành khi có yêu cầu in lại. | Tên pháp nhân trong hệ thống nghiệp vụ, thông tin người mua, số tiền, ngày thực thu, chứng từ cũ và tệp xuất. |
| Nội dung và video | Lấy đúng logo theo thương hiệu, `content.voice`, `content.callsToAction` và liên hệ theo nhu cầu. | Thông số, giá, tình trạng và điều kiện bán lấy từ nguồn riêng đã kiểm tra. Duyệt trước khi đăng. |

## Cập nhật một lần, kiểm tra trước khi phát hành

1. Tạo nhánh riêng. Chỉnh [data/mtl.json](../data/mtl.json) và đặt `status` về `draft`. Nếu đổi hotline, sửa `retail.contacts.sales.phone` hoặc `retail.contacts.support.phone` theo dạng +84 và bỏ số 0 đầu. Đối chiếu nguồn chính thức, cập nhật `retail.checkedAt` và `updatedAt`.
2. Khi thay logo, dùng đúng đường dẫn trong `assets/`, cập nhật nguồn, kích thước và SHA-256. Trên Windows dùng `Get-FileHash -Algorithm SHA256 assets/mtl-technology.png` và ghi mã ở dạng chữ thường. Trên Linux dùng `sha256sum assets/mtl-technology.png`.
3. Nâng `version` và ghi phạm vi ảnh hưởng vào [nhật ký](../CHANGELOG.md). Tăng số cuối khi sửa dữ liệu, số giữa khi thêm tính năng tương thích, số đầu khi đổi cấu trúc gây mất tương thích. Khi phá vỡ cấu trúc, tăng cả `schemaVersion`, sửa schema và viết hướng dẫn chuyển đổi.
4. Chạy các lệnh dưới đây từ gốc repo với Python 3.10 trở lên. Lệnh đầu chỉ cần chạy khi chuẩn bị môi trường hoặc thay đổi phụ thuộc.

```sh
python -m pip install -r requirements.txt
python scripts/build.py --write
python scripts/build.py
python -m unittest discover -s tests -v
```

5. Mở `preview/index.html` bằng trình duyệt, so sánh trước và sau. Gửi thay đổi gồm dữ liệu, tệp xuất và ghi chú nguồn để duyệt. Nếu cần đọc trực tiếp JSON mới sửa trước khi tạo lại bản ngoại tuyến, dùng `python -m http.server 8000 --bind 127.0.0.1` rồi truy cập [bản xem trên máy](http://127.0.0.1:8000/preview/).
6. Sau khi được duyệt, đổi `status` thành `approved`, tạo lại tệp xuất, chạy lại kiểm thử và chạy `python scripts/build.py --production`. Chốt commit rồi gắn thẻ phiên bản. Cập nhật từng ứng dụng theo danh sách đã thử.

Các lệnh kiểm tra cục bộ phát hiện lỗi cấu trúc, tệp xuất cũ, ảnh sai mã, sai kích thước và một số cặp màu khó đọc. Chúng không xác thực người duyệt, nội dung bên ngoài hay quyền dùng tài sản. Trạng thái trong JSON cần đi cùng lịch sử phê duyệt. Repo chưa tự phát hành, chưa có tác vụ tự đồng bộ ứng dụng.

## Prompt giao Codex cho một ứng dụng mới

> Đọc repo quangthai87vn/MTL-Profile ở phiên bản được chọn. Xác nhận schemaVersion, version và status. Nếu là draft, chỉ dùng trong bản thử nghiệm. Tìm nơi ứng dụng hiện đọc tên, logo, liên hệ và giao diện. Giữ cấu hình riêng từng doanh nghiệp và người dùng. Chỉ dùng nhận diện MTL khi ngữ cảnh đúng thương hiệu. Lấy dữ liệu từ data/mtl.json, đóng gói ảnh theo logo.path và dùng biến dist/mtl.css nếu phù hợp. Không ghi cứng hotline hoặc mã màu rải rác. Trường null thì ẩn, không tự đoán. Không gọi GitHub khi chạy ứng dụng. Giới hạn lần tích hợp đầu ở trang Giới thiệu và thẻ hỗ trợ. Kiểm thử hai thương hiệu, chuyển doanh nghiệp, mất mạng, logo thiếu và nâng hoặc hạ phiên bản. Giữ nguyên dữ liệu, hóa đơn, in ấn và Excel. Báo cáo tệp thay đổi, kết quả kiểm tra và cách hoàn tác.
