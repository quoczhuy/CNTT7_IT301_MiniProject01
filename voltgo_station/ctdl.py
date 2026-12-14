"""Phần 1 (AI-0): thư viện cấu trúc dữ liệu tuyến tính của VoltGo.

LinkedQueue và LinkedStack lưu dữ liệu bằng các Node nối nhau; không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: vào ở cuối (tail), ra ở đầu (head)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. List các giá trị từ đầu đến cuối hàng."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng, O(1)."""
        # Tạo node mới và nối vào cuối hàng đợi (tail)
        node_moi = Node(value)
        if self.tail is None:
            self.head = node_moi
            self.tail = node_moi
        else:
            self.tail.next = node_moi
            self.tail = node_moi
        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng, O(1). Rỗng báo IndexError("hàng đợi rỗng")."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        gia_tri = self.head.value
        self.head = self.head.next
        if self.head is None:
            # Khi lấy phần tử cuối thì cả head và tail đều phải về None
            self.tail = None
        self._size -= 1
        return gia_tri

    def size(self):
        """Số phần tử, O(1)."""
        return self._size

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value, trả True; không có thì trả False, hàng giữ nguyên."""
        # Duyệt tìm node đầu tiên có giá trị value để ngắt khỏi danh sách
        truoc = None
        hien_tai = self.head
        while hien_tai is not None:
            if hien_tai.value == value:
                if truoc is None:
                    # Bỏ node đầu hàng (cũng xử lý trường hợp chỉ có 1 phần tử)
                    self.head = hien_tai.next
                    if self.head is None:
                        self.tail = None
                else:
                    truoc.next = hien_tai.next
                    if hien_tai.next is None:
                        # Bỏ node cuối hàng thì cập nhật tail về node trước
                        self.tail = truoc
                self._size -= 1
                return True
            truoc = hien_tai
            hien_tai = hien_tai.next
        return False


class LinkedStack:
    """Ngăn xếp: thêm và lấy ở đầu danh sách liên kết (head là đỉnh)."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def push(self, value):
        """Đặt value lên đỉnh, O(1)."""
        # Đẩy node mới lên đỉnh ngăn xếp (head)
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        """Lấy và trả về giá trị ở đỉnh, O(1). Rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        gia_tri = self.head.value
        self.head = self.head.next
        self._size -= 1
        return gia_tri

    def peek(self):
        """Giá trị ở đỉnh, không lấy ra. Rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def size(self):
        """Số phần tử, O(1)."""
        return self._size

    def clear(self):
        """Bỏ hết phần tử, O(1)."""
        self.head = None
        self._size = 0
