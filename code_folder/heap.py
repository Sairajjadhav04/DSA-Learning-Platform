import heapq
class MinHeap:
    def __init__(self):
        self.heap = []
    def insert(self, value):
        heapq.heappush(self.heap, value)
    def delete_min(self):
        if len(self.heap) == 0:
            print("Heap is empty")
        else:
            print("Deleted element:", heapq.heappop(self.heap))
    def get_min(self):
        if len(self.heap) == 0:
            print("Heap is empty")
        else:
            print("Minimum element:", self.heap[0])
    def display(self):
        print("Heap:", self.heap)
h = MinHeap()
while True:
    print("\n\tHEAP MENU\n")
    print("1. Insert")
    print("2. Delete Minimum")
    print("3. Get Minimum")
    print("4. Display Heap")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            value = int(input("Enter value: "))
            h.insert(value)
        case 2:
            h.delete_min()
        case 3:
            h.get_min()
        case 4:
            h.display()
        case 5:
            print("Program exited")
            break
        case _:
            print("Invalid choice")