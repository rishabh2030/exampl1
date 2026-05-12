import json
import time

from redis_client import r


def send_notification(user_id, message, job_id, execute_at):
    payload = {
        "user_id": user_id,
        "message": message,
        "created_at": int(time.time()),
    }

    r.set(job_id, json.dumps(payload))
    r.zadd("delayed_queue", {job_id: execute_at})

if __name__ == "__main__":
    send_notification(1, "Hello, ENEMY!", "123", time.time() + 10)