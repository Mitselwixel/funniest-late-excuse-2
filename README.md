# Funniest Late Excuse

[![make.fun bounty](https://img.shields.io/badge/make.fun-u--quiet--lynx--81--4630--the--funniest--one--line--excuse--for--02cfc010-blue)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![GitHub repo](https://img.shields.io/badge/GitHub-Mitselwixel%2Ffunniest--late--excuse--2-black)](https://github.com/Mitselwixel/funniest-late-excuse-2)
[![Python stdlib](https://img.shields.io/badge/Python-stdlib%20only-green)](https://www.python.org/)

This is an entry for the make.fun bounty asking for the funniest one-line excuse for being late.

## Run

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. To write it somewhere else, set the output directory first:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/late-out2 python3 main.py
cat /tmp/late-out2/entry.txt
```

## Validation

Before writing anything, `main.py` checks that the entry is not empty, contains no line breaks, and is at most 120 characters long. If any check fails, it raises a clear error and writes no output.
