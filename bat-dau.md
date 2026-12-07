# Từ kho trống đến phim có âm thanh

Bạn có thể làm bài đầu với một nhân vật, một căn phòng và một câu thoại. Repo cung cấp hướng dẫn. Bạn tự chuẩn bị tài nguyên và công cụ dựng có lớp ảnh, timeline và đường âm thanh.

## 1. Lấy tài nguyên

1. Vào [Hoạt Hình Gấu](https://hoathinhgau.com/) hoặc [trang Gấu Hài Hước](https://hoathinhgau.com/u/gauhaihuoc). Tìm nhân vật, biểu cảm, bối cảnh, đạo cụ và hiệu ứng. Đăng nhập nếu trang yêu cầu. Chọn mục phù hợp quyền tải của bạn. Một số mục có thể cần điểm hoặc VIP.
2. Kiểm tra quyền sử dụng, ghi nguồn và điều kiện thương mại cho từng bộ. Quyền tải chưa chắc bao gồm quyền chia sẻ lại. Có thể dùng hình tự tạo.
3. Giải nén vào kho-tai-nguyen trên máy. Thư mục này ban đầu trống và Git bỏ qua nội dung. Giữ bản gốc riêng. Nếu gặp FLA, dùng công cụ tương thích để mở thư viện và xuất từng lớp PNG nền trong suốt hoặc chuỗi ảnh. Nếu thiếu công cụ, chọn bộ PNG sẵn. Đổi đuôi tệp không chuyển được định dạng.
4. Tạo các thư mục con khi cần.

| Thư mục | Cách sắp xếp |
|---|---|
| nhan-vat | Theo bối cảnh, tuổi, giới, trang phục và hướng nhìn |
| bieu-cam | Theo nhân vật, cảm xúc và cặp nói/nghỉ cùng kích thước |
| boi-canh | Theo địa điểm, góc máy, ngày đêm và lớp trước/sau |
| dao-cu, hieu-ung | Ghi điểm cầm, trạng thái đóng/mở, nhịp và khả năng lặp |
| am-thanh | Tách thoại, nhạc, tiếng môi trường và tiếng động |

Lưu liên kết nguồn, tác giả và giấy phép cạnh mỗi bộ. Mở thử ảnh trên nền sáng và tối để phát hiện viền thừa.

## 2. Chuẩn bị cảnh và lời

Chia kịch bản thành từng câu. Đặt mã như C01_001_Minh cho cả lời, âm thanh và phụ đề. Ghi người nói, cảm xúc, hành động và vật đang nhìn. Tạo lời trước để biết thời lượng thật. Dùng cùng giọng cho nhiều vai cũng được.

## 3. Chọn giọng Việt

### Giọng AI có hạn mức miễn phí

[Azure Speech](https://azure.microsoft.com/en-us/pricing/details/speech/) có gói F0 với 500.000 ký tự giọng Neural mỗi tháng tại thời điểm biên soạn. Kiểm tra giá hiện tại, điều kiện xuất bản và quyền dùng âm thanh cho phim kiếm tiền trước khi chọn gói. Cần tài khoản và mạng.

1. Tạo tài nguyên Speech trên Azure, chọn đúng F0. Nếu chỉ thấy gói tính phí, dừng để kiểm tra.
2. Mở [Speech Studio](https://speech.microsoft.com/), chọn tài nguyên và công cụ Audio Content Creation nếu khả dụng.
3. Chọn Vietnamese (Vietnam), thử [Hoài My hoặc Nam Minh](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support). Nhập một câu, nghe thử dấu tiếng Việt, sửa cách đọc số và tên riêng.
4. Xuất WAV theo mã câu. Chỉ tạo lại câu bị sửa. Không lưu khóa truy cập trong repo.

### Miễn phí ngoại tuyến

Cài [eSpeak NG](https://github.com/espeak-ng/espeak-ng/releases), mở terminal tại thư mục âm thanh và chạy thử khi lệnh đã có trong PATH.

```sh
espeak-ng --voices=vi
espeak-ng -v vi -s 155 -w C01_001_Minh.wav "Ủa, hôm nay tới lượt tôi rửa chén hả?"
```

Giọng tổng hợp khá máy móc, thích hợp căn thời lượng. Bạn cũng có thể tự thu hoặc dùng giọng Trúc Ly nếu đã có KvyStudio và quyền dùng giọng đó. Repo không kèm tài khoản hay giọng độc quyền.

## 4. Dựng theo tiếng

Đặt WAV lên timeline. Nghe từng cụm âm, đổi ảnh nói/nghỉ trực tiếp, giữ miệng nghỉ khi im lặng. Người nghe nhìn người nói. Nếu tiếng phát qua loa, rung nhẹ loa theo câu. Căn phụ đề theo thời gian thật. Làm theo [cách dựng](dung-phim.md) và [quy tắc phân lớp](phan-lop.md).

## 5. Nhạc và tiếng động

Dùng bản tự thu hoặc tìm trong [YouTube Audio Library](https://www.youtube.com/audiolibrary). Kiểm tra yêu cầu ghi công và phạm vi nền tảng trước khi đăng. Lưu bằng chứng giấy phép. Chọn nhạc nhẹ cho hội thoại, tiết tấu nhanh cho hài, khoảng lặng trước câu chốt. Đặt tiếng bước chân đúng lúc chạm đất.

Tách ba đường thoại, nhạc và hiệu ứng. Chỉnh thoại rõ trước, thêm nhạc nhỏ hơn thoại khoảng 12–18 dB làm điểm bắt đầu, hạ tiếp khi lời bị lấn. Làm mờ âm đầu cuối để tránh tiếng cắt. Nghe bằng loa điện thoại lẫn tai nghe, kiểm tra không vỡ tiếng.

## 6. Xuất và kiểm tra

Xuất thử 10 giây MP4 H.264, âm thanh AAC 48 kHz. Kiểm tra đồng bộ đầu, giữa và cuối bằng [phiếu kiểm tra](kiem-tra.md). Khi ổn mới xuất cả tập và lưu dự án riêng.

Nếu dùng Codex, mở thư mục repo và yêu cầu “Đọc AGENTS.md. Kiểm kê kho-tai-nguyen, báo mục còn thiếu, dùng lời tôi cung cấp và dựng thử một cảnh. Giữ tệp riêng trên máy. Kiểm tra bản xuất trước khi gửi.”
