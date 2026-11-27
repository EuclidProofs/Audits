#!/usr/bin/env bash
# Counts 18 patterns that can make an unproved Lean statement look proved.
# Usage: ./scan.sh <path-to-a-cloned-proof-repository>
# A count of 0 is a pass. A non-zero count is a line to read, not an automatic failure:
# statement-only files carry deliberate `sorry` lines, for example.
set -euo pipefail
dir="${1:?give the path of a cloned repository}"
files=$(find "$dir" -name '*.lean' -not -path '*/.lake/*')
patterns=(
  '\bsorry\b'
  '^\s*(private |protected )?axiom\b'
  'native_decide'
  'ofReduceBool'
  '\bunsafe\b'
  'implemented_by'
  '@\[extern'
  '\bopaque\b'
  'skipKernelTC'
  'set_option'
  '^\s*(local |scoped )?(notation|macro|syntax|elab|infix|prefix|postfix|macro_rules)\b'
  'open Lean'
  'run_cmd|run_elab|initialize\b'
  'attribute \[-'
  'local instance|^\s*instance\b'
  'csimp'
  '\bpartial\b'
  'admit'
)
for pat in "${patterns[@]}"; do
  n=$(grep -nE "$pat" $files | wc -l | tr -d ' ')
  printf '[%s] %s\n' "$n" "$pat"
  if [ "$n" -gt 0 ] && [ "$n" -le 12 ]; then
    grep -nE "$pat" $files | cut -c1-170 | sed 's/^/      /'
  fi
done
