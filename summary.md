| Tree | Query | One thread: cgrep (ms) | rg (ms) | cgrep vs rg | Default threads: cgrep (ms) | rg (ms) | cgrep vs rg |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| wide: 20,000 files, 1 dir | -l WORD | 55.90 | 77.91 | 1.39x faster | 32.45 | 40.89 | 1.26x faster |
| wide: 20,000 files, 1 dir | WORD (lines) | 55.67 | 78.31 | 1.41x faster | 32.72 | 41.02 | 1.25x faster |
| manydirs: 9,330 files, 1,555 dirs | -l WORD | 27.37 | 42.11 | 1.54x faster | 14.79 | 21.00 | 1.42x faster |
| manydirs: 9,330 files, 1,555 dirs | WORD (lines) | 26.68 | 42.06 | 1.58x faster | 14.61 | 21.32 | 1.46x faster |
| mixed: 5,016 files, 52 dirs | -l WORD | 45.67 | 55.09 | 1.21x faster | 21.77 | 24.67 | 1.13x faster |
| mixed: 5,016 files, 52 dirs | WORD (lines) | 47.41 | 57.39 | 1.21x faster | 22.68 | 25.44 | 1.12x faster |

Median wall time of 15 warm runs, process startup included. cgrep 0.1.0 (38b7ddd, c-utils 30ee0cb) at 38b7ddd; ripgrep 15.2.0 (rev e89fff89ac). One thread: cgrep -j1, rg -j1 --sort path. Default threads: no thread option, so each tool uses its own default thread count. GitHub-hosted ubuntu-24.04 runner, 4 CPUs, Intel(R) Xeon(R) 6975P-C. Shared CI runners are noisy: compare ratios, not absolute times.
