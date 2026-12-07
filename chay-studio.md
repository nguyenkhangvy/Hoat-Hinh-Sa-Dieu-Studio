# Chạy Studio 0.2

Cài Python 3.11 hoặc 3.12 có lệnh python. Tải ZIP từ GitHub và giải nén. Trên Windows nhấp đôi setup.cmd khi có mạng. Lần đầu chương trình tạo môi trường riêng, tải Pillow và FFmpeg qua imageio-ffmpeg, rồi mở phim 4 giây. Mẫu gấu hình học và tiếng nhạc ngắn chỉ dùng kiểm tra lớp và nhịp thoại.

Trên macOS hoặc Linux, chạy trong thư mục dự án

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python studio.py demo
```

Các lệnh sau dành cho PowerShell. Trên hệ khác thay .venv\Scripts\python.exe bằng .venv/bin/python.

```powershell
.venv\Scripts\python.exe studio.py inventory
.venv\Scripts\python.exe studio.py render outputs/sample/demo.json
```

## Làm cảnh riêng

1. Sao chép cả outputs/sample sang private/tap01 trước khi sửa. Lệnh demo tạo lại mẫu và ghi đè tệp mẫu. Đổi demo.json thành canh01.json. Đặt tên riêng từng cảnh vì kết quả cùng tên sẽ ghi đè nhau.
   Trước khi dựng cảnh phim đầu tiên, thay hình gấu hình học, nền và đạo cụ minh họa trong bản sao bằng tài nguyên đã chọn từ kho. Đặt khung ghép cạnh mẫu theo [quy trình dựng](dung-phim.md).
2. Mở JSON bằng trình soạn thảo. Đường dẫn tính từ thư mục chứa JSON. Dùng dấu / kể cả trên Windows. size là chiều rộng và cao chẵn theo pixel. seconds là thời lượng, fps mặc định 24.
3. layers xếp xa trước, gần sau. Dùng PNG trong suốt cùng hệ tọa độ. Mỗi lớp nhận file, start và end tính bằng giây, flip để lật ngang tại chỗ. keys như [[0,0,0],[2,100,0]] dịch góc trái ảnh sang phải 100 pixel trong hai giây. Chuyển động dùng nội suy thẳng. Khi đổi thứ tự lớp, chia thời gian hiển thị.
4. talk là ảnh nói cùng kích thước. beats chứa các cặp giây bắt đầu và kết thúc. Có thể đặt nhịp thủ công hoặc dùng speaker như bên dưới. Có thể dùng hai ảnh cho thao tác bật/tắt khác.
5. camera gồm các mốc [giây, trái, trên, độ phóng]. Giữ toàn bộ vùng nhìn trong nền.
6. Thay cue.wav bằng lời tự thu hoặc WAV đã tạo theo [hướng dẫn âm thanh](bat-dau.md). Thêm nhạc và tiếng động vào audio. Mỗi phần tử nhận file, start và gain tuyến tính. Ví dụ {"file":"nhac.wav","start":0,"gain":0.15}. Bỏ audio nếu muốn phim im lặng.
7. Chạy lệnh render với private/tap01/canh01.json. Xem outputs/canh01.mp4 và ba ảnh đầu, giữa, cuối. Kiểm tra thêm các khung tiếp xúc.

inventory tạo outputs/inventory.json theo loại tệp và thư mục. Công cụ giữ nguyên tệp gốc, chưa nhận diện cảm xúc, đọc FLA, tự tạo giọng hoặc tự dựng phim dài từ văn bản. Các động tác trong tài liệu là hướng dẫn thực hiện. Mẫu hiện có lớp ghế, hai ảnh thoại và máy tiến nhẹ.

Nếu cài đặt lỗi, mở terminal trong thư mục repo, kiểm tra python --version và kết nối tải gói. Nếu thiếu ảnh hoặc âm thanh, kiểm tra tên tệp so với vị trí JSON. Chỉ chia sẻ tài nguyên có quyền phân phối.

## Studio 0.2 — Tự căn thoại và ghép tập

Trong bản sao demo.json, xóa beats khỏi lớp có talk. Thêm "speaker":"Ba" vào lớp đó và vào từng đường tiếng của ông Ba. Mỗi vai dùng tệp thoại riêng. Để nhạc và tiếng nền không có speaker. Studio đo tiếng riêng của từng vai mỗi 25 ms. Ảnh nói hiện quanh đỉnh âm, ảnh nghỉ hiện ở khoảng lặng và chỗ hạ giọng giữa hai nhịp. Đây là ước lượng theo âm lượng. Nghe lại câu nói nhanh và câu kéo dài để chỉnh nhịp nếu cần. Nếu cần chỉnh tay, thêm lại beats theo giây tính từ đầu cảnh. Có thể dùng WAV xuất từ bất kỳ công cụ tạo giọng nào.

Để ghép tập, đặt tap01.json cạnh các tệp cảnh. Nội dung mẫu

```json
{"scenes":["canh01.json","canh02.json"]}
```

Chạy .venv\Scripts\python.exe studio.py film private/tap01/tap01.json từ gốc repo. Các cảnh cần cùng kích thước và fps. Chọn thời lượng tròn khung hình. Cảnh im lặng được thêm đường tiếng trống. Kết quả ở outputs/tap01-film.mp4. Chừa dung lượng cho các cảnh tạm trong lúc ghép. Lệnh này nối cảnh theo thứ tự, chưa tự chuyển truyện thành cảnh.

inventory gợi ý nhãn theo từ tiếng Việt trong tên và đường dẫn. Hãy kiểm tra bằng mắt trước khi dùng. Chạy python test_studio.py trong môi trường đã cài để kiểm tra đổi miệng, ghép cảnh và thời điểm âm thanh.
