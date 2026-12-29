# Bàn giao dự án: Bước Nhảy Trí Tuệ (Cozy Math Hopper)

Tài liệu cho AI hoặc lập trình viên tiếp nhận. Đọc file này trước, rồi đọc `docs/GDD.md` khi cần chi tiết luật chơi.

## Dự án là gì

- Game web luyện tính nhẩm cho học sinh **lớp 2 đến lớp 4**, song ngữ Việt và Anh, miễn phí.
- Chủ dự án: **Hong Anh Tran**. Game được chia sẻ miễn phí cho thầy cô, phụ huynh và học sinh ở Việt Nam. Trao đổi với chủ dự án bằng tiếng Việt.
- Chơi tại https://honganhtran.github.io/cozy-math-hopper/ (GitHub Pages lấy từ nhánh `main`, nên đẩy lên `main` là web công khai đổi theo).

## Các file

| File | Nội dung |
| :--- | :--- |
| `index.html` | Toàn bộ game: HTML, CSS, JavaScript, hình SVG, âm thanh. Không có bước build |
| `docs/GDD.md` | Tài liệu thiết kế, công thức, bảng giá, nhật ký thay đổi (Mục 10) |
| `tests/math.test.js` | Kiểm tra bộ sinh phép tính lấy trực tiếp từ `index.html` |
| `tools/balance_sim.py` | Mô phỏng kinh tế, tự đọc giá và thời gian hiện tại từ `index.html`. Chạy lại mỗi khi đổi giá |
| `icon-180.png`, `share.png` | Icon cho iPhone và ảnh xem trước khi gửi link |

Phần script trong `index.html` chia 8 mục có đánh số: 1 cân bằng, 2 lưu trữ, 3 âm thanh, 4 hình vẽ, 5 sinh phép tính, 6 lượt chơi, 7 Tổ Ấm, 8 điều khiển.

## Quy ước trong code

- Chữ hiển thị viết dạng `T('tiếng Việt|English')`. Thêm chữ mới phải có đủ hai ngôn ngữ.
- Mọi con số cân bằng nằm ở mục 1 (`ZONES`, `PACE`, `PETS`, `HOME`, `GEAR`, `GOALS`).
- Thêm nội thất: một dòng trong `HOME` (nơi `r`, vị trí `p`, giá, chữ), một dòng lời thoại trong `USE`, một hàm vẽ trong `G`, và khóa mới trong `home` của `fresh()`. Mỗi nơi có 4 vị trí `bl br fl fr`; hiện đã kín, muốn thêm nữa thì thêm phòng trong `PLACE`.
- Nội thất vẽ bằng hàm `G.<món>(cấp)` trong khung 180 × 160, mặt đất ở y = 150; `add(L, n, ...)` là phần chỉ có từ cấp n trở lên.
- Thêm trang phục: thêm một dòng vào `GEAR`, vẽ trong khung `0 0 140 140`, rồi xem trên cả 4 dạng thú (trứng có dáng khác). Giữ các chỗ mặc cân bằng, đừng thêm toàn mũ; ưu tiên gom món mới thành bộ trong `SETS`. Không đổi mã món (khóa của `GEAR`), vì tệp lưu dùng nó.
- Dữ liệu lưu ở `localStorage`, khóa `buoc-nhay-tri-tue`. **Không đổi khóa này.** Thêm trường mới thì thêm vào cả `fresh()` và `clean()` để người chơi cũ không mất tiến trình.
- Thêm `?debug` vào cuối địa chỉ để hiện nút tặng tài nguyên trong Cài đặt.
- `tests/math.test.js` tìm đoạn từ `const rnd = (lo, hi)` đến `/* ===== 6.`; đừng đổi hai mốc này nếu không sửa test.

## Quyết định của chủ dự án, không tự ý đổi

1. Phím tắt chỉ gồm `←` `↑` `→` để nhảy và `Enter` để bắt đầu. Không thêm phím khác, vì trẻ em cần ít thứ phải nhớ.
2. Font chữ Lexend, giao diện hiện đại, thân thiện.
3. Game miễn phí.
4. Tên tác giả ghi là Hong Anh Tran. Commit đứng tên và email GitHub của chủ dự án; không thêm dòng `Co-Authored-By` cho AI.
5. Phần thưởng phải tương tác với nhân vật: mặc được, lớn lên được, dùng được.
6. Nâng cấp nội thất là làm chính món đó to hơn, hiện đại hơn, nhiều trang trí hơn. Không thay bằng món khác.

## Nguyên tắc thiết kế đang theo

- Sai không bị phạt nặng; không có bảng xếp hạng, không quảng cáo.
- Không gửi dữ liệu chơi ra khỏi máy và không hỏi thông tin cá nhân.
- Không dùng nhân vật có bản quyền; mọi hình đều tự vẽ.

## Trước khi đưa lên web

```sh
node --test tests/*.test.js
```

Mở game ở cỡ điện thoại (360 px) và máy tính, chơi hết một lượt, thử cả tiếng Việt và tiếng Anh. Cập nhật Mục 10 của GDD. Hỏi chủ dự án trước khi đẩy lên `main`.

## Việc còn mở

- Thời gian mỗi câu và giá trang phục dựa trên giả định, chưa đo với trẻ thật. Cần cho vài em lớp 2 đến lớp 4 chơi thử.
- Phần gợi ý lớp trong README nên được một giáo viên xem lại.
- Chưa thử trên điện thoại thật và chưa kiểm tra âm thanh bằng tai.
- Từ thú Cấp 3, người chơi laptop phải dùng touchpad để bấm Đóng Băng; chưa rõ có gây vướng không.
- Trước khi đưa lên kho ứng dụng ở Việt Nam, cần hỏi lại quy định cấp phép game (nhóm G4, Nghị định 147/2024).
