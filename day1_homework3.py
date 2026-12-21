# from collections.abc import Iterable


# class OddNumbers:
#     def __init__(self, start=0, end=10):
#         self.start = start
#         self.end = end

#     def __iter__(self):
#         # 每次开始遍历，都创建一个新的迭代器。
#         return OddIterator(self.start, self.end)


# class OddIterator:
#     def __init__(self, start=0, end=10):
#         self.current = start
#         self.end = end
#         # 如果起点是偶数，就从下一个数开始。
#         if self.current % 2 == 0:
#             self.current += 1

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.current > self.end:
#             raise StopIteration
#         number = self.current
#         self.current += 2
#         return number


# def testit():
#     for number in OddNumbers(0, 10):
#         print(number)


# if __name__ == "__main__":
#     print("第 1 部分：可迭代对象")
#     numbers = [1, 2, 3, 4, 5]
#     for item in numbers:
#         print(item)

#     data = {1: "一", 2: "二", 3: "三"}
#     for key in data:
#         print("字典的键", key)

#     print("列表", type(numbers), isinstance(numbers, Iterable))
#     print("字典", type(data), isinstance(data, Iterable))
#     print("字符串", isinstance("string", Iterable))
#     print("整数", isinstance(2, Iterable))

#     print("\n第 2 部分：用 next() 从同一个迭代器取值")
#     iterator = iter(numbers)
#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))

#     print("\n第 3 部分：自定义迭代器")
#     testit()


# 老师的自定义迭代器示例
class Iterable:
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def __iter__(self):
        return Iterator(self.start, self.end)


class Iterator:
    def __init__(self, start, end):
        # 让第一次加 2 后得到范围内的第一个奇数。
        if start % 2 == 0:
            start += 1
        self.start = start - 2
        self.end = end

    def __next__(self):
        self.start += 2
        if self.start > self.end:
            raise StopIteration()
        return self.start


def testit():
    i = Iterable(0, 10)
    for item in i:
        print(item)


testit()
    
    
    
