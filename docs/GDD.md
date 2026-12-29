# TÀI LIỆU THIẾT KẾ & BÀN GIAO GAME (GDD)
**Tên dự án:** Bước Nhảy Trí Tuệ (*Cozy Math Hopper*)  
**Phiên bản tài liệu:** 1.7 (ngôi nhà với 4 nơi và 17 món nội thất; danh sách thay đổi ở Mục 10)  
**Đối tượng:** Học sinh từ lớp 2 đến lớp 4  
**Thể loại:** Giáo dục giải trí (*Edutainment*) / Luyện phản xạ tính nhẩm / Nuôi thú ảo thư giãn (*Cozy Virtual Pet*)  
**Chế độ chơi:** Chơi đơn ngoại tuyến 100% (*Offline Single-player*)  
**Nền tảng mục tiêu:** Web Browser (PC & Mobile), dễ dàng đóng gói lên Android / iOS (WebView, Unity hoặc Godot)

---

## 1. TỔNG QUAN & ĐỊNH HƯỚNG SẢN PHẨM

### 1.1. Tầm nhìn cốt lõi (Core Vision)
**Bước Nhảy Trí Tuệ** biến việc rèn luyện tính nhẩm khô khan thành trải nghiệm bật nhảy vượt suối sống động, kết hợp với niềm vui nuôi dưỡng linh thú tiến hóa và trang trí tổ ấm. 

### 1.2. Triết lý thiết kế (Design Pillars)
1. **Không áp lực cạnh tranh (Zero-Toxic Cozy):** Loại bỏ bảng xếp hạng trực tuyến để tránh tâm lý tự ti cho người mới và cắt giảm toàn bộ chi phí máy chủ / chống gian lận. Động lực đến từ việc tự phá **Kỷ lục cá nhân theo từng Vùng**, duy trì **Chuỗi ngày luyện tập (Daily Streak)** có ngày nghỉ và ngắm nhìn tổ ấm khang trang hơn mỗi ngày.
2. **Thất bại an toàn (Safe Failure):** Trả lời sai là lúc để học, không phải lúc bị đuổi khỏi lượt chơi. Ở chế độ Thư Giãn, hai lần sai đầu tiên chỉ làm mất Combo; game dừng lại cho xem đáp án đúng rồi chơi tiếp. Tài nguyên đã nhặt không bao giờ mất, thú ở nhà không bao giờ chết đói.
3. **Kỹ năng hỗ trợ nhưng không giải hộ:** Thú tiến hóa sẽ mở khóa kỹ năng bảo vệ hoặc kéo dài thời gian suy nghĩ, tuyệt đối không tự động giải toán thay người chơi.
4. **Rủi ro càng cao — Phần thưởng càng lớn:** Thời gian đá nứt càng ngắn và tốc độ chốt đáp án càng nhanh thì hệ số nhân Điểm Trí Tuệ cùng sản lượng tài nguyên càng vượt trội.

---

## 2. VÒNG LẶP TRÒ CHƠI CỐT LÕI (CORE GAME LOOP)

Trò chơi vận hành xoay quanh 3 trụ cột tự nuôi sống lẫn nhau:

1. **Hành động (Suối Toán Học):** Người chơi tham gia lượt nhảy có đồng hồ $75\text{ giây}$, giải phép tính nhẩm để nhảy lên hòn đá mang đáp án đúng $\rightarrow$ Thu thập **Điểm Trí Tuệ**, **Quả Mọng**, **Xu Gỗ** và **Tinh Thể Suối**.
2. **Phát triển trung hạn (Nuôi Thú Tiến Hóa):** Dùng **Quả Mọng** cho thú ăn để tiến hóa qua $4$ cấp độ $\rightarrow$ Mở khóa ngoại hình mới, Vùng toán học mới và Kỹ năng sinh tồn.
3. **Gắn kết dài hạn (Xây Dựng Tổ Ấm):** Dùng **Xu Gỗ** và **Tinh Thể Suối** nâng cấp ngôi nhà và nội thất ở $4$ nơi ($17$ món) $\rightarrow$ Hoàn thiện tổ ấm đạt tối đa $65$ sao ấm cúng.

---

## 3. CƠ CHẾ GAMEPLAY CHI TIẾT (SUỐI TOÁN HỌC)

### 3.1. Cấu trúc một lượt chơi ($75\text{ giây}$)
* **Tổng thời gian cố định:** Mỗi lượt chơi kéo dài đúng $75.0\text{ giây}$ ($01:15$).
  * *Quy tắc công bằng:* Đồng hồ tổng của lượt chơi **tạm dừng** trong lúc diễn ra hoạt ảnh thú bật nhảy sang đá mới ($0.34\text{ giây}$) hoặc trong lúc hiện đáp án đúng sau khi vỡ khiên / dùng lá sen, đảm bảo người tính nhanh nhảy được tối đa số bước.
  * *Tự tạm dừng:* Khi chuyển tab, khóa màn hình hoặc có cuộc gọi, game tạm dừng cả hai đồng hồ và **che phép tính**. Khi quay lại, đếm ngược $3$ giây và thay bằng phép tính mới, tránh dùng nút tạm dừng để tính thêm giờ.
* **Giai đoạn Nước Rút (Final Sprint):** Khi đồng hồ lượt chơi còn $\le 15.0\text{ giây}$, giao diện chuyển sang cảnh báo Nước Rút, hiển thị số thập phân từng phần mười giây và cộng thêm $+0.5\times$ vào tổng hệ số Điểm Trí Tuệ.
* **Về Bờ Đích & Rương Thưởng:** Nếu người chơi trụ vững đến khi đồng hồ chạm mốc $0.0\text{ giây}$, lượt chơi kết thúc thắng lợi và mở **Rương Về Đích** (chi tiết tại Mục 4.3).

### 3.2. Cơ chế Hòn Đá & Đá Nứt
* Trước mặt thú cưng luôn xuất hiện hàng ngang gồm **$3$ hòn đá** (Đá Trái, Đá Giữa, Đá Phải) tương ứng với $1$ đáp án đúng và $2$ đáp án bẫy.
* Hòn đá thú đang đứng dưới chân có thanh thời gian chịu lực ($t_{\text{max}}$). Trạng thái trực quan thay đổi theo tỷ lệ thời gian còn lại $r = \frac{t_{\text{left}}}{t_{\text{max}}}$:
  * $r > 0.60$: Đá vững chắc (thanh màu xanh ngọc, vết nứt mờ).
  * $0.32 < r \le 0.60$: Đá rạn nhẹ (thanh màu vàng cam, vết nứt rõ dần).
  * $r \le 0.32$: Đá sắp nứt (thanh màu đỏ, vết nứt đậm, hòn đá rung lắc liên tục cảnh báo).
