'''第2关 重试装饰器'''

def retry(func):
    def wrapper(*args, **kwargs):
        for attempt in range(1, 4):
            try:
                return func(*args, **kwargs)
            except Exception:
                if attempt == 3:
                    raise
                print(f"第 {attempt} 次失败，再试一次")

    return wrapper

@retry
def test_retry():
    return int(input("请输入一个整数："))

print("输入成功", test_retry())
