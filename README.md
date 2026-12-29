# Cozy Math Hopper · Bước Nhảy Trí Tuệ

A cozy mental-math game for children in grades 2 to 4 (about ages 7 to 10). Solve a question, hop to the right stone, raise a dragon and build its house. Plays in any modern browser, in Vietnamese and English.

**[Play it now](https://honganhtran.github.io/cozy-math-hopper/)** · [Giới thiệu tiếng Việt](#dành-cho-thầy-cô-và-phụ-huynh) · [Design document (Vietnamese)](docs/GDD.md)

![The game on desktop](docs/images/desktop.png)

| Hop | House | Living room | For parents |
| :---: | :---: | :---: | :---: |
| ![A run in progress](docs/images/play.png) | ![The house and yard](docs/images/nest.png) | ![The living room](docs/images/living.png) | ![Progress report for parents](docs/images/parents.png) |

## Dành cho thầy cô và phụ huynh

**Bước Nhảy Trí Tuệ** là game luyện tính nhẩm miễn phí, phù hợp cho học sinh **từ lớp 2 đến lớp 4**. Các em giải phép tính để giúp thú cưng nhảy qua suối, rồi nuôi thú lớn lên, mặc trang phục cho thú và trang trí tổ ấm.

**[Chơi ngay trên trình duyệt](https://honganhtran.github.io/cozy-math-hopper/)**, không cần cài đặt, không cần tài khoản, không có quảng cáo.

| Vùng | Nội dung luyện | Gợi ý lớp |
| :--- | :--- | :---: |
| Suối Mầm Xanh | Cộng, trừ trong phạm vi 20 | Lớp 2 |
| Thác Rồng Nhỏ | Cộng, trừ số có hai chữ số trong phạm vi 100 | Lớp 2, lớp 3 |
| Hồ Tinh Anh | Nhân, chia trong bảng từ 2 đến 9 | Lớp 3, lớp 4 |
| Đỉnh Thông Thái | Biểu thức có hai phép tính, có dấu ngoặc | Lớp 3, lớp 4 |

Mức lớp là gợi ý để tham khảo. Mọi em đều bắt đầu từ vùng đầu tiên và mở dần các vùng sau.

**Điểm phù hợp với các em**

- Sai không bị phạt nặng: game cho xem đáp án đúng, câu sai sẽ quay lại để ôn.
- Có chế độ **Thong thả** gồm 20 câu, không tính giờ, hợp với em còn chậm hoặc dễ căng thẳng.
- Trên máy tính, các em chỉ cần ba phím mũi tên để nhảy và Enter để bắt đầu.
- Phần thưởng khuyến khích các em quay lại: 33 món trang phục, 6 bộ hóa trang như cướp biển, phi hành gia, và một ngôi nhà có sân, phòng khách, phòng ngủ, nhà bếp với 17 món nội thất để xây dần.
- Chế độ Thư giãn cho 12 đến 19 giây mỗi câu tùy vùng.
- Không có bảng xếp hạng nên các em không bị so sánh với nhau.

**Gợi ý dùng trên lớp hoặc ở nhà**

1. Khởi động đầu giờ: chơi một lượt 75 giây.
2. Luyện riêng: chọn vùng đúng với bài đang học, dùng chế độ Thong thả.
3. Theo dõi: vào **Cài đặt**, chọn **Dành cho phụ huynh** để xem tỷ lệ đúng theo từng phép tính và từng bảng nhân.

**Cần biết trước:** tiến trình chỉ lưu trong trình duyệt của máy đang chơi. Nhiều em dùng chung một máy sẽ chung một thú cưng và chung số liệu. Game không hỏi tên hay thông tin cá nhân của các em.

Thầy cô có góp ý, xin gửi tại [mục Issues](https://github.com/HongAnhTran/cozy-math-hopper/issues).

## What is in the game

- Four areas, from addition up to 20 to two-step expressions, and three speeds plus an untimed mode
- Mistakes are safe: the game shows the right answer, and the question comes back later for review
- A pet that grows with every berry, evolves through four forms and reacts to how you play
- Thirty-three outfit pieces for seven slots, with six full costumes such as pirate and astronaut, and a nest where the pet uses the furniture
- A house to build: a yard, living room, bedroom and kitchen with 17 pieces that grow instead of being replaced. A hut becomes a villa, a small shelf becomes a domed library
- A daily goal and a day streak with rest days
- A report for parents: accuracy by operation and by times table
- Touch, mouse, or three arrow keys printed on the stones plus Enter to start, night colors, reduced-motion support

## Technical notes

- **One HTML file, no framework, no build step.** Plain JavaScript, CSS and inline SVG. The only outside request is the Lexend web font.
- **All art is code.** The four pet forms share one body and add parts per level. Sound effects are synthesized with the Web Audio API.
- **Answer choices that resist guessing.** In the first design, the middle number was right about 56% of the time. The generator now picks the rank of the right answer evenly and builds wrong choices from real mistakes, such as a forgotten carry or the wrong order of operations.
- **Economy balanced by simulation.** [`tools/balance_sim.py`](tools/balance_sim.py) reads the current prices from the game and plays hundreds of careers. In the first design a fluent player finished everything in about 5 runs; now it takes about 57, and about 120 for an average child, while the first reward still comes after one or two runs. Player speed and accuracy in the simulation are assumptions, not measured data.
- **Saves are versioned and validated**, with import and export by code. Nothing leaves the device.

## Changed after player feedback

- **"Using the touchpad on a laptop is slow."** Keys already worked, but nothing on screen said so. The controls are now three arrow keys, printed on the stones, and Enter to start, so children have little to remember.
- **"Rewards are not exciting, the character does not interact with them."** The pet now grows, wears outfits during runs, and walks over to sleep, swim or read with the furniture.
- **"Swapping one piece of furniture for another feels bland."** Each piece now grows through five levels, keeps what it had and gains new details.
- **"Four pieces are too few, and it does not look like a house."** The nest became a real house with four places and 17 pieces.
- **"There are few outfits and they are mostly hats."** Twelve pieces became thirty-three across seven slots, grouped into six costumes with their own hop effects.
- **"The timer is a little fast for grades 2 to 4."** Relaxed now gives 12 to 19 seconds a question and no longer speeds up during a run.

## Run it

Open `index.html` in a browser. Add `?debug` to the address when it is served over HTTP to show the testing tools.

```sh
node --test tests/*.test.js     # checks 400,000 generated questions
python3 tools/balance_sim.py    # reruns the balance simulation
```

## Credits

Game concept and original design document by [Hong Anh Tran](https://github.com/HongAnhTran). The code, artwork and rebalancing were made with Claude, an AI assistant by Anthropic, under their direction.

## License

© 2026 Hong Anh Tran. All rights reserved. You are welcome to play the game and read the code; please ask before reusing it.
