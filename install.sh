#!/usr/bin/env bash
# Copies the skill into the personal skills folder of Claude Code and other agents.
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)/skills/hackathoni"
for base in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
  dest="$base/hackathoni"
  if [ -L "$dest" ]; then echo "Skipped $dest (it is a link)"; continue; fi
  mkdir -p "$dest"
  cp -R "$src/." "$dest/"
  echo "Installed $dest"
done
