import sys
import time as time
from functools import wraps


'''# 第 1 关：用装饰器统计函数耗时。
def 计时器(函数):
    @wraps(函数)
    def 包装(*参数, **关键字参数):
        开始时间 = 时间.perf_counter()
        结果 = 函数(*参数, **关键字参数)
        耗时 = 时间.perf_counter() - 开始时间
        print(f"{函数.__name__} 耗时 {耗时:.3f} 秒")
        return 结果

    return 包装


@计时器
def 慢加(甲, 乙):
    时间.sleep(0.1)
    return 甲 + 乙'''

def timing(func):
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_time = time.perf_counter() - start_time
        print(f"{func.__name__} 耗时 {elapsed_time:.3f} 秒")
        return result

    return wrapper

@timing
def slow_add(a, b):
    time.sleep(0.1)
    return a + b    


print(f"结果等于:{slow_add(3, 4)}")