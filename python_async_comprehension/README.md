0-async_generator.py: a coroutine called async_generator that takes no arguments, this coroutine will loop 10 times, each time asynchronously wait 1 second, then yield a random number between 0 and 10. Use the random module.

1-async_comprehension.py: Imports async_generator from the previous task and then write a coroutine called async_comprehension that takes no arguments, the coroutine will collect 10 random numbers using an async comprehensing over async_generator, then return the 10 random numbers.

2-measure_runtime.py: a measure_runtime coroutine that will execute async_comprehension four times in parallel using asyncio.gather measure_runtime is measure the total runtime and return it.
