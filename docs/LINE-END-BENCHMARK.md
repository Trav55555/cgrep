# Printing matching lines, 2026-12-13

`select_text` used to check every byte from the start of a match to its
line ending. GCC 15.2.0 at `-O2` emitted a loop with both a length branch
and a byte comparison on every iteration. The CLI rejects LF in a pattern.
Case folding preserves byte positions and leaves LF unchanged. That lets
printing advance by the full matched length, check for an immediate line
end, then use a bounded `memchr` for the remaining suffix. An empty match
skips zero bytes. A match finishing exactly at the window boundary needs
no read. The input buffer, numbering, ordering and I/O policy are unchanged.

## Measured effect

Median wall milliseconds per single-file CLI run including output to a
regular tmpfs file. CPU 0, Ryzen 5 7600, Linux x86-64, warm inputs,
`-j1`, one warm-up and nine randomized pairs per case. Every run checked
stdout byte for byte against a Python oracle, stderr and status.
[Raw times and SHA-256 digests](line-end-samples.json) include all samples.

| Input and pattern | GCC 15.2 before | GCC after | Clang 23.1.1 before | Clang after |
| --- | ---: | ---: | ---: | ---: |
| Mixed logs, error | 14.90 | 14.30 | 14.86 | 14.67 |
| Mixed logs, error, -n | 17.03 | 16.54 | 16.66 | 16.14 |
| Mixed logs, absent zebrafish | 5.86 | 5.92 | 5.62 | 5.58 |
| 23-byte lines, alpha at start | 13.76 | 12.42 | 13.14 | 12.21 |
| 23-byte lines, delta at end | 13.83 | 13.58 | 13.85 | 13.26 |
| 4096-byte lines, alpha at start | 19.24 | 13.27 | 19.09 | 13.87 |

The clearest improvement is on long suffixes, with 1.45× GCC and 1.38×
Clang speedups. Mixed and absent differences are small relative to the
variation on this busy host. This comparison covers warm serial printing.
It does not establish a change in parallel traversal, cold disk performance
or relative standing against other tools.

## Correctness checks and limits

`make iotest difftest` passed with 1,130 differential cases. Adding one
extra byte to the new starting offset in a disposable copy caused three
mismatches in `tests/difftest.py` with 20 cases and seed 7. The unmodified
candidate passed the 14 framing seeds and known outputs under native
and ASan/UBSan/LSan builds, and passed `dcheck fast src/cgrep.c`.

The pinned `dcheck gate` failed at `tests/test_prefetch.c:357` in the
prefetch scheduling test. The same assertion failed in a native build of
both the unchanged baseline and candidate, with CPU affinity 0,6 and 0–11.
On an instrumented baseline run for `--max-depth=2 -j2`, two helpers
started but neither listed a directory before the walker took the work.
The test now waits for the first helper listing while siblings are still
queued. The production scheduler is unchanged. With the original pins,
`make check` passed, including TSan and 90.77% line coverage. Disabling
helper work in a disposable copy failed the revised test at its five-second
deadline. The timings above predate the test change.

## Replay

Use this revision as HEAD in cgrep and its pinned c-utils checkout as a
sibling. Pick an available CPU if CPU 0 is unavailable. Keep the work
directory on tmpfs. The repository Makefile defaults to `-g -O2`.

```sh
set -eu
work=$(mktemp -d /tmp/cgrep-print.XXXXXXXX)
mkdir "$work/before" "$work/after" "$work/c-utils"
git archive c706ac5444743c1c34d5b01325b4f261925f7be2 | tar -xf - -C "$work/before"
git archive HEAD | tar -xf - -C "$work/after"
git -C ../c-utils archive 9e8fc89a731046aa6719d599d895a6340c66bb3e | tar -xf - -C "$work/c-utils"
cd "$work"
for tree in before after; do
    make -C "$tree" CC=gcc
    make -C "$tree" CC=clang BUILD=build-clang
done
for build in build build-clang; do
    LC_ALL=C TMPDIR="$work" taskset -c 0 python3 after/tests/benchmark_line_end.py \
        "before/$build/cgrep" "after/$build/cgrep" > "$build.json"
done
```

Absolute scratch paths affect debug binary hashes. Verify the source
and workload hashes when comparing separate runs.
