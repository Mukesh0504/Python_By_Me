# Problem: Write a decorator that measures the time a function takes to execute.

import time


def timer(func):
    def wrapper(*args, **kwargs):
        