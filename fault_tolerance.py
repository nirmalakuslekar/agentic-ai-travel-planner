import time
from functools import wraps

from logger import logger


def retry(max_attempts=3, delay=2, exceptions=(Exception,)):
    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            last_exception = None

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)

                except exceptions as e:
                    last_exception = e

                    logger.warning(
                        f"{func.__name__} failed "
                        f"(Attempt {attempt}/{max_attempts}) "
                        f"Error: {e}"
                    )

                    if attempt < max_attempts:
                        time.sleep(delay)

            logger.error(
                f"{func.__name__} failed after "
                f"{max_attempts} attempts."
            )

            raise last_exception

        return wrapper

    return decorator