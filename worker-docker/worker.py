import torch
import time

print("AI Worker starting...")

print("CUDA available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))

while True:
    print("Worker alive")
    time.sleep(30)
