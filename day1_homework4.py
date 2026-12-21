# Generate Fibonacci numbers one at a time.
# def fib_g(n):
#     x, y = 0, 1
#     cur = 0

#     while cur < n:
#         yield y
#         x, y = y, x + y
#         cur += 1


# def genfib():
#     g = fib_g(10)
#     # print(next(g))  # Take the first item before the loop.
#     for item in g:
#         print(item)


# if __name__ == "__main__":
#     genfib()


'''第三次作业: 生成器——大文件逐行读取'''
def read_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\n")


if __name__ == "__main__":
    path = input("Enter a file path: ")
    for line in read_lines(path):
        print(line)
