# PyLSL Linux Library Access Troubleshooting

## Issue Summary

When running sender/receiver examples on Linux, importing pylsl failed due to dynamic library loading problems.

Observed behavior:
- `python3 src/chapter1/sender.py` failed before data streaming.
- `python3 src/chapter1/receiver.py` failed before sample receiving.
- Import traceback reported `GLIBCXX_3.4.30 not found` while loading `liblsl.so`.

## Root Cause

This was not a missing package issue. It was a binary compatibility mismatch:
- `pylsl` package was installed.
- Bundled `liblsl.so` required a newer `libstdc++.so.6` symbol (`GLIBCXX_3.4.30`).
- Current runtime C++ library in the environment was older.

## Official Guidance Reference

Based on the official pylsl README:
- On non-Windows platforms, a working `liblsl` shared library is required.
- `pylsl` library loading order:
  1. `PYLSL_LIB`
  2. package `pylsl/lib`
  3. system library search paths
- If loading fails, use conda-installed `liblsl` or explicitly set `PYLSL_LIB`.

Reference: https://github.com/labstreaminglayer/pylsl

## Resolution Applied

Installed compatible runtime and liblsl from conda-forge:

```bash
conda install -y -c conda-forge liblsl libstdcxx-ng
```

## Verification

Import check passed:

```bash
python3 -c "import pylsl; print(pylsl.__version__)"
```

Sender startup smoke test produced normal LSL initialization logs, confirming shared library loading worked.

## Notes

- `Address already in use` multicast warnings can appear on hosts with multiple network interfaces or existing listeners. This is usually separate from the library loading failure.
- Process exit code `130` in interactive testing indicates manual interruption (`Ctrl+C`), not necessarily a runtime error.

## Fallback (If Issue Reappears)

Pin the library path explicitly:

```bash
PYLSL_LIB=/home/aimer/miniconda3/lib/liblsl.so python3 src/chapter1/sender.py
```

Or export it for the shell session:

```bash
export PYLSL_LIB=/home/aimer/miniconda3/lib/liblsl.so
python3 src/chapter1/receiver.py
```