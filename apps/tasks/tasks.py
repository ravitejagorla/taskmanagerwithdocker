import time

from celery import shared_task


@shared_task
def add_numbers(a, b):
    print("Executing background task...")

    time.sleep(5)

    result = a + b

    print(f"Result: {result}")

    return result