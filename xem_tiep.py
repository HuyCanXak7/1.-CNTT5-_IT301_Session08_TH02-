

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def to_text(head):
    result = []
    current = head

    while current:
        result.append(current.value)
        current = current.next

    return " -> ".join(result) + " -> None"


def make_list():
    head = Node("Cà phê sáng")
    head.next = Node("V-League vòng 5")
    head.next.next = Node("Thời sự 19h")
    head.next.next.next = Node("Phim tối thứ Bảy")
    return head


class ContinueList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.limit = 5

    def add_first(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

        self.size += 1

    def remove(self, value):
        if self.head is None:
            return False

        current = self.head
        previous = None

        while current:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current == self.tail:
                    self.tail = previous

                self.size -= 1

                if self.head is None:
                    self.tail = None

                return True

            previous = current
            current = current.next

        return False

    def watch(self, value):
        if not value or len(value) > 40:
            return None

        self.remove(value)
        self.add_first(value)

        if self.size > self.limit:
            old_value = self.tail.value
            self.remove(old_value)
            return old_value

        return None

    def finish(self, value):
        return self.remove(value)

    def to_text(self):
        return to_text(self.head)

    def count(self):
        return self.size

    def next_watch(self):
        if self.head is None:
            return None

        return self.head.value