* **Xử lý va chạm kết quả:**
  * *Chọn đúng:* Thú bật nhảy lên hòn đá đó, cộng điểm và tài nguyên, sinh ngay phép tính tiếp theo.
  * *Chọn sai hoặc hết giờ ($t_{\text{left}} = 0$):* xét lần lượt từ trên xuống:
    1. Đang có **Khiên Bọt Nước**: tiêu thụ khiên, **giữ nguyên Combo**.
    2. Không có khiên nhưng còn **Lá Sen Dự Phòng**: tiêu thụ $1$ lá, **Combo về $0$**, bộ đếm sạc khiên về $0$, số bước và cấp nước xiết giữ nguyên.
    3. Không còn gì: kết thúc lượt, lá sen đón thú vào bờ, mở bảng tổng kết (bảo toàn $100\%$ tài nguyên đã nhặt, không có Rương Về Đích).
  * *Màn hiện đáp án đúng* (trường hợp 1 và 2): tô sáng đá đúng và hiện phép tính đầy đủ trong $2.0\text{ giây}$, chạm để bỏ qua sau $0.65\text{ giây}$. Cả hai đồng hồ đều dừng.
  * *Số Lá Sen Dự Phòng mỗi lượt:* Thư Giãn $2$, Nhịp Nhanh $1$, Siêu Tốc $0$. Không cộng dồn sang lượt sau.
  * *Sổ Ôn Tập:* phép tính vừa sai được lưu lại (tối đa $20$ câu mỗi vùng). Mỗi câu mới có $25\%$ khả năng lấy từ sổ; trả lời đúng $2$ lần thì xóa khỏi sổ. Không ra lại một phép tính đã xuất hiện trong $5$ câu gần nhất.

### 3.3. Ba mức Tốc Độ Đá Nứt (Pace Tiers)
Người chơi chọn mức tốc độ **trước khi bắt đầu lượt**; mức này khóa đến hết lượt để kỷ lục và phần thưởng không bị lách bằng cách đổi mức giữa chừng.

| Mã mức | Tên chế độ | Thời gian đá gốc ($t_{\text{base}}$) | Lá Sen Dự Phòng | Hệ số Điểm ($M_{\text{pace}}$) | Quyền lợi tài nguyên cộng thêm |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Tier 1** | Thư Giãn | $12.0\text{s}$ | $2$ | $1.0\times$ | Mức thưởng cơ bản của Vùng đang chọn |
| **Tier 2** | Nhịp Nhanh | $6.0\text{s}$ | $1$ | $2.0\times$ | $+1$ Quả Mọng mỗi bước; $+2$ Xu Gỗ mỗi lần nổ Combo |
| **Tier 3** | Siêu Tốc | $3.0\text{s}$ | $0$ | $3.5\times$ | Nhân đôi Quả Mọng & Xu Gỗ; rơi $+1$ Tinh Thể Suối mỗi bội số $5$ Combo ở **mọi vùng** |
**Hệ số thời gian theo Vùng ($K_{\text{zone}}$):** phép tính dài cần nhiều giờ hơn để đọc, nên thời gian đá gốc được nhân thêm:

| Vùng 1 | Vùng 2 | Vùng 3 | Vùng 4 |
| :---: | :---: | :---: | :---: |
| $1.0$ | $1.5$ | $1.0$ | $1.6$ |

### 3.3b. Chế độ Thong Thả (không tính giờ)
* Mã mức $4$, hiển thị đầu tiên trong hàng chọn tốc độ. Lượt gồm đúng $20$ câu, không có đồng hồ, đá nứt, nước xiết, Nước Rút, thưởng Phản Xạ hay Đóng Băng.
* Trả lời sai không kết thúc lượt: hiện đáp án đúng, Combo về $0$ (trừ khi có khiên), câu sai vào Sổ Ôn Tập.
* Hệ số Điểm $0.5\times$; tài nguyên và Rương Về Đích tính như Tier 1. Kỷ lục lưu ở khóa `"<vùng>-4"`.

### 3.4. Cơ chế Dòng Nước Xiết (Dynamic Rush)
Để tăng kịch tính khi người chơi giữ mạch đúng dài trong một lượt:
* Cứ mỗi $6$ bước nhảy đúng trong lượt, cấp độ nước xiết tăng thêm $1$ bậc, tối đa $5$ bậc (tại mốc $30$ bước):
  $$L_{\text{rush}} = \min\left(5, \left\lfloor \frac{\text{steps}}{6} \right\rfloor\right)$$
* Thời gian đá nứt giảm $6\%$ mỗi bậc, áp dụng cho Nhịp Nhanh và Siêu Tốc (tối đa giảm $30\%$, không cần mức sàn riêng). **Thư Giãn không có nước xiết** ($L_{\text{rush}} = 0$), thời gian giữ nguyên cả lượt:
  $$t_{\text{max}} = t_{\text{base}} \times K_{\text{zone}} \times \left(1 - 0.06 \times L_{\text{rush}}\right)$$
* Bù lại, người chơi được cộng thêm $+0.25\times$ hệ số Điểm cho mỗi bậc nước xiết.

---

## 4. HỆ THỐNG VÙNG TOÁN HỌC & CÔNG THỨC TÍNH ĐIỂM

### 4.1. Bốn Vùng Đất Toán Học
**Quy tắc quan trọng:** Cấp độ tiến hóa của thú dùng để **mở khóa** vùng đất mới, nhưng sau khi mở khóa, người chơi **được tự do chọn quay lại bất kỳ vùng thấp hơn nào** (ví dụ: thú Cấp 4 quay về Vùng 1 bật chế độ *Siêu Tốc* $3.0\text{s}$ để luyện phản xạ hoặc thư giãn). **Kỷ lục Điểm Trí Tuệ** và **Kỷ lục Bước nhảy** lưu riêng theo từng cặp **Vùng × Tốc độ** ($12$ ô), để người chơi Thư Giãn vẫn có kỷ lục của mình để phá.

