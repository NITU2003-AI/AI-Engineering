import asyncio


async def task(name):
    print(f"{name} started")

    await asyncio.sleep(2)

    print(f"{name} completed")


async def main():
    await asyncio.gather(
        task("Task 1"),
        task("Task 2"),
        task("Task 3")
    )


if __name__ == "__main__":
    asyncio.run(main())