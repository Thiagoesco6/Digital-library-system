import asyncio

async def task (name, delay):
    print(f"task{name}: started")
    await asyncio.sleep(delay)
    print(f"task{name}: completed after {delay}second")
    return f"result of {name}"

# main function to run tasks concurrently
async def main():
    # start task concurrently using asyncio.gather
    results = await asyncio.gather(
        task("A", 8),
        task("B", 7),
        task("C", 2)
    )
    print("all tasks completed")
    print("result:", results)

# Run the main function using asyncio's event loop
asyncio.run(main())
