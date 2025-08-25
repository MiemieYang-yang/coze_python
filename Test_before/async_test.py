import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

"""
1. 定义和运行协程
"""
async def hello():
    print("Hello ")
    # 暂停协程，等待1秒（非阻塞，期间事件可循环执行其他任务）
    await asyncio.sleep(1)  # 非time.sleep，此会阻塞事件循环
    print("World")



"""
2. 并发运行多个协程（任务 Task）
"""
async def task(name, delay):
    print(f"任务{name}开始")
    await asyncio.sleep(delay)
    print(f"任务{name}完成")
    return (f"任务{name}结果")

async def main():
    start = time.time()

    # 创建任务（将协程转为可并发执行的任务）
    task1 = asyncio.create_task(task("A", 2))
    task2 = asyncio.create_task(task("B", 3))

    # 等待任务完成并获取结果
    result1 = await task1
    result2 = await task2

    print(f"任务结果：{result1}，{result2}")
    print(f"总耗时：{time.time() - start}")

"""
3. 批量并发：asyncio.gather()
"""
async def gather_main():
    start = time.time()

    # 并发运行多个协程，返回结果列表（顺序与传入顺序一致）
    results = await asyncio.gather(
        task("A", 2)
        , task("B", 3)
        , task("C", 1)
    )

    print(f"结果列表:{results}")
    print(f"总耗时：{time.time() - start:.2f}秒")

"""
4. 处理阻塞操作
"""
def blocking_task(name, delay):
    print(f"阻塞任务{name}开始")
    time.sleep(delay)   # 同步阻塞，会卡住单线程
    print(f"阻塞任务{name}完成")
    return (f"阻塞任务{name}结果")
async def block_main():
    # 创建线程池（也可用 ProcessPoolExecutor 进程池）
    executor = ThreadPoolExecutor(max_workers=3)
    loop = asyncio.get_running_loop()

    # 将阻塞函数提交到线程池，用 asyncio.wrap_future 转为可 await 的对象
    tasks = [
        loop.run_in_executor(executor, blocking_task, "X", 2),
        loop.run_in_executor(executor, blocking_task, "Y", 3)
    ]

    results = await asyncio.gather(*tasks)
    print(f"阻塞结果列表:{results}")

"""
5. 错误处理
"""
async def risky_task():
    print("执行可能出错的任务")
    await asyncio.sleep(1)
    raise ValueError("模拟错误")

async def error_main():
    try:
        await risky_task()
    except Exception as e:
        print(f"错误：{e}")

"""
6. 若用 gather 并发多个任务，可通过 return_exceptions=True 让异常作为结果返回，而非终止程序
"""
async def gather_error_main():
    result = await asyncio.gather(
        task("A", 2),
        risky_task(),
        return_exceptions=True
    )
    print(result)
"""
7. 异步上下文管理器（async with）
"""
class AsyncResource:
    async def __aenter__(self):
        print("获取资源")
        return self # 可在 async with 中使用此对象

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print("释放资源")

async def use_resource():
    async with AsyncResource() as res:
        print("使用资源中")  # 自动调用 __aenter__ 和 __aexit__

"""
8. 异步迭代器（async for）
"""
async def async_generator():
    for i in range(3):
        await asyncio.sleep(1)
        yield i # 异步生成数据
async def iter_main():
    async for num in async_generator():
        print(f"获取到:{num}")

if __name__ == '__main__':
    # 运行协程
    # asyncio.run(hello())
    # asyncio.run(main())
    # asyncio.run(gather_main())
    # asyncio.run(block_main())
    # asyncio.run(error_main())
    # asyncio.run(gather_error_main())
    # asyncio.run(use_resource())
    asyncio.run(iter_main())