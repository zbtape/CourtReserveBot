import functools
import os
import traceback
from .logger import Logger

SUDO = [int(x) for x in os.environ.get("ADMIN_CHAT_IDS", "").split(",") if x.strip()]


def errorsWrapper(logger: Logger=None):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                if args[0].from_user.id in SUDO:
                    return func(*args, **kwargs)

            except:
                err = str(traceback.format_exc()).replace("<", "&lt;").replace(">", "&gt;")
                if logger:
                    logger.error(err)
                else:
                    print(f"Error: {err}")
        return wrapper
    return decorator
