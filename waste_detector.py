from prometheus_client import start_http_server, Gauge
import time
import random

gpu_utilization = Gauge("gpu_utilization_percent", "Simulated GPU utilization percent")
gpu_memory_used = Gauge("gpu_memory_used_percent", "Simulated GPU memory used percent")
gpu_idle_minutes = Gauge("gpu_idle_minutes_total", "Estimated GPU idle minutes")
gpu_waste_cost = Gauge("gpu_waste_cost_dollars", "Estimated wasted GPU cost in dollars")

GPU_COST_PER_HOUR = 3.06

start_http_server(8000)

while True:
    util = random.choice([5, 8, 12, 18, 25, 65, 75, 90])
    memory = random.choice([10, 15, 20, 30, 55, 70, 85])

    gpu_utilization.set(util)
    gpu_memory_used.set(memory)

    if util < 30:
        idle_minutes = random.randint(5, 60)
        waste = (idle_minutes / 60) * GPU_COST_PER_HOUR
    else:
        idle_minutes = 0
        waste = 0

    gpu_idle_minutes.set(idle_minutes)
    gpu_waste_cost.set(round(waste, 2))

    time.sleep(5)

