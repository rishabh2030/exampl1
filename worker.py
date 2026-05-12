import time, json
from redis_client import r

def send_notification(data):
    # your actual function
    print(f"🔔 Notification → {data['user_id']}: {data['message']}")

def worker():
    print("Worker started...")
    while True:
        job = r.zpopmin("delayed_queue")

        if not job:
            time.sleep(1)
            continue

        job_id, execute_at = job[0]
        now = int(time.time())

        if execute_at > now:
            # not yet time → put back
            r.zadd("delayed_queue", {job_id: execute_at})
            time.sleep(1)
            continue

        data_raw = r.get(job_id)

        if not data_raw:
            continue

        data = json.loads(data_raw)

        # 🔥 trigger function here
        send_notification(data)

        # cleanup
        r.delete(job_id)

worker()