import time
import json
from datetime import datetime

# ======================
# 结果记录函数（新增）
# ======================

def log_result(task_id, reply, score):
    data = {
        "task_id": task_id,
        "reply": reply,   # 1=有回复，0=无回复
        "score": score,   # 简单评分 0-5
        "time": str(datetime.now())
    }

    with open("/home/agent_worker/ai-system/results.jsonl", "a") as f:
        f.write(json.dumps(data) + "\n")


# ======================
# 任务执行（替换你原来的）
# ======================

def run_task(task_id):
    print(f"🚀 执行任务 {task_id}")

    # ======================
    # 👉 在这里放你的真实逻辑
    # ======================
    # 例如：
    # send_message()
    # ai_generate()

    time.sleep(3)  # 模拟执行

    # ======================
    # 👉 临时测试用（先写死）
    # ======================
    reply = 1      # 假设有人回复
    score = 2      # 简单评分

    log_result(task_id, reply, score)

    print(f"📊 已记录任务 {task_id}")
