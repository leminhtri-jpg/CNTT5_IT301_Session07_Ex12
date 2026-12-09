# Bài 12. Bỏ mọi bài của một ca sĩ khỏi danh sách phát Zing MP3

## 1. Phân tích đầu vào và đầu ra

| Phương thức | Đầu vào | Giá trị trả về và trường hợp biên |
|---|---|---|
| `add_song(code, title, artist)` | Ba chuỗi `str` gồm mã bài, tên bài và tên ca sĩ | Thêm một nút vào cuối, tăng `size` một đơn vị và trả thông báo kiểu `str`. Ví dụ, `(" zm002 ", " Mưa đêm ", " hoàng lan ")` cho `Đã thêm: ZM002 - Mưa đêm - Hoàng Lan`. Nếu đây là bài đầu tiên thì `head` và `tail` cùng trỏ tới nút mới. |
| `count_by_artist(artist)` | Tên ca sĩ kiểu `str` | Trả về số nguyên. Với sáu bài mẫu, `" HOÀNG LAN "` cho kết quả `3`. Danh sách rỗng hoặc ca sĩ không có bài nào thì trả `0`. |
| `remove_by_artist(artist)` | Tên ca sĩ kiểu `str` | Gỡ mọi bài khớp, giảm `size` theo số bài đã gỡ và trả thông báo như `Đã bỏ 3 bài của Hoàng Lan.`. Nếu không có bài khớp, kể cả khi danh sách rỗng, đầu vào `" lê vy "` cho `Không có bài nào của Lê Vy.`. |
| `to_lines()` | Không có tham số ngoài `self` | Trả `list[str]` gồm các bài theo thứ tự, đánh số từ 1. Nếu rỗng thì trả `["Danh sách phát đang trống."]`. |

Tên ca sĩ được chuẩn hóa bằng `strip().title()` ở cả ba thao tác thêm, đếm và bỏ. Mã bài dùng `strip().upper()`. Tên bài chỉ dùng `strip()` để giữ cách viết ban đầu. Khi đọc một nút, phần sau dấu phân cách `" - "` cuối cùng là tên ca sĩ.

## 2. Giải pháp gỡ nút trong một lượt duyệt

Dùng `current` để chỉ nút đang xét và `previous` để chỉ nút gần nhất đã giữ lại. Ban đầu `current = head`, `previous = None`. Trước khi sửa liên kết, lưu `next_node = current.next`.

- Khi bài khớp và `previous` là `None`, nút cần bỏ đang ở đầu. Gán `head = next_node`. Nếu hai bài đầu cùng khớp thì `head` được cập nhật hai lần.
- Khi bài khớp và đã có nút giữ lại, gán `previous.next = next_node` để nối qua nút cần bỏ. Mỗi lần gỡ thì giảm `size` một đơn vị và tăng biến đếm `removed` một đơn vị.
- Khi giữ bài, gán `previous = current`.
- Sau mỗi lượt, gán `current = next_node` đúng một lần. Khi gỡ bài, `previous` đứng yên còn `current` chuyển tới bài liền sau. Nhờ đó mọi bài đều được xét và các bài giữ lại vẫn đúng thứ tự.
- Sau vòng lặp, gán `tail = previous`. Nếu gỡ một nhóm ở cuối, `next` của nút cuối giữ lại đã được nối tới `None`. Nếu gỡ hết, `head` và `tail` đều bằng `None`, `size = 0`.

Ví dụ, nếu bỏ Thu An trên sáu bài ban đầu thì đuôi mới là `ZM004`. Khi thêm `ZM007`, nút mới được nối ngay sau `ZM004`.

Nếu danh sách chỉ có hai bài của Hoàng Lan thì hàm trả `Đã bỏ 2 bài của Hoàng Lan.`. Lần thêm tiếp theo sẽ tạo bài đầu tiên của danh sách.

## 3. Chạy tay khi bỏ Hoàng Lan

Trong bảng, `001` viết tắt cho `ZM001`, tương tự với các mã còn lại. Ban đầu danh sách gồm 001, 002, 003, 004, 005, 006. Ba bài cần bỏ là 001, 002 và 004.

| Bước | Nút đang xét | Xử lý | previous sau bước | current kế tiếp | Danh sách sau bước | size |
|---|---|---|---|---|---|---|
| 1 | 001 | Gỡ đầu | None | 002 | 002, 003, 004, 005, 006 | 5 |
| 2 | 002 | Gỡ đầu | None | 003 | 003, 004, 005, 006 | 4 |
| 3 | 003 | Giữ | 003 | 004 | 003, 004, 005, 006 | 4 |
| 4 | 004 | Gỡ sau 003 | 003 | 005 | 003, 005, 006 | 3 |
| 5 | 005 | Giữ | 005 | 006 | 003, 005, 006 | 3 |
| 6 | 006 | Giữ | 006 | None | 003, 005, 006 | 3 |

Kết thúc, `head` trỏ tới `ZM003`, `tail` trỏ tới `ZM006` và `tail.next` bằng `None`. Hàm trả `Đã bỏ 3 bài của Hoàng Lan.`.

## 4. Mã giả của remove_by_artist

```text
Chuẩn hóa tên ca sĩ cần bỏ.
previous = None
current = head
removed = 0

Trong khi current khác None:
    next_node = current.next

    Nếu ca sĩ của current khớp:
        Nếu previous là None:
            head = next_node
        Ngược lại:
            previous.next = next_node
        Giảm size một đơn vị
        Tăng removed một đơn vị
    Ngược lại:
        previous = current

    current = next_node

tail = previous

Nếu removed bằng 0:
    Trả thông báo không có bài nào của ca sĩ đó.
Trả thông báo gồm số bài đã bỏ và tên ca sĩ đã chuẩn hóa.
```

## 5. Độ phức tạp

Gọi n là số bài. Khi tính theo n, coi độ dài thông tin của mỗi bài là cố định.

| Phương thức | Thời gian | Giải thích |
|---|---|---|
| `add_song` | O(1) | Có `tail` nên nối trực tiếp nút mới vào cuối. |
| `count_by_artist` | O(n) | Phải xét đủ n nút để đếm hết các bài khớp. |
| `remove_by_artist` | O(n) | Mỗi nút được xét đúng một lần. Bộ nhớ phụ O(1) vì chỉ dùng một số cố định biến và tham chiếu. |
| `to_lines` | O(n) | Duyệt n nút và tạo n dòng kết quả. Nếu tính theo ký tự, dung lượng kết quả phụ thuộc tổng độ dài các dòng. |

Nếu cứ tìm từ đầu, bỏ một bài rồi lại tìm từ đầu thì trường hợp xấu nhất tốn O(n²). Ví dụ, nửa đầu danh sách là bài cần giữ và nửa sau là bài cần bỏ. Mỗi lần gỡ một bài phải đi lại qua n/2 bài đầu, việc đó lặp khoảng n/2 lần.