| Vùng | Tên Vùng | Yêu cầu mở | Nội dung & Thuật toán sinh phép tính | Lỗi sai thật dùng làm bẫy | Thưởng gốc của Vùng |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **1** | **Suối Mầm Xanh** | Thú Cấp 1 | Cộng & Trừ phạm vi $20$ ($a, b \ge 1$; $a + b \le 20$; $a \le 20$, $a - b \ge 1$) | Đếm thừa / thiếu $1$ | $1$ Quả Mọng/bước; Hệ số Gỗ $= 1$; Tinh Thể $= 0$ |
| **2** | **Thác Rồng Nhỏ** | Thú Cấp 2 | Cộng & Trừ hai chữ số ($11 \le a, b \le 99$, kết quả trong $[5, 99]$) | Quên nhớ / quên mượn (lệch $\pm 10$) | $2$ Quả Mọng/bước; Hệ số Gỗ $= 2$; Tinh Thể $= 0$ |
| **3** | **Hồ Tinh Anh** | Thú Cấp 3 | Nhân: $a \times b$; Chia: $(a \times b) : b = a$; với $a, b \in [2, 9]$ | Nhầm sang ô kề trong bảng cửu chương: $a(b \pm 1)$, $(a \pm 1)b$ | $2$ Quả Mọng/bước; Hệ số Gỗ $= 3$; $+1$ Tinh Thể mỗi $3$ Combo |
| **4** | **Đỉnh Thông Thái** | Thú Cấp 4 | $a \times b + c$; $a \times b - c \ge 1$ (với $a, b \in [2, 9]$, $c \in [1, 9]$); $(a + b) \times c$ (với $a + b \le 10$, $c \in [2, 9]$). Kết quả tối đa $90$ | Sai thứ tự phép tính: $a(b + c)$, $a + b \times c$; quên $c$; nhầm dấu | $3$ Quả Mọng/bước; Hệ số Gỗ $= 4$; $+2$ Tinh Thể mỗi $3$ Combo |
**Quy tắc tạo 2 đáp án bẫy (chung cho mọi vùng):**
1. Bốc đều hạng của đáp án đúng trong ba số: nhỏ nhất, ở giữa hoặc lớn nhất. Nếu không đủ số $\ge 0$ ở phía dưới thì lấy bù ở phía trên.
2. Mỗi bẫy ưu tiên lỗi sai thật ở bảng trên ($60\%$), còn lại lấy lệch $\pm 1, \pm 2, \pm 3, \pm 4, \pm 10$.
3. Ba số phải khác nhau, là số nguyên $\ge 0$; vị trí Trái / Giữa / Phải xáo ngẫu nhiên.

Mã tham khảo đã chạy thử nằm ở **Phụ lục A**.

### 4.2. Công thức Tính Điểm Trí Tuệ (Mỗi bước nhảy đúng)
Gọi $Z \in \{1, 2, 3, 4\}$ là số thứ tự Vùng đang chơi và $r = \frac{t_{\text{left}}}{t_{\text{max}}}$ là tỷ lệ thời gian đá còn lại lúc chọn đáp án:

1. **Điểm nền theo Vùng:**
   $$P_{\text{base}} = 100 \times Z$$
2. **Điểm thưởng Phản Xạ Chớp Nhoáng** (nếu $r \ge 0.60$ và không dùng Đóng Băng ở bước này, hệ thống ghi nhận thêm $1$ lần *Phản xạ nhanh* và bật hiệu ứng tia chớp):
   $$P_{\text{reflex}} = \text{round}\left(P_{\text{base}} \times 0.6 \times r\right)$$
3. **Tổng Hệ số Tốc Độ thời gian thực:**
   $$M_{\text{total}} = M_{\text{pace}} + 0.25 \times L_{\text{rush}} + B_{\text{sprint}}$$
   *(Trong đó $B_{\text{sprint}} = 0.5$ khi thời gian lượt $\le 15\text{s}$, ngược lại $B_{\text{sprint}} = 0$).*
4. **Hệ số Chuỗi Combo** (tính theo `combo` trước khi cộng bước mới, tối đa $+100\%$ tại mốc $20$ Combo):
   $$M_{\text{combo}} = 1 + 0.05 \times \min(\text{combo}, 20)$$
5. **Điểm nhận được của bước nhảy:**
   $$P_{\text{step}} = \text{round}\left((P_{\text{base}} + P_{\text{reflex}}) \times M_{\text{total}} \times M_{\text{combo}}\right)$$
> **Ví dụ để kiểm thử:** Vùng 3, Nhịp Nhanh, $r = 0.7$, nước xiết bậc $2$, combo trước bước là $8$, chưa vào Nước Rút: $P_{\text{base}} = 300$, $P_{\text{reflex}} = 126$, $M_{\text{total}} = 2.5$, $M_{\text{combo}} = 1.4$ $\rightarrow$ $P_{\text{step}} = 1491$.

### 4.3. Công thức Rơi Tài Nguyên & Rương Về Đích
**Quy ước:** phần rơi tài nguyên dùng `combo` **sau khi** đã cộng bước vừa nhảy (khác với công thức điểm ở Mục 4.2, dùng `combo` trước khi cộng).
* **Quả Mọng (nhận ở mọi bước đúng):**
  * Chế độ Thư Giãn (Tier 1): $R_{\text{berry}} = B_{\text{zone}}$
  * Chế độ Nhịp Nhanh (Tier 2): $R_{\text{berry}} = B_{\text{zone}} + 1$
  * Chế độ Siêu Tốc (Tier 3): $R_{\text{berry}} = \max(B_{\text{zone}} + 2, 2 \times B_{\text{zone}})$
* **Xu Gỗ (nhận từ mốc $\text{combo} \ge 3$ trở đi ở mỗi bước đúng):**
  * Giá trị gốc theo tốc độ:
    * Tier 1: $W = W_{\text{zone}}$
    * Tier 2: $W = W_{\text{zone}} + 2$
    * Tier 3: $W = 2 \times W_{\text{zone}} + 2$
  * Nếu thú đạt **Cấp 4** (có nội tại *Hào Quang Thông Thái*): $R_{\text{wood}} = 2 \times W$ (ngược lại $R_{\text{wood}} = W$).
* **Tinh Thể Suối (nguyên liệu hiếm):**
  * Rơi theo Vùng (Vùng 3 & 4): Khi $\text{combo} \ge 3$ và $\text{combo} \bmod 3 = 0$, nhận $+1$ (Vùng 3) hoặc $+2$ (Vùng 4).
  * Rơi theo Siêu Tốc (Tier 3): Khi $\text{combo} \ge 5$ và $\text{combo} \bmod 5 = 0$, nhận thêm $+1$ ở **mọi vùng**.
* **Rương Về Đích (khi hoàn thành đủ $75\text{s}$ và $\text{steps} > 0$):**
  * Điểm thưởng đích: $+15\%$ tổng điểm tích lũy trong lượt ($\text{round}(0.15 \times P_{\text{run}})$).
  * Quả Mọng thưởng: $+(2 + B_{\text{zone}})$.
  * Xu Gỗ thưởng: $+(8 + 4 \times W_{\text{zone}})$ (nhân đôi nếu thú ở Cấp 4).
  * Tinh Thể thưởng: $+1$ (nếu chơi ở Vùng 3, Vùng 4 hoặc bật chế độ Siêu Tốc Tier 3).

---

## 5. HỆ THỐNG THÚ CƯNG TIẾN HÓA 4 CẤP & KỸ NĂNG

Người chơi dùng **Quả Mọng** tại màn hình Tổ Ấm để cho thú ăn ($1\text{ Quả Mọng} = 1\text{ XP}$; có nút "Cho ăn hết"). Các kỹ năng ở cấp sau **kế thừa cộng dồn** kỹ năng của cấp trước:

