import threading
import time
from monitor.resource_guard import start_monitor, current_workers
from core.worker import run_task
from config.settings import TASK_INTERVAL


def task_scheduler():
    task_id = 0

    while True:
        active_threads = threading.active_count() - 1  # 排除主线程

        if active_threads < current_workers:
            t = threading.Thread(target=run_task, args=(task_id,))
            t.start()
            task_id += 1

        time.sleep(TASK_INTERVAL)


if __name__ == "__main__":
    print("🔥 系统启动")

    start_monitor()
    task_scheduler()
