# Thực hành Excel NLSƯD

Mở `index.html` trực tiếp bằng trình duyệt. Trang chạy ngoại tuyến, không cần cài thư viện.

Hoặc chạy `node server.mjs`, rồi mở http://localhost:4174. Giữ cửa sổ máy chủ mở trong lúc học.

Nội dung gồm 16 mục tra cứu công thức, bộ dữ liệu giả lập 24 người, đề thực hành 25 câu có lời giải từng bước, ảnh chụp ứng dụng Excel và tệp XLSX để tải xuống.

`tai-lieu/De_thuc_hanh.xlsx`: file để tự làm. Đổi Sheet1 thành KhaoSat trước khi nhập các công thức lấy dữ liệu.

`tai-lieu/Dap_an.xlsx`: công thức và đáp án, gồm PivotTable và biểu đồ kết hợp. Kết quả lọc, cột tách và bảng thể loại là bản chụp kết quả; cần tách/lọc lại khi đổi nguồn. Pivot cần Refresh All sau khi thay dữ liệu chuẩn hóa.

`tai-lieu/tai-lieu-goc.pdf`: 4 trang PDF nguồn do người dùng cung cấp. Không có tệp khảo sát 250 người đi kèm; dữ liệu trên trang hoàn toàn giả lập. Cột Sách/tháng và ROUND được thêm để luyện thống kê số và làm tròn.

Điểm được đính chính: không mặc định Excel 2021 có TEXTSPLIT. Khi thiếu hàm, dùng Text to Columns hoặc Power Query. Công thức tràn cần đặt ngoài Excel Table.

Thanh tìm kiếm, lời giải đóng/mở, sao chép công thức, ảnh phóng to, giao diện sáng/tối và tiến độ tự đánh dấu đều hoạt động tại trình duyệt. Tiến độ chỉ lưu trên thiết bị/trình duyệt đang dùng.
