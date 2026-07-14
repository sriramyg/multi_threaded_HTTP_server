import threading
from queue import Queue


class WorkerPool:
    def __init__(self, workers):

        self.task_queue = Queue()

        for _ in range(workers):

            thread = threading.Thread(target=self._worker_loop)

            thread.daemon = True
            thread.start()
            
            

    def _worker_loop(self):

        while True:

            task, arguments = self.task_queue.get()
            
            #print("queue size:", self.task_queue.qsize()) #for test.py

            try:
                task(*arguments)

            except Exception as error:
                print("worker error:", error)

            self.task_queue.task_done()

    def submit(self, task, *arguments):

        self.task_queue.put((task, arguments))