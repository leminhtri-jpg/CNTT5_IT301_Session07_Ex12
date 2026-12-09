"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def add_song(self, code, title, artist):
        code = code.strip().upper()
        title = title.strip()
        artist = artist.strip().title()
        node = Node(f"{code} - {title} - {artist}")

        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node  # Nối đuôi cũ với bài vừa thêm.
        self.tail = node
        self.size += 1
        return f"Đã thêm: {node.value}"

    def count_by_artist(self, artist):
        target = artist.strip().title()
        count = 0
        current = self.head

        while current is not None:
            if current.value.rsplit(" - ", 1)[-1] == target:
                count += 1
            current = current.next

        return count

    def remove_by_artist(self, artist):
        target = artist.strip().title()
        previous = None  # Nút gần nhất đã quyết định giữ.
        current = self.head
        removed = 0

        while current is not None:
            next_node = current.next

            if current.value.rsplit(" - ", 1)[-1] == target:
                if previous is None:
                    self.head = next_node  # Bỏ nút đầu, kể cả nhiều lần liên tiếp.
                else:
                    previous.next = next_node  # Nối nút giữ lại qua nút bị bỏ.
                self.size -= 1
                removed += 1
            else:
                previous = current

            current = next_node

        self.tail = previous  # Nút cuối được giữ, hoặc None nếu đã bỏ hết.

        if removed == 0:
            return f"Không có bài nào của {target}."
        return f"Đã bỏ {removed} bài của {target}."

    def to_lines(self):
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        current = self.head

        while current is not None:
            lines.append(f"{len(lines) + 1}. {current.value}")
            current = current.next

        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))

    for line in playlist.to_lines():
        print(line)

    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))

    for line in playlist.to_lines():
        print(line)