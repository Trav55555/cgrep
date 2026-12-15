# Bounded C semantics suite

`dcheck.conf` selects this directory through `SEMANTICS_TEST_DIR`. Cerberus
runs these nine harnesses, not the large finder and streaming corpora in
`tests/`. dcheck reports that scope in text and JSON. Native checks still
run all original tests plus these harnesses. `make test` also runs both groups.
The framing fuzzer additionally checks exact output and seeded large refills;
see `../verification.md` for that separate evidence.

The harnesses include existing test seams and oracles. They neither change
production search logic nor override the 64 KiB chunk or 8 MiB line limit.
Their renamed native-suite entry points are not called by the bounded
finder and stream entry points.

| Harness | Bound | Checked behavior |
| --- | --- | --- |
| `sem_cli.c` | Core file and stdin cases in `tests/test_cgrep.c` | Numbering, path prefixes, matches, errors, binary output and line boundaries |
| `sem_options.c` | Usage, version and new options | Help output, unknown flags and depth limits |
| `sem_names.c` | Long names | Short and long equivalents, worker and depth options |
| `sem_flags.c` | Selection flags | `-v`, `-c`, `-l`, clustered short flags and binary inputs |
| `sem_words.c` | Staged output, case and word cases | Numbered lines around the 256-byte stage, a 600-byte body, a final partial line, `-i` and `-w` |
| `sem_edges.c` | Boundary, literal-shape and output-error cases | Binary and blank-line boundaries, `-` as stdin, overlapping and final matches, a failed write's error status |
| `sem_find.c` | Two-byte haystacks and needles over two byte values; targeted haystacks/counting spans at most 300 bytes | Naive-search oracle at every start, all two-chunk splits, empty and high-byte patterns, NUL bytes, exact-size allocation, overlap, both rejection budgets and KMP fallback, immutable filters, uniform-window blockers, dense word counting, preparation failure |
| `sem_stream.c` | Payloads at most 24 bytes; short reads of 1 through 7 bytes | Line/tail framing, numbering, binary matches split across reads, first NUL offset, partial output and scanner result on read failure, owned/borrowed stream cleanup, close failure, allocation recovery and later-file continuation, byte-counter overflow |

`sem_parallel.c` checks worker-count parsing, serial fallback options,
13-byte callback framing/numbering, and failures at each writer call with
a 192-byte capture. It does not interpret the native pthread backend.
Native worker scheduling, error injection, and race controls remain in
`tests/test_parallel.c` and `tests/parallel_check.py`.

Each entry point prints its `sem_NAME: PASS` marker only after assertions
finish. Cerberus may exit zero on failures, so inspect diagnostics as well
as markers and process status.

## Sensitivity

Run the checks with an explicit repaired Cerberus launcher:

```sh
python3 -I semantics/sensitivity.py --cerberus /path/to/cerberus-launcher
```

The script builds scratch copies, checks each baseline, and seeds two defects:
rejecting the valid empty-haystack search start, and suppressing the scanner's
read-error classification. Both must compile and fail assertions natively
and under Cerberus; compilation failures and checker-internal errors do not
count as rejection. Core dumps are disabled. Use the same outer memory cap
as other heavy checks.

The first CLI-only stream harness missed the scanner defect because closing
a failed `CuInput` recovered the error. A direct scanner-result assertion now
rejects that same mutant. The production code was not changed.

The serial optimization sensors additionally run through
`tests/serial_sensitivity.py`. Overstepping a uniform blocker, using a
borrow-propagating zero-byte mask, shifting the lane sum incorrectly, and
allowing a lane batch large enough to overflow all compile and fail behavioral
assertions natively and under Cerberus. A 300-byte all-LF case calibrates the
batch-overflow sensor; the mixed fixture alone missed it. Full counting and
alignment cases also run in the native suite's `test_count.c`.

## Limits

This suite does not interpret the 8 MiB line boundary, 64 KiB refill-boundary
fixtures, the full four-byte-alphabet finder enumeration, large-input memory
budgets, pthread execution, or performance corpora. Those original native tests and fuzz checks
remain required. Small concrete scenarios are not a proof for arbitrary
input lengths or all allocator/I/O schedules.

The installed Cerberus revision needs the private repairs documented in
`../dependable-c-agent-toolchain/docs/checker-repairs/` relative to the cgrep
checkout. Use an explicit `DCHECK_CERBERUS` launcher with the private runtime
and a virtual `/tmp`; do not silently switch tools or skip failures. A full
unbounded Cerberus run remains available by explicitly setting
`SEMANTICS_TEST_DIR=tests` in `dcheck.conf`, but exceeds the measured local
resource limits.

dcheck gives each harness 300 seconds. The combined flag suite still
exceeded this limit after moving just the staged-output case. The six CLI
groups above distribute all 18 test functions across independent runs.
`tests/test_cgrep.c` runs them in their original order natively. When
adding a test to its `#ifndef __cerb__` block, also call it from one group.

The native stream suite needs a 16 MiB output array for large line tests.
Even unused, that array exhausted the interpreter’s 3 GiB scope. The
bounded stream harness uses a 2 KiB capture. Its two 512-byte path buffers,
prefixes and short payloads fit, and `capture` requires EOF. A larger
fixture that exceeds the bound will fail an assertion.
