"""Compare two cgrep builds on serial, warm line printing with a byte oracle."""
import hashlib
import json
import os
from pathlib import Path
import random
import statistics
import subprocess
import sys
import tempfile
import time

from benchmark_parallel import mixed_text, reference_output, validate_output


def cases():
    mixed = mixed_text(16 * 1024 * 1024)
    yield "mixed", mixed, "error", False
    yield "numbered", mixed, "error", True
    yield "absent", mixed, "zebrafish", False
    yield "short", b"alpha beta gamma delta\n" * 262144, "alpha", False
    yield "end", b"alpha beta gamma delta\n" * 262144, "delta", False
    yield "long", (b"alpha" + b"x" * 4090 + b"\n") * 4096, "alpha", False


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main(before, after):
    rng = random.Random(42)
    report = {"binaries": {p: digest(Path(p).read_bytes()) for p in [before, after]},
              "affinity": sorted(os.sched_getaffinity(0)), "cases": {}}
    with tempfile.TemporaryDirectory() as work:
        path = Path(work) / "input"
        for name, data, pattern, numbers in cases():
            path.write_bytes(data)
            expected = {path.name: reference_output(path.name, data, pattern.encode(), False, numbers)}
            samples = {"before": [], "after": []}
            order = [("before", before), ("after", after)]
            for rnd in range(10):
                rng.shuffle(order)
                for label, exe in order:
                    cmd = [exe, "-j1", *(["-n"] if numbers else []), pattern, str(path)]
                    with tempfile.TemporaryFile(dir=work) as output:
                        start = time.perf_counter_ns()
                        result = subprocess.run(cmd, stdout=output, stderr=subprocess.PIPE, timeout=30)
                        ms = (time.perf_counter_ns() - start) / 1e6
                        output.seek(0)
                        result.stdout = output.read()
                        validate_output(result, expected, [path.name], False)
                    if rnd:
                        samples[label].append(ms)
            report["cases"][name] = {
                "input_sha256": digest(data), "output_sha256": digest(expected[path.name]),
                "bytes": len(data), "samples_ms": samples,
                "median_ms": {k: statistics.median(v) for k, v in samples.items()}}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main(*sys.argv[1:])
