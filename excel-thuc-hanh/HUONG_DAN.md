# Hướng dẫn thao tác Excel

Mở `De_thuc_hanh.xlsx` để tự làm trước. Mở `Dap_an.xlsx` để đối chiếu. Dữ liệu là giả lập 24 người vì PDF chỉ cung cấp yêu cầu, không kèm file khảo sát gốc.

## Công thức cần nhớ

| Nhóm | Cú pháp | Dùng khi |
|---|---|---|
| Đếm một điều kiện | `=COUNTIF(vùng, điều_kiện)` | `=COUNTIF(KhaoSat!$B$7:$B$30,"18-24")` đếm độ tuổi |
| Đếm nhiều điều kiện | `=COUNTIFS(vùng_1,đk_1,vùng_2,đk_2)` | `=COUNTIFS(KhaoSat!$C$7:$C$30,"Sinh viên",KhaoSat!$F$7:$F$30,"Vài lần một tuần")` |
| Trung bình | `=AVERAGE(vùng_số)` | `=AVERAGE(KhaoSat!J7:J30)`; chỉ dùng cho số, không dùng nhãn thu nhập |
| Lớn nhất/nhỏ nhất | `=MAX(vùng_số)` / `=MIN(vùng_số)` | Tìm biên số sách/tháng |
| Làm tròn | `=ROUND(giá_trị,có_bao_nhiêu_chữ_số_thập_phân)` | `=ROUND(G14,2)`; 3,5000 thành 3,50 |
| IF | `=IF(điều_kiện,giá_trị_đúng,giá_trị_sai)` | `=IF(D7="Dưới 5 triệu VNĐ","Thấp",IF(D7="Từ 5 - 10 triệu VNĐ","Trung bình","Cao"))` |
| IFS | `=IFS(đk1,kq1,đk2,kq2,...)` | Nhiều ngưỡng có thứ tự. Mỗi dòng phải có điều kiện cuối hoặc mặc định. |
| SWITCH | `=SWITCH(ô,giá_trị_1,kq_1,giá_trị_2,kq_2,...,mặc_định)` | Mã hóa các nhãn rời rạc: `Rất thoải mái=3`, `Khá=2`, `Hơi e ngại=1`, `Không=0`. |
| OR | `=OR(đk1,đk2)` | `=IF(OR(H7="Chắc chắn có",H7="Có thể"),"Sẵn sàng","Không sẵn sàng")` |
| Đếm mục trong chuỗi | `=IF(E7="",0,LEN(E7)-LEN(SUBSTITUTE(E7,";",""))+1)` | Mỗi dấu `;` tạo thêm một mục. Có `IF` để ô trống trả 0 thay vì 1. |
| Tìm chuỗi | `=IF(IFERROR(SEARCH("Truyện tranh/Manga",E7),0)>0,"Có","Không")` | SEARCH không phân biệt hoa thường; IFERROR xử lý khi không tìm thấy. |
| Tách chuỗi | `=TEXTSPLIT(E7,";")` | Excel 365/2021. Nếu không có, dùng Data > Text to Columns > Delimited > Semicolon. |
| Ghép chuỗi | `=TEXTJOIN(" | ",TRUE,R7:T7)` | TRUE bỏ qua ô trống, `|` làm dấu phân cách. |

## Trình tự làm đề

1. Đổi Sheet1 thành KhaoSat, bật Filter ở hàng tiêu đề và Freeze Panes.
2. Dùng COUNTIF/COUNTIFS cho các câu đếm. Tạo bảng phụ ở ThongKe, không gõ lại kết quả.
3. Thêm cột K:Q, kéo công thức từ dòng 7 xuống dòng 30. Kiểm tra dòng 7, dòng giữa và dòng cuối.
4. Tách cột thể loại sang R:T. Tạo TheLoai theo dạng mỗi dòng là một người-một thể loại.
5. Tạo biểu đồ từ các bảng tóm tắt, không chọn cả bảng dữ liệu thô.
6. Tạo PivotTable từ TheLoaiTable, kéo Thể loại vào Rows và Mã vào Values. Nếu Values hiện Sum, mở Value Field Settings và chọn Count.

## Ảnh thao tác đã chụp trong Excel

- ![Đề bài](anh/01-de-bai.jpg)
- ![COUNTIFS](anh/02-countifs.jpg)
- ![ROUND](anh/03-round.jpg)
- ![IF phân nhóm](anh/04-if.jpg)
- ![SWITCH mã hóa](anh/05-switch.jpg)
- ![LEN và SUBSTITUTE](anh/06-len-substitute.jpg)
- ![TEXTJOIN](anh/07-textjoin.jpg)
- ![Biểu đồ](anh/08-bieu-do.jpg)
- ![Biểu đồ chia sẻ](anh/09-cot-chia-se.jpg)
- ![Thể loại đã chuẩn hóa](anh/10-the-loai.jpg)
- ![Hộp thoại PivotTable](anh/11-tao-pivot.jpg)
- ![PivotTable kết quả](anh/12-pivot-ket-qua.jpg)

## Kết quả đối chiếu mẫu

- Tuổi 18–24: 6 người.
- Sinh viên: 6 người.
- Sinh viên và đọc vài lần một tuần: 4 người.
- Đã từng trao đổi sách: 8 người.
- Trung bình sách/tháng: 3,5. Sau ROUND 2 chữ số: 3,50.
- Tổng lượt thể loại sau tách: 36.
- Pivot mẫu: mỗi thể loại 9 lượt vì dữ liệu giả lập được phân bổ cân bằng.

## Lưu ý

`COUNTIF`/`COUNTIFS` đếm cả dữ liệu bị ẩn bởi AutoFilter. Nếu cần chỉ đếm dòng đang hiển thị, hãy học thêm `SUBTOTAL`/`AGGREGATE`. Bài này giữ đúng trọng tâm PDF: COUNTIF, COUNTIFS, AVERAGE, MAX, MIN, IF, IFS, SWITCH, TEXTSPLIT, TEXTJOIN, LEN, SUBSTITUTE, SEARCH và biểu đồ.
