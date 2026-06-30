# Thực đơn thịt cho người tiểu đường

Cấu trúc:

- `data/mon_thit.csv` — danh sách món thịt. Cột: `id, ten_mon, nhom, ghi_chu, active`. `nhom` nhận giá trị `goi`, `nuong`, `xao_kho`, `hap`. `active=0` nghĩa là tạm ẩn, không bị xóa dữ liệu.
- `data/mon_rau.csv` — danh sách món rau ăn kèm. Cột: `id, ten_mon, ghi_chu, active`.
- `scripts/add_dish.py` — thêm hoặc tắt/mở món bằng dòng lệnh.
- `scripts/generate_menu.py` — trộn dữ liệu trên thành thực đơn 7 ngày, xuất ra `thuc_don_tuan.html`.
- `tao_thuc_don.bat` — double-click để chạy lại `generate_menu.py` trên Windows (cần máy đã cài Python và thêm vào PATH).
- `push_len_git.bat` — khởi tạo git, gắn remote `git@github.com:bet14/menu.git`, commit và push (cần SSH key GitHub đã cấu hình sẵn trên máy).

Thêm món thịt mới:

```
python scripts/add_dish.py them-thit --ten "Tên món" --nhom nuong --ghi-chu "tuỳ chọn"
```

Thêm món rau mới:

```
python scripts/add_dish.py them-rau --ten "Tên món"
```

Tắt một món (ẩn khỏi lần trộn sau, không xóa dữ liệu):

```
python scripts/add_dish.py tat --loai thit --id 12
```

Bật lại món đã tắt:

```
python scripts/add_dish.py mo --loai thit --id 12
```

Tạo lại thực đơn tuần (ngẫu nhiên mỗi lần chạy, hoặc cố định bằng `--seed` để tái tạo đúng kết quả cũ):

```
python scripts/generate_menu.py
python scripts/generate_menu.py --seed 42
```

Quy tắc trộn thực đơn: mỗi bữa một món thịt chính, không lặp lại trong cả tuần; nếu món chính là gỏi thì ghép thêm một món thịt khác; nếu không, ghép thêm một món rau.

Mở file CSV bằng Excel: nếu double-click mở trực tiếp mà chữ có dấu hiển thị sai, dùng Excel > Data > Get Data > From Text/CSV và chọn encoding UTF-8, hoặc chỉnh sửa qua `add_dish.py` để encoding luôn đúng.

Lưu ý khi push lên GitHub: nếu repo trên GitHub đã có sẵn commit (ví dụ tự tạo README khi tạo repo), lệnh push đầu tiên có thể bị từ chối; khi đó chạy `git pull origin main --allow-unrelated-histories` rồi chạy lại `push_len_git.bat`.