| Cấp | Tên Thú Cưng | Mốc XP cộng dồn | Số Quả Mọng cần thêm | Mở khóa Vùng | Tên & Cơ chế Kỹ năng hỗ trợ |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **1** | **Trứng Mầm Xanh** | $0\text{ XP}$ | Mặc định | Vùng 1 | **Khởi Đầu Thuần Khiết:** Chưa có kỹ năng phụ trợ, Lá Sen Dự Phòng (Mục 3.2) che chở người chơi trong lúc làm quen nhịp nhảy. |
| **2** | **Bé Rồng Nước** | $60\text{ XP}$ | $+60$ quả | Vùng 2 | **Khiên Bọt Nước (Bị động):** Cứ mỗi $5$ bước nhảy đúng liên tiếp khi chưa có khiên sẽ tự tạo lớp bong bóng bảo vệ $1$ lần chọn sai hoặc hết giờ. Tối đa giữ $1$ khiên; sau khi vỡ, đếm lại từ $0$. |
| **3** | **Linh Thú Suối Nguồn** | $240\text{ XP}$ | $+180$ quả | Vùng 3 | **Đóng Băng Đá (Chủ động - Nút trên màn hình):** Tích đủ $6$ bước đúng để sạc đầy kỹ năng. Khi kích hoạt, đóng băng thanh thời gian đá nứt trong $5.0\text{ giây}$ để bình tĩnh tính toán. Đồng hồ lượt chơi **vẫn chạy**; bước đang đóng băng không nhận thưởng Phản Xạ. Hết tác dụng ngay khi nhảy. |
| **4** | **Rồng Thông Thái** | $600\text{ XP}$ | $+360$ quả | Vùng 4 | **Hào Quang Thông Thái (Nội tại):** Nhân đôi ($2\times$) sản lượng Xu Gỗ nhận được từ chuỗi Combo và Rương Về Đích ở tất cả các vùng đất. |
### 5.1. Bậc Thân Thiết (sau Cấp 4)
Thú đạt Cấp 4 vẫn ăn được: mỗi $150$ Quả Mọng tăng $1$ **Bậc Thân Thiết**, tối đa $10$ bậc. Mỗi bậc mở một phần thưởng chỉ để ngắm, dùng lại đồ họa sẵn có: đổi màu thú, hiệu ứng khi nhảy, lời thoại hoặc điệu nhảy ở Tổ Ấm. Không tăng sức mạnh.

---

## 6. HỆ THỐNG XÂY DỰNG TỔ ẤM (4 GÓC CỐ ĐỊNH)

* Màn hình Tổ Ấm sử dụng cơ chế **vị trí cố định** ($4$ góc mỗi nơi, thêm ngôi nhà ở giữa sân) thay vì kéo-thả tự do nhằm tối ưu trải nghiệm trên màn hình nhỏ và tiết kiệm khối lượng sản xuất đồ họa.
* **Bố cục (v1.7):** Tổ Ấm có $4$ nơi: **Sân vườn, Phòng khách, Phòng ngủ, Nhà bếp**. Đổi nơi bằng hàng nút trong bảng, hoặc chạm vào ngôi nhà ngoài sân để vào Phòng khách. Tường, sàn, rèm và thảm đẹp dần theo cấp của **Ngôi nhà**.
* **Nguyên tắc:** mỗi món lớn dần, không thay bằng món khác. $7$ món chính có $5$ cấp, $10$ món phụ có $3$ cấp, tổng cộng $65$ sao. Ngôi nhà có sẵn ở Cấp 1. Màn hình mua hiện sẵn hình của cấp kế tiếp.
* Hai cấp đầu chỉ cần **Xu Gỗ**; từ Cấp 3 cần thêm **Tinh Thể Suối** (TT).

| Nơi | Món | Các cấp (Xu Gỗ) |
| :--- | :--- | :--- |
| Sân vườn | **Ngôi nhà** (`house`) | Nhà gỗ nhỏ ($0$) → Mái ngói, ống khói, hoa cửa sổ ($90$) → Thêm một tầng và ban công ($170$ + $3$ TT) → Tường trắng, mái hiên, pin mặt trời ($260$ + $5$ TT) → Biệt thự có tháp và đèn ($360$ + $8$ TT) |
| Sân vườn | **Cây trong vườn** (`garden`) | Trồng một cây non ($25$) → Cây lớn hơn, thêm hoa ($70$) → Cây ra quả, có xích đu ($140$ + $3$ TT) → Dây đèn, ghế và hàng rào ($220$ + $6$ TT) → Nhà trên cây và đèn lồng ($300$ + $9$ TT) |
| Sân vườn | **Khu vui chơi** (`play`) | Một chiếc xích đu ($25$) → Thêm cầu trượt ($70$) → Tháp leo và bóng ($140$ + $4$ TT) |
| Sân vườn | **Vườn rau** (`veg`) | Luống mầm xanh ($20$) → Cà rốt, cà chua, bù nhìn ($55$) → Nhà kính và bí ngô ($110$ + $4$ TT) |
| Sân vườn | **Hồ nước** (`water`) | Đào một hồ nhỏ ($30$) → Viền đá và hoa súng ($75$) → Hồ rộng hơn, có vịt con ($150$ + $3$ TT) → Đài phun nước và đèn hồ ($230$ + $6$ TT) → Thác nước và cầu trượt ($310$ + $9$ TT) |
| Phòng khách | **Phòng khách** (`sofa`) | Một chiếc ghế bành ($20$) → Ghế đôi và gối ôm ($60$) → Ghế lớn, thảm, đèn đứng ($110$ + $3$ TT) → Ghế ba chỗ và tivi ($170$ + $5$ TT) → Chậu cây và một chú mèo ($230$ + $8$ TT) |
| Phòng khách | **Kệ sách** (`study`) | Kệ nhỏ với vài cuốn sách ($35$) → Thêm một tầng, thêm sách ($85$) → Ba tầng, quả địa cầu, đèn ($170$ + $3$ TT) → Kệ trắng có đèn, thang, ghế ($250$ + $6$ TT) → Thư viện vòm, kính thiên văn ($340$ + $9$ TT) |
| Phòng khách | **Đàn piano** (`piano`) | Đàn phím điện tử ($30$) → Piano gỗ ($80$) → Đại dương cầm ($160$ + $4$ TT) |
| Phòng khách | **Lò sưởi** (`fire`) | Lò sưởi gạch nhỏ ($25$) → Ống khói và đồng hồ ($70$) → Lò sưởi trắng, treo tất ($140$ + $4$ TT) |
| Phòng ngủ | **Giường ngủ** (`bed`) | Giường gỗ nhỏ ($20$) → Nệm dày, gối và chăn mới ($60$) → Đầu giường, thảm, gấu bông ($120$ + $3$ TT) → Giường trắng có màn che ($180$ + $6$ TT) → Giường mây, trăng sao, đèn ($250$ + $9$ TT) |
| Phòng ngủ | **Tủ quần áo** (`closet`) | Giá treo đồ ($20$) → Tủ gỗ hai cánh ($60$) → Tủ lớn có gương ($120$ + $4$ TT) |
| Phòng ngủ | **Bàn học** (`desk`) | Bàn nhỏ và một cuốn sách ($25$) → Đèn học, ghế và ngăn kéo ($65$) → Máy tính, kệ sách, cúp ($130$ + $4$ TT) |
| Phòng ngủ | **Góc đồ chơi** (`toys`) | Thùng đồ chơi ($20$) → Khối số và tàu hỏa ($55$) → Lều có đèn nhấp nháy ($110$ + $4$ TT) |
| Nhà bếp | **Nhà bếp** (`kitchen`) | Bếp nhỏ và nồi súp ($25$) → Tủ bếp và tô trái cây ($65$) → Tủ lạnh và kệ cốc ($120$ + $3$ TT) → Bếp trắng có máy hút mùi ($185$ + $5$ TT) → Đèn thả, bàn ăn và bánh kem ($250$ + $8$ TT) |
| Nhà bếp | **Bàn ăn** (`dining`) | Bàn nhỏ và tách trà ($20$) → Khăn trải, hoa, hai ghế ($60$) → Bàn tiệc và đèn chùm ($120$ + $4$ TT) |
| Nhà bếp | **Bể cá** (`fish`) | Một chú cá vàng ($25$) → Bể kính ba chú cá ($65$) → Bể lớn, san hô, rùa con ($130$ + $4$ TT) |
| Nhà bếp | **Quầy kem** (`ice`) | Xe kem nhỏ ($20$) → Thêm ô và nhiều vị ($60$) → Tiệm kem đủ sáu vị ($120$ + $4$ TT) |

