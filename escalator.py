import heapq
import threading
import time

class Elevator:
    def __init__(self, first, last):
        self.current = first
        self.min = first
        self.max = last
        self.up_pq = []
        self.down_pq = []
        self.direction = 0
        self.lock = threading.Lock()
        
    def request(self, val):
        with self.lock:
            if val < self.min or val > self.max:
                return
            if self.up_pq and self.current < val < self.up_pq[-1]:
                heapq.heappush(self.up_pq, val)
            elif val > self.current:
                heapq.heappush(self.up_pq, val)
            else:
                heapq.heappush(self.down_pq, -val)
        
    def progress(self):
        with self.lock:
            print(self.current)
            if self.direction == 0:
                if self.up_pq:
                    self.direction = 1
                elif self.down_pq:
                    self.direction = -1
    
            if self.direction == 1 and self.up_pq:
                if self.current < self.up_pq[0]:
                    self.current += 1
                if self.current == self.up_pq[0]:
                    heapq.heappop(self.up_pq)
                    print(f"stop at {self.current}")
                    if not self.up_pq and self.down_pq:
                        self.direction = -1
                    elif not self.up_pq:
                        self.direction = 0


            elif self.direction == -1 and self.down_pq:
                if self.current > -self.down_pq[0]:
                    self.current -= 1
                if self.current == -self.down_pq[0]:
                    heapq.heappop(self.down_pq)
                    print(f"stop at {self.current}")
                    if not self.down_pq and self.up_pq:
                        self.direction = 1
                    elif not self.down_pq:
                        self.direction = 0

    def run(self):
        self.running = True
        while self.running:
            self.progress()
            # Time takes when increment floor
            time.sleep(0.1)
    
    def stop(self):
        self.running = False

    def door_open(self):
        return 

    def door_close(self):
        return 

if __name__ == "__main__":
    e = Elevator(1, 10)
    
    t = threading.Thread(target=e.run)
    t.start()

    #Each sleep will stop the execution
    e.request(5)
    time.sleep(0.5)
    e.request(3)
    time.sleep(0.5)
    e.request(2)
    time.sleep(0.5)
    e.request(8)
    time.sleep(0.5)
    e.request(2)
    time.sleep(0.5)

    time.sleep(10)
    e.stop()
    t.join()