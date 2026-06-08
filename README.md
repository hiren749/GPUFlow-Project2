# GPUFlow Project 2 - GPU Waste Detector

This project detects simulated GPU waste by tracking utilization, idle minutes, and estimated wasted cost.

## Stack

- Python
- Prometheus
- Grafana
- Docker
- AWS EC2 Ubuntu

## Metrics

- gpu_utilization_percent
- gpu_memory_used_percent
- gpu_idle_minutes_total
- gpu_waste_cost_dollars
- gpu_is_wasting

## Waste Logic

If GPU utilization is below 30%, the system marks the GPU as wasting.

```text
gpu_is_wasting = 1
