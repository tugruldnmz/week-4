class Queue:
    def __init__(self,size):
        self.size = size
        self.array = [0] * size
        self.front = 0
        self.rear = 0

    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    def is_empty(self):
        return self.front == self.rear

    def enqueue(self, new_element):
        if not self.is_full():
            self.array[self.rear] = new_element
            self.rear = (self.rear + 1) % self.size
        else:
            print("Queue is full, cannot add element!")

    def dequeue(self):
        if not self.is_empty():
            result = self.array[self.front]
            self.front = (self.front + 1) % self.size
            return result
        else:
            print("Queue is empty, cannot remove element!")
            return -1
i=Queue(8)
i.enqueue("r")
i.enqueue("o")
i.enqueue("c")
i.enqueue("n")
i.enqueue("u")
i.enqueue("n")
i.enqueue("a")


of = Stack(7)
for e in range(7):
    of.push(i.dequeue())
for s in range(7):
    of.pop()