* **Cả sân đẹp dần theo tổng số sao:** $4$ sao có hàng rào, $8$ sao có lối đi, $12$ sao có dây đèn, $16$ sao có khinh khí cầu, $20$ sao có cầu vồng.

> **Tổng tài nguyên để hoàn thiện $100\%$ Tổ Ấm:** $7325$ Xu Gỗ và $160$ Tinh Thể Suối. Người chơi cũ giữ nguyên cấp đang có.

### 6.0. Thú lớn dần, trang phục và dùng nội thất (v1.3)
* **Lớn dần:** chiều cao tăng theo từng Quả Mọng: $20$ cm khi mới có trứng, thêm $25$ cm mỗi cấp, tới $95$ cm ở Cấp 4, rồi thêm $5$ cm mỗi Bậc Thân Thiết (tối đa $145$ cm). Hình thú to dần theo chiều cao ở mọi màn hình.
* **Trang phục (v1.6):** $33$ món cho $7$ chỗ mặc (đầu, mắt, cổ, áo, lưng, tay cầm, giày), mỗi chỗ mặc $1$ món. Mua xong mặc ngay; thú mặc cả khi nhảy suối và ở bảng tổng kết. Chỉ để ngắm, không tăng sức mạnh. Giá từng món nằm trong `GEAR` ở `index.html`, từ $15$ đến $200$ Xu Gỗ.
* **Bộ hóa trang:** cửa hàng mở ra ở mục "Trọn bộ", cho xem trước thú khi mặc đủ. Mặc đủ bộ thì thú có câu nói riêng và mỗi cú nhảy có hiệu ứng riêng.

| Bộ | Các món | Hiệu ứng khi nhảy |
| :--- | :--- | :--- |
| Cướp Biển | Mũ cướp biển, bịt mắt, áo kẻ sọc, ống nhòm | Đồng vàng |
| Ca Sĩ | Tai nghe, kính râm, đàn ghi ta, giày trượt | Nốt nhạc |
| Phù Thủy | Mũ phù thủy, kính ngôi sao, nơ bướm, đũa thần | Ngôi sao |
| Siêu Nhân | Mặt nạ, đồ siêu nhân, áo choàng, giày thể thao | Tia chớp |
| Phi Hành Gia | Mũ và đồ phi hành gia, ba lô phản lực, giày tên lửa | Ngôi sao |
| Hoàng Gia | Vương miện, huy chương, váy xòe, cánh bướm | Trái tim |

* **Món lẻ:** mũ rơm, mũ lưỡi trai, khăn len, vòng chuông, quần yếm, ba lô, bóng bay, kẹo mút, ủng đi mưa.
* **Dùng nội thất:** chạm vào một món (hoặc để thú tự đi dạo), thú sẽ tới dùng món đó: ngủ, tắm, đọc sách, đàn, ăn… Mỗi bậc nội thất có câu nói riêng.
* **Bảng tổng kết lượt** giới thiệu món trang phục rẻ nhất chưa có và số Gỗ còn thiếu.

### 6.0b. Cơ sở cân bằng hiện tại (v1.7, mô phỏng)
Số lượt (trung vị), luôn chơi Thư Giãn ở vùng cao nhất đã mở. Tốc độ và độ chính xác của người chơi là **giả định**. Chạy lại bằng `python3 tools/balance_sim.py`.

| Người chơi giả định | Món đầu tiên | Thú Cấp 4 | Đủ nội thất và trang phục |
| :--- | :---: | :---: | :---: |
| Bé làm chậm | $1$ | $34$ | $189$ |
| Bé quen tính | $1$ | $19$ | $123$ |
| Người tính thạo | $1$ | $8$ | $57$ |

### 6.1. Cơ sở cân bằng của v1.1 (mô phỏng cũ, chỉ để tham khảo)
Số lượt chơi (trung vị) để hoàn thành, mô phỏng $300$ hành trình mỗi nhóm, luôn chơi Thư Giãn ở vùng cao nhất đã mở:

| Người chơi giả định | Thú Cấp 4: v1.0 → v1.1 | Đủ 12 sao: v1.0 → v1.1 |
| :--- | :---: | :---: |
| Trẻ đang học (đúng $85$–$93\%$, nghĩ khoảng $3$–$6$ giây/câu) | $6 \rightarrow 19$ | $25 \rightarrow 41$ |
| Người chơi thạo (đúng $94$–$98\%$, nghĩ khoảng $1.3$–$3.2$ giây/câu) | $2 \rightarrow 8$ | $5 \rightarrow 17$ |

Tốc độ và độ chính xác ở trên là **giả định**, chưa phải số đo người chơi thật. Đặt mọi giá, mốc XP, hệ số vào một tệp cấu hình (`balance.json`) để chỉnh sau khi chơi thử.

---

## 7. GIAO DIỆN (UI/UX), ĐIỀU KHIỂN & ÂM THANH (GAME FEEL)

