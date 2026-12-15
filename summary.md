| Tree | Query | One thread: cgrep (ms) | rg (ms) | cgrep vs rg | Default threads: cgrep (ms) | rg (ms) | cgrep vs rg |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| wide: 20,000 files, 1 dir | -l WORD | 121.49 | 154.15 | 1.27x faster | 49.42 | 61.25 | 1.24x faster |
| wide: 20,000 files, 1 dir | WORD (lines) | 121.13 | 155.61 | 1.28x faster | 49.60 | 62.51 | 1.26x faster |
| manydirs: 9,330 files, 1,555 dirs | -l WORD | 68.93 | 95.28 | 1.38x faster | 26.27 | 33.22 | 1.26x faster |
| manydirs: 9,330 files, 1,555 dirs | WORD (lines) | 68.17 | 96.18 | 1.41x faster | 25.91 | 33.24 | 1.28x faster |
| mixed: 5,016 files, 52 dirs | -l WORD | 58.20 | 66.41 | 1.14x faster | 21.97 | 24.73 | 1.13x faster |
| mixed: 5,016 files, 52 dirs | WORD (lines) | 60.18 | 68.89 | 1.14x faster | 22.47 | 25.74 | 1.15x faster |

Median wall time of 15 warm runs, process startup included. cgrep 0.1.0 (3412a9a, c-utils 30ee0cb) at 3412a9a; ripgrep 15.2.0 (rev e89fff89ac). One thread: cgrep -j1, rg -j1 --sort path. Default threads: no thread option, so each tool uses its own default thread count. GitHub-hosted ubuntu-24.04 runner, 4 CPUs, AMD EPYC 9V74 80-Core Processor. Shared CI runners are noisy: compare ratios, not absolute times.
