import time
from contextlib import contextmanager

@contextmanager
def timer(label):
    start_time = time.perf_counter()
    try:
        yield
    finally:
        elapsed_time = time.perf_counter() - start_time
        print(f"[{label}] 用时 {elapsed_time:.2f} 秒")
        
if __name__ == "__main__":
    with timer("训练"):
        time.sleep(0.1)
        