### 7.1. Bố cục màn hình chính
1. **Thanh Header cố định trên cùng:** Logo game, số lượng **Quả Mọng**, **Xu Gỗ**, **Tinh Thể Suối**, **Chuỗi ngày luyện tập (Streak)** và nút Bật/Tắt âm thanh. Trên điện thoại dọc chỉ giữ $3$ tài nguyên và nút âm thanh; Kỷ lục và Streak chuyển vào Overlay Chuẩn bị nhảy.
2. **Thanh Tab chuyển đổi 2 khu vực:**
   * `Suối Toán Học` (Màn hình chơi chính).
   * `Tổ Ấm Thú Cưng` (Hiển thị huy hiệu thông báo đỏ `Nâng cấp!` tự động nảy lên mỗi khi người chơi đủ Quả Mọng lên cấp thú hoặc đủ tài nguyên mua món nội thất tiếp theo).
3. **Các hộp thoại (Modal/Overlay):**
   * *Overlay Chuẩn bị nhảy:* Tóm tắt thú hiện tại, vùng đang chọn, hệ số tốc độ và nút bắt đầu lượt $75\text{s}$.
   * *Overlay Tổng kết lượt:* Phân biệt rõ 2 trạng thái (Về Bờ Đích $75\text{s}$ hoặc Lá Sen Cứu Hộ), hiển thị lại mọi câu đã sai trong lượt kèm đáp án đúng, bảng Điểm Trí Tuệ, số pha phản xạ nhanh, tài nguyên thu hoạch và băng rôn Kỷ Lục Mới.
   * *Modal Tiến hóa rực rỡ:* Vinh danh ngoại hình mới, vùng toán mới mở và mô tả kỹ năng mới.

### 7.1b. Phần bổ sung v1.2
* **Biểu cảm thú:** vui khi nhảy đúng hoặc combo $\ge 3$; lo khi đá còn $r \le 0.32$ hoặc vừa trả lời sai; bình thường ở các lúc khác.
* **Nội thất cử động:** đom đóm, hoa, mây, thác nước và sao chuyển động nhẹ; tắt khi máy bật giảm chuyển động.
* **Mục tiêu mỗi ngày:** một mục tiêu theo ngày (giờ thiết bị) và cấp thú, ví dụ "Đúng 8 câu nhân 7". Thưởng một lần $15$ Quả Mọng, $20$ Xu Gỗ, thêm $2$ Tinh Thể nếu thú từ Cấp 3. Bỏ lỡ không bị phạt.
* **Trang phụ huynh** (trong Cài đặt): số câu đúng $7$ ngày, tỷ lệ đúng theo phép tính và theo bảng nhân, câu chờ ôn. Chỉ gợi ý phần yếu khi có từ $8$ câu và tỷ lệ đúng dưới $85\%$. Dữ liệu không rời thiết bị.
* **Ngôn ngữ:** tiếng Việt và tiếng Anh, tự chọn lần đầu theo thiết bị, đổi được bất cứ lúc nào. Font: Lexend.

### 7.2. Hệ thống điều khiển đa thiết bị
* **Cảm ứng / Chuột:** Chạm trực tiếp vào $1$ trong $3$ hòn đá để nhảy; bấm nút `Đóng Băng Đá` trên thanh kỹ năng; chạm vào thú ở Tổ Ấm để xem lời thoại ngẫu nhiên theo cấp độ.
* **Bàn phím (PC/Laptop):**
  * **Chỉ ba phím mũi tên để nhảy**, in ngay dưới mỗi hòn đá trên máy tính. Ngoài ra chỉ có `Enter` để bắt đầu; không có phím nào khác để trẻ khỏi phải nhớ nhiều. Đóng Băng và Tạm dừng dùng nút trên màn hình.
  * Phím `ArrowLeft`: Nhảy Đá Trái.
  * Phím `ArrowUp`: Nhảy Đá Giữa.
  * Phím `ArrowRight`: Nhảy Đá Phải.
  * Phím `Enter`: Bắt đầu nhanh lượt chơi mới từ màn hình chờ / màn hình tổng kết.
  * Chặn hành vi mặc định của trình duyệt với các phím trên (cuộn trang, bấm lại nút đang focus) và bỏ qua phím giữ lặp (`event.repeat`).
* **Trợ năng:** Trạng thái đá phân biệt bằng cả vết nứt lẫn màu; tôn trọng `prefers-reduced-motion` (tắt rung lắc); vùng chạm mỗi hòn đá tối thiểu $64 \times 64$ px; số trên đá tối thiểu $28$ px.

### 7.3. Danh mục Âm thanh & Hiệu ứng (Audio & VFX Checklist)
* **SFX Bật nhảy thường (`jump`):** Âm đôi cao dần tươi sáng khi nhảy đúng.
* **SFX Chuỗi Combo (`combo`):** Hợp âm 3 nốt reo vui từ mốc Combo $\ge 3$.
* **SFX Tạo/Đỡ Khiên (`shield`):** Tiếng bong bóng nước ngân vang trong trẻo.
* **SFX Đóng Băng (`freeze`):** Tiếng pha lê băng sắc nét kèm hiệu ứng phát sáng xanh dương trên thanh thời gian.
* **SFX Nước Rút $15\text{s}$ (`sprint`):** Âm báo khẩn trương nhẹ khi bước vào $15\text{ giây}$ cuối lượt.
* **SFX Nước bắn lá sen (`splash`):** Âm trầm ấm êm tai (không dùng âm còi báo lỗi chói gắt gây ức chế).
* **SFX Về Đích (`finish`) & Tiến Hóa (`evolve`):** Nhạc hiệu fanfare chiến thắng $4\text{--}5$ nốt.
* **VFX Chữ nổi (`floating text`):** Bay nhẹ lên trên đầu thú mỗi bước nhảy hiển thị rõ `+Điểm`, `+Quả`, `+Gỗ`, `+Tinh Thể`.

---

## 8. ĐẶC TẢ KỸ THUẬT & CẤU TRÚC LƯU TRỮ (OFFLINE DATA SCHEMA)

### 8.1. Quy tắc tính Chuỗi ngày luyện tập (Daily Streak)
Chuỗi ngày chỉ tính khi người chơi **kết thúc một lượt có ít nhất $1$ bước đúng**, không tính khi chỉ mở game. Gọi $d$ là số ngày lịch (giờ thiết bị) giữa hôm nay và `lastPlayedDate`:
* `lastPlayedDate = null` (lượt đầu tiên): `streakDays = 1`.
* $d = 0$: giữ nguyên.
* $d = 1$: `streakDays + 1`.
* $d > 1$: cần $d - 1$ **Lá Nghỉ**. Đủ lá thì trừ lá và `streakDays + 1`; không đủ thì `streakDays = 1`, giữ nguyên số lá.
* $d < 0$ (đồng hồ bị chỉnh lùi): giữ nguyên `streakDays` và `lastPlayedDate`.
* **Lá Nghỉ:** bắt đầu có $1$, nhận thêm $1$ mỗi khi chuỗi chạm bội số của $7$, giữ tối đa $2$. Trừ tự động, không cần thao tác.

