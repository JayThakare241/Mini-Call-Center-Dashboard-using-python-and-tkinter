from collections import deque

class CallQueue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, call):
        self.queue.append(call)

    def dequeue(self):
        if self.queue:
            return self.queue.popleft()
        return None

    def get_all_calls(self):
        return list(self.queue)

    def size(self):
        return len(self.queue)
