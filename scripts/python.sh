#!/bin/bash
# Find a Python 3 that actually runs, on macOS, Linux and Windows (Git Bash).
#
# Why not `command -v python3`: on Windows, the Microsoft Store puts a fake
# `python3` (and `python`) in WindowsApps. It passes `command -v` but is not an
# interpreter. So each candidate is run, and only one that runs as Python 3 is
# used. Order: python3, py -3 (the python.org
# launcher, which not every install has), python.
#
# Two ways to use it:
#   . scripts/python.sh; kb_find_python && $PY …   # sets PY ("" and exit 1 if none)
#   bash scripts/python.sh <args>                  # runs Python with <args>
#                                                  # (exit 127 if none found)

kb_find_python() {
  local c
  for c in "python3" "py -3" "python"; do
    command -v "${c%% *}" >/dev/null 2>&1 || continue
    # $c unquoted on purpose: "py -3" is a command plus a flag.
    if $c -c 'import sys; sys.exit(0 if sys.version_info[0] == 3 else 1)' >/dev/null 2>&1; then
      PY="$c"
      return 0
    fi
  done
  PY=""
  return 1
}

# Run directly (not sourced): find Python and hand it the arguments.
if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  if ! kb_find_python; then
    echo "scripts/python.sh: no working Python 3 found (tried python3, py -3, python)" >&2
    exit 127
  fi
  exec $PY "$@"
fi