### 8.2. Cấu trúc JSON lưu trữ cục bộ (`LocalStorage` / File Save)
Đội ngũ lập trình sử dụng thống nhất cấu trúc dữ liệu sau để đảm bảo tương thích khi nâng cấp phiên bản:

```json
{
  "saveVersion": 2,
  "lang": "vi",
  "skin": -1,
  "own": ["straw", "cape"],
  "wear": { "hat": "straw", "back": "cape" },
  "stats": { "mul": [12, 1], "7": [4, 1] },
  "days": { "2026-12-27": [19, 1] },
  "daily": { "date": "2026-12-27", "id": 3, "k": 7, "n": 6, "done": false },
  "berries": 0,
  "wood": 0,
  "crystals": 0,
  "best": {
    "1-1": { "score": 0, "steps": 0 }
  },
  "legacyBestScoreByZone": null,
  "reviewQueue": { "1": [], "2": [], "3": [], "4": [] },
  "paceTier": 1,
  "streakDays": 0,
  "restLeaves": 1,
  "lastPlayedDate": null,
  "soundOn": true,
  "petLevel": 1,
  "petXp": 0,
  "bondLevel": 0,
  "bondXp": 0,
  "selectedZone": 1,
  "home": { "bed": 0, "garden": 0, "water": 0, "study": 0 }
}
```

* `stats` và `days` lưu cặp `[số câu đúng, số câu sai]`; `days` giữ tối đa $14$ ngày. `skin` là số thứ tự màu thú, $-1$ là màu gốc.
* Khóa của `best` là `"<vùng>-<tốc độ>"`, ví dụ `"3-2"` là Vùng 3, Nhịp Nhanh. Ô chưa có nghĩa là chưa chơi.
* Mỗi phần tử của `reviewQueue` có dạng `{ "text": "7 × 8", "ans": 56, "smart": [48, 64, 49, 63], "correct": 0 }`; `correct` là số lần đã trả lời đúng khi ôn.
* **Chuyển đổi từ v1.0** (tệp không có `saveVersion`): giữ nguyên `petLevel` và nội thất đã mua; đặt `petXp = max(petXp, mốc XP mới của petLevel)`; chép kỷ lục cũ sang `legacyBestScoreByZone` chỉ để xem, vì không biết chúng đạt ở tốc độ nào.
* **Chống mất dữ liệu:** Safari có thể xóa `localStorage` của trang web sau $7$ ngày dùng trình duyệt mà không ghé lại trang. Vì vậy cần: hỗ trợ "Thêm vào màn hình chính" (PWA), gọi `navigator.storage.persist()`, và có nút **Xuất / Nhập tệp lưu**.
* Đọc tệp lưu trong `try/catch`; dữ liệu hỏng thì giữ bản sao dưới khóa khác rồi tạo mới, không ghi đè.

> **Công cụ thử nghiệm:** nút tặng tài nguyên chỉ hiện khi mở game với `?debug` ở cuối địa chỉ.

---

## 9. LỘ TRÌNH TRIỂN KHAI & TIÊU CHÍ NGHIỆM THU BÀN GIAO

### Giai đoạn 1: Core Gameplay (MVP)
* [ ] Hoàn thiện thuật toán sinh phép tính và $2$ đáp án bẫy không trùng lặp cho cả $4$ Vùng; kiểm thử tự động $100\,000$ câu mỗi vùng: không trùng, không âm, đáp án đúng ở giữa khoảng $1/3$ số lần.
* [ ] Vận hành mượt đồng hồ lượt chơi $75\text{s}$, thanh đá nứt $3$ tốc độ, Lá Sen Dự Phòng, Sổ Ôn Tập, tự tạm dừng khi rời tab, cơ chế nước xiết mỗi $6$ bước và thưởng Nước Rút $15\text{s}$ cuối.
* [ ] Hỗ trợ đầy đủ thao tác chạm cảm ứng và phím tắt bàn phím, không xảy ra lỗi bấm đúp (double-click lock) trong thời gian diễn hoạt nhảy.

### Giai đoạn 2: Progression & Meta-game (Nuôi Thú & Tổ Ấm)
* [ ] Hoàn thiện $4$ cấp tiến hóa thú kèm $3$ kỹ năng hoạt động đúng mô tả (*Khiên Bọt Nước*, *Đóng Băng Đá*, *Hào Quang Thông Thái*).
* [ ] Cho phép chuyển đổi tự do giữa các Vùng toán học đã mở khóa bất cứ lúc nào.
* [ ] Hiển thị và nâng cấp chính xác $4$ góc Tổ Ấm ($17$ món) khớp bảng giá Xu Gỗ và Tinh Thể Suối.
* [ ] Kiểm thử chuyển đổi tệp lưu v1.0 → v1.1, Xuất / Nhập tệp lưu, và chuỗi ngày với Lá Nghỉ.

### Giai đoạn 3: Hoàn thiện Đồ họa, Âm thanh & Đóng gói (Polish)
* [ ] Thay thế/tinh chỉnh bộ Sprite/Animation chính thức cho $4$ cấp thú cưng và $17$ món nội thất theo phong cách màu nước ấm áp (*Cozy*).
* [ ] Tích hợp đầy đủ bộ SFX phản hồi tức thì và kiểm tra lưu trữ ngoại tuyến an toàn khi tắt/mở lại ứng dụng.
* [ ] Ẩn thanh công cụ Sandbox Debug và kiểm thử hiển thị responsive trên màn hình điện thoại dọc, máy tính bảng và trình duyệt máy tính.

### Giai đoạn 4: Chơi thử & Phát hành
* [ ] Cho $5$–$10$ người thật (gồm trẻ đúng độ tuổi) chơi thử; ghi thời gian trả lời, tỷ lệ đúng, tỷ lệ về đích theo vùng rồi chỉnh `balance.json`. Mục tiêu: về đích $70$–$85\%$ ở Thư Giãn.
* [ ] Phát hành bản web, thu góp ý, sau đó mới đóng gói Android / iOS.

---

## 10. NHẬT KÝ THAY ĐỔI (v1.0 → v1.1)

