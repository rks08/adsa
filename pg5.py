
import heapq

class MinMaxHeap:
    def __init__(self):
        self.data = []

    def insert(self, x):
        heapq.heappush(self.data, x)

    def get_min(self):
        return self.data[0] if self.data else None

    def get_max(self):
        return max(self.data) if self.data else None

    def delete_min(self):
        return heapq.heappop(self.data) if self.data else None

    def delete_max(self):
        if self.data:
            x = max(self.data)
            self.data.remove(x)
            heapq.heapify(self.data)
            return x
        return None

h = MinMaxHeap()
values = list(map(int, input("Enter elements: ").split()))

for x in values:
    h.insert(x)

print("Min:", h.get_min())
print("Max:", h.get_max())
print("Delete Min:", h.delete_min())
print("Delete Max:", h.delete_max())
print("Updated Heap Data:", h.data)
