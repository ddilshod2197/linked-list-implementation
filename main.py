class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def qo'shish(self, data):
        if not self.head:
            self.head = Node(data)
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = Node(data)

    def o'chirish(self, data):
        if self.head is None:
            return

        if self.head.data == data:
            self.head = self.head.next
            return

        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next

    def qidirish(self, data):
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def chiqish(self):
        current = self.head
        while current:
            print(current.data, end=" ")
            current = current.next
        print()

# Test
linked_list = LinkedList()
linked_list.qo'shish(1)
linked_list.qo'shish(2)
linked_list.qo'shish(3)
linked_list.chiqish()  # 1 2 3
linked_list.o'chirish(2)
linked_list.chiqish()  # 1 3
print(linked_list.qidirish(3))  # True
print(linked_list.qidirish(2))  # False
```

Kodda quyidagilar mavjud:

- `Node` classi: Bog'langan ro'yxatdagi har bir elementni ifodalaydi.
- `LinkedList` classi: Bog'langan ro'yxatni ifodalaydi.
- `qo'shish` metod: Yangi elementni bog'langan ro'yxatga qo'shadi.
- `o'chirish` metod: Bog'langan ro'yxatdan elementni o'chiradi.
- `qidirish` metod: Bog'langan ro'yxatda element mavjudligini tekshiradi.
- `chiqish` metod: Bog'langan ro'yxatni ekranga chiqaradi.
- Test qismi: Bog'langan ro'yxatni yaratib, elementlarni qo'shish, o'chirish va qidirishni amalga oshiradi.
