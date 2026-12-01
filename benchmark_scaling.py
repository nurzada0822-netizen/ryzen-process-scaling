import os
import time
from concurrent.futures import ProcessPoolExecutor


def cpu_bound_task(n: int) -> int:
    """CPU-bound workload: sum of squares up to n."""
    total = 0
    for i in range(1, n):
        total += (i * i) % 97
    return total


def run_benchmark(
    worker_counts: list[int],
    num_tasks: int = 48,
    iterations_per_task: int = 1_500_000,
) -> list[dict[str, float | int]]:
    results: list[dict[str, float | int]] = []
    baseline_time: float | None = None

    for workers in worker_counts:
        start = time.perf_counter()
        with ProcessPoolExecutor(max_workers=workers) as executor:
            futures = [executor.submit(cpu_bound_task, iterations_per_task) for _ in range(num_tasks)]
            for fut in futures:
                fut.result()
        elapsed = time.perf_counter() - start

        if baseline_time is None:
            baseline_time = elapsed

        speedup = baseline_time / elapsed if elapsed > 0 else 0.0
        efficiency = speedup / workers if workers > 0 else 0.0

        results.append(
            {
                "workers": workers,
                "wall_clock_sec": round(elapsed, 4),
                "speedup": round(speedup, 3),
                "efficiency": round(efficiency, 3),
            }
        )

    return results


def main() -> None:
    logical_threads = os.cpu_count() or 12
    # Test 1 worker, intermediate values, 6 physical cores, 12 logical threads, and >12
    worker_counts = [1, 2, 4, 6, 8, 12, 16, 24]

    print(f"Detected os.cpu_count(): {logical_threads}")
    print(f"{'Workers':>8} | {'Time (s)':>9} | {'Speedup':>8} | {'Efficiency':>10}")
    print("-" * 46)

    rows = run_benchmark(worker_counts=worker_counts)
    for r in rows:
        print(
            f"{r['workers']:>8} | "
            f"{r['wall_clock_sec']:>9.4f} | "
            f"{r['speedup']:>8.3f} | "
            f"{r['efficiency']:>10.3f}"
        )


if __name__ == "__main__":
    main()
