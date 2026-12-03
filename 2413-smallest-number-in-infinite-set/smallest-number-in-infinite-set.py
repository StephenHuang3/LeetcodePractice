import heapq


class SmallestInfiniteSet:

    def __init__(self):
        self.next_largest = 1
        self.added_back = []
        self.added_back_set = set()

    def popSmallest(self) -> int:
        if self.added_back:
            popped = heapq.heappop(self.added_back)
            self.added_back_set.remove(popped)
            return popped
        else:
            ret = self.next_largest
            self.next_largest += 1
            return ret

    def addBack(self, num: int) -> None:
        if num >= self.next_largest:
            return
        if num not in self.added_back_set:
            self.added_back_set.add(num)
            heapq.heappush(self.added_back, num)


# Your SmallestInfiniteSet object will be instantiated and called as such:
# obj = SmallestInfiniteSet()
# param_1 = obj.popSmallest()
# obj.addBack(num)