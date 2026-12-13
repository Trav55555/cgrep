| Tree | Query | One thread: cgrep (ms) | rg (ms) | cgrep vs rg | Default threads: cgrep (ms) | rg (ms) | cgrep vs rg |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| wide: 20,000 files, 1 dir | -l WORD | 48.38 | 69.47 | 1.44x faster | 29.69 | 36.69 | 1.24x faster |
| wide: 20,000 files, 1 dir | WORD (lines) | 45.70 | 68.48 | 1.50x faster | 29.31 | 36.68 | 1.25x faster |
| manydirs: 9,330 files, 1,555 dirs | -l WORD | 23.96 | 39.02 | 1.63x faster | 13.87 | 20.58 | 1.48x faster |
| manydirs: 9,330 files, 1,555 dirs | WORD (lines) | 23.84 | 39.33 | 1.65x faster | 13.96 | 20.49 | 1.47x faster |
| mixed: 5,016 files, 52 dirs | -l WORD | 44.41 | 53.79 | 1.21x faster | 20.40 | 23.51 | 1.15x faster |
| mixed: 5,016 files, 52 dirs | WORD (lines) | 45.71 | 55.68 | 1.22x faster | 20.73 | 24.57 | 1.19x faster |

Median wall time of 15 warm runs, process startup included. cgrep 0.1.0 (943988d, c-utils 9e8fc89) at 943988d; ripgrep 15.2.0 (rev e89fff89ac). One thread: cgrep -j1, rg -j1 --sort path. Default threads: no thread option, so each tool uses its own default thread count. GitHub-hosted ubuntu-24.04 runner, 4 CPUs, Intel(R) Xeon(R) 6975P-C. Shared CI runners are noisy: compare ratios, not absolute times.
