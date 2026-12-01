# Scaling Process Pools for CPU-Bound Workloads on Multi-Core Processors

Benchmarking `concurrent.futures.ProcessPoolExecutor` scaling behavior for a self-contained CPU-bound workload on a consumer multi-core processor.

## Test Environment
- **Processor:** AMD Ryzen 5 5500U (6 physical cores, 12 logical threads; `os.cpu_count() = 12`)
- **Python Version & Interface:** Python 3.10.11 via IDLE Shell
- **Workload:** 48 independent tasks (`num_tasks = 48`), each running `1,500,000` iterations (`iterations_per_task = 1_500_000`)
- **Worker Pool Sizes Tested:** `1, 2, 4, 6, 8, 12, 16, 24` across 3 local runs

## Repository Contents
- `benchmark_scaling.py` — benchmark script measuring wall-clock time (`time.perf_counter()`), speedup, and scaling efficiency.
- `results_runs.txt` — raw console outputs for Run 1, Run 2, and Run 3.

## How to Run
Open `benchmark_scaling.py` in Python 3.10.11 (e.g., IDLE) or run from a terminal:

```bash
python benchmark_scaling.py
