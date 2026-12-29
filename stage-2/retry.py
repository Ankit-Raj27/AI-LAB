import time

RETRYABLE = [429, 503]

class ApiError(Exception):
    def __init__(self, code: int):
        super().__init__(f"error {code}")
        self.code = code

def fake_api(replies: list):
    item = replies.pop(0)       # take the next planned reply
    if isinstance(item, int):   # a number means "fail with this code"
        raise ApiError(item)
    return item

def with_retry(replies: list, max_tries: int = 4) -> str:
    for attempt in range(max_tries):   # 0, 1, 2, 3
        try:
            return fake_api(replies)
        except ApiError as e:
            print("try", attempt + 1, "failed:", e)
            ...  # 1. if e.code is not in RETRYABLE, raise
            if attempt >= max_tries - 1:
                raise
            if e.code not in RETRYABLE:
                raise
            time.sleep(2**attempt)
print(with_retry([503, 503, 503, 503]))