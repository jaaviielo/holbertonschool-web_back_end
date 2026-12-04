#!/usr/bin/env python3
"""This module contains an asynchronous generator."""

import asyncio
import random
from typing


async def async_generator() -> typing.AsyncGenerator[float, None, None]:
    """Yield ten random numbers asynchronously."""
    for i in range(10):
        await asyncio.sleep(1)
        yield random.uniform(0, 10)
