import psutil
import time
import threading
from config.settings import *

current_workers = MAX_WORKERS
throttle_mode = False


def get_system_usage():
    memory = psutil.virtual_memory().percent
    cpu = psutil.cpu_percent(interval=1)
    return memory, cpu


def apply_throttle():
    global current_workers, throttle_mode

    if not throttle_mode:
        print("⚠️ 进入降载模式")
        throttle_mode = True

    if current_workers > MIN_WORKERS:
        current_workers -= 1

    print(f"🔻 并发降低到: {current_workers}")


def recover_normal():
    global current_workers, throttle_mode

    if throttle_mode:
        print("✅ 恢复正常模式")
        throttle_mode = False

    if current_workers < MAX_WORKERS:
        current_workers += 1

    print(f"🔺 并发恢复到: {current_workers}")


def monitor_loop():
    while True:
        memory, cpu = get_system_usage()

        print(f"[监控] 内存: {memory}% | CPU: {cpu}%")

        if memory > MAX_MEMORY_PERCENT or cpu > MAX_CPU_PERCENT:
            apply_throttle()
        else:
            recover_normal()

        time.sleep(CHECK_INTERVAL)


def start_monitor():
    t = threading.Thread(target=monitor_loop, daemon=True)
    t.start()