| Mục | Thay đổi | Lý do |
| :--- | :--- | :--- |
| 3.2 | Thêm Lá Sen Dự Phòng ($2 / 1 / 0$) và màn hiện đáp án đúng | Ở v1.0, người mới sai một câu là hết lượt; trái với "Thất bại an toàn" |
| 3.2 | Thêm Sổ Ôn Tập | Câu sai quay lại để thực sự học được |
| 3.1 | Tự tạm dừng khi rời tab, che phép tính | v1.0 chưa quy định |
| 3.3 | Khóa tốc độ trong lượt; thêm hệ số thời gian theo Vùng | Tránh lách thưởng; Vùng 4 cần thời gian đọc |
| 3.4 | Nước xiết giảm theo $\%$, bỏ mức sàn | Ở v1.0, sàn của Tier 1 và Tier 2 không bao giờ chạm tới ($6.75 > 5.0$; $2.75 > 2.6$) |
| 4.1 | Đáp án bẫy mới, làm rõ phạm vi $a, b, c$ | Ở v1.0, số ở giữa đúng $56$–$57\%$ số lần |
| 4.1, 8.2 | Kỷ lục theo Vùng × Tốc độ | Điểm khác tốc độ không so sánh được |
| 4.2, 5 | Làm rõ Đóng Băng và thưởng Phản Xạ | Tránh đóng băng để luôn nhận thưởng nhanh |
| 4.3 | Quy ước `combo` sau khi cộng bước | v1.0 không nói rõ trước hay sau |
| 5, 6 | Tăng mốc XP và giá nội thất | Người chơi thạo hoàn thành toàn bộ v1.0 sau khoảng $5$ lượt |
| 5.1 | Thêm Bậc Thân Thiết | Quả Mọng vô dụng sau Cấp 4 |
| 8.1 | Streak tính theo lượt chơi, có Lá Nghỉ | Giảm áp lực; xử lý chỉnh đồng hồ |
| 6, 4.3 (v1.7) | Ngôi nhà, $3$ phòng trong nhà, thêm $13$ món nội thất; tăng Xu Gỗ của Rương Về Đích | Góp ý: chỉ $4$ món là ít, chưa giống ngôi nhà |
| 6.0 (v1.6) | $33$ món cho $7$ chỗ mặc, $6$ bộ hóa trang | Góp ý: trang phục ít và trùng loại, toàn là mũ |
| 6 (v1.5) | Nội thất là một món lớn dần qua $5$ cấp thay vì $3$ món khác nhau; sân đẹp dần theo số sao | Góp ý: thay món mới cho món cũ làm phần thưởng nhạt |
| 3.3, 3.4 (v1.4) | Thư Giãn $8 \rightarrow 12$ giây và bỏ nước xiết; Nhịp Nhanh $4 \rightarrow 6$ giây; Siêu Tốc $2.2 \rightarrow 3$ giây; hệ số Vùng 2 $1.25 \rightarrow 1.5$ | Mô phỏng một bé làm chậm (giả định 6–12 giây/câu) ở Thư Giãn: tỷ lệ về đích tăng từ $13$–$38\%$ lên $89$–$93\%$ |
| 7.2 (v1.3) | Chỉ dùng ba phím mũi tên, in ngay trên đá | Góp ý người chơi: dùng touchpad chậm. Phím đã có từ đầu nhưng không ai biết |
| 6.0 (v1.3) | Trang phục, thú lớn dần, thú dùng nội thất | Góp ý người chơi: phần thưởng chưa hấp dẫn vì thú không tương tác với đồ đã mua |
| 3.3b (v1.2) | Thêm chế độ Thong Thả | Cho trẻ nhỏ hoặc trẻ dễ căng thẳng vì đồng hồ |
| 7.1b, 8.2 (v1.2) | Biểu cảm thú, nội thất cử động, mục tiêu mỗi ngày, trang phụ huynh, song ngữ | Tăng gắn bó và giúp phụ huynh thấy tiến bộ |
| 8.2 | `saveVersion`, chuyển đổi, xuất / nhập | Nâng cấp an toàn, tránh mất dữ liệu trên Safari |

---

## PHỤ LỤC A. MÃ SINH PHÉP TÍNH & ĐÁP ÁN BẪY (JavaScript)

```js
const rnd = (lo, hi) => lo + Math.floor(Math.random() * (hi - lo + 1));
const pick = arr => arr[rnd(0, arr.length - 1)];

// Trả về { text, ans, smart }: smart = các lỗi sai có thật, ưu tiên làm bẫy
function makeProblem(zone) {
  if (zone === 1) {
    if (Math.random() < 0.5) {
      const a = rnd(1, 19), b = rnd(1, 20 - a);
      return { text: `${a} + ${b}`, ans: a + b, smart: [a + b - 1, a + b + 1] };
    }
    const a = rnd(2, 20), b = rnd(1, a - 1);
    return { text: `${a} − ${b}`, ans: a - b, smart: [a - b - 1, a - b + 1] };
  }
  if (zone === 2) {
    if (Math.random() < 0.5) {
      const a = rnd(11, 88), b = rnd(11, 99 - a), s = a + b;
      return { text: `${a} + ${b}`, ans: s, smart: [s - 10, s + 10] };
    }
    const a = rnd(16, 99), b = rnd(11, a - 5), d = a - b;
    return { text: `${a} − ${b}`, ans: d, smart: [d - 10, d + 10] };
  }
  if (zone === 3) {
    const a = rnd(2, 9), b = rnd(2, 9);
    if (Math.random() < 0.5)
      return { text: `${a} × ${b}`, ans: a * b,
               smart: [a * (b - 1), a * (b + 1), (a - 1) * b, (a + 1) * b] };
    return { text: `${a * b} : ${b}`, ans: a, smart: [a - 1, a + 1] };
  }
  const kind = rnd(1, 3);
  if (kind === 3) { // (a + b) × c, với a + b <= 10
    const a = rnd(1, 9), b = rnd(1, 10 - a), c = rnd(2, 9);
    return { text: `(${a} + ${b}) × ${c}`, ans: (a + b) * c,
             smart: [a + b * c, (a + b - 1) * c, (a + b + 1) * c] };
  }
  const a = rnd(2, 9), b = rnd(2, 9), c = rnd(1, 9);
  if (kind === 1)
    return { text: `${a} × ${b} + ${c}`, ans: a * b + c, smart: [a * (b + c), a * b, a * b - c] };
  if (a * b - c < 1) return makeProblem(4);
  return { text: `${a} × ${b} − ${c}`, ans: a * b - c, smart: [a * (b - c), a * b, a * b + c] };
}

// Hạng của đáp án đúng (nhỏ nhất / giữa / lớn nhất) được bốc đều,
// nên mẹo "luôn chọn số ở giữa" không còn tác dụng.
function makeChoices({ ans, smart }) {
  const maxGap = Math.max(12, Math.round(ans * 0.4));
  const ok = v => v >= 0 && v !== ans && Math.abs(v - ans) <= maxGap;
  const near = [1, 2, 3, 4, 10].flatMap(d => [ans - d, ans + d]).filter(ok);
  const good = [...new Set(smart)].filter(ok);
  const below = Math.min(rnd(0, 2), [...new Set(near)].filter(v => v < ans).length);
  const traps = [];
  const take = side => {
    const free = list => list.filter(v => side(v) && !traps.includes(v));
    const s = free(good), n = free(near);
    traps.push(pick(s.length && (Math.random() < 0.6 || !n.length) ? s : n));
  };
  for (let i = 0; i < 2; i++) take(i < below ? v => v < ans : v => v > ans);
  const out = [ans, ...traps];
  for (let i = 2; i > 0; i--) { const j = rnd(0, i); [out[i], out[j]] = [out[j], out[i]]; }
  return out;
}
```
