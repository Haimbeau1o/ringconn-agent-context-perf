import argparse
import json
import time
import tracemalloc
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Tuple

from src.benchmark.stats import summarize_runs
from src.context_pipeline.parallel_pipeline import run_parallel
from src.context_pipeline.serial_pipeline import run_serial


def _load_dataset(path: Path) -> List[Dict[str, Any]]:
    records: List[Dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            records.append(json.loads(line))
    return records


def _process_record(record: Dict[str, Any], mode: str) -> Tuple[float, bool]:
    start = time.perf_counter()
    try:
        if mode == "serial":
            run_serial(record)
        else:
            run_parallel(record)
        ok = True
    except Exception:
        ok = False
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    return elapsed_ms, ok


def run_benchmark(mode: str, dataset: Path, concurrency: int, repeat: int, out_path: Path) -> Dict[str, Any]:
    records = _load_dataset(dataset)
    latencies_ms: List[float] = []
    memories_mb: List[float] = []
    error_count = 0

    tracemalloc.start()

    for _ in range(repeat):
        with ThreadPoolExecutor(max_workers=max(concurrency, 1)) as executor:
            futures = [executor.submit(_process_record, record, mode) for record in records]
            for future in as_completed(futures):
                latency_ms, ok = future.result()
                latencies_ms.append(latency_ms)
                if not ok:
                    error_count += 1

        _, peak = tracemalloc.get_traced_memory()
        memories_mb.append(peak / (1024 * 1024))

    tracemalloc.stop()

    summary = summarize_runs(
        latencies_ms=latencies_ms,
        memories_mb=memories_mb,
        error_count=error_count,
        total_count=len(records) * max(repeat, 1),
        mode=mode,
        sample_size=len(records),
    )
    summary["repeat"] = repeat
    summary["concurrency"] = concurrency
    summary["dataset"] = str(dataset)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run serial vs parallel context benchmark")
    parser.add_argument("--mode", choices=["serial", "parallel"], required=True)
    parser.add_argument("--dataset", required=True, type=Path)
    parser.add_argument("--concurrency", type=int, default=10)
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--out", required=True, type=Path)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    summary = run_benchmark(
        mode=args.mode,
        dataset=args.dataset,
        concurrency=args.concurrency,
        repeat=args.repeat,
        out_path=args.out,
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
