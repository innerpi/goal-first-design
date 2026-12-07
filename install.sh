#!/usr/bin/env bash
# Installs the goal-first-design skill into ~/.claude/skills/goal-first-design.
# An existing copy is moved aside with a timestamp, never deleted.
set -euo pipefail

REPO="https://github.com/innerpi/goal-first-design.git"
DEST_DIR="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
DEST="$DEST_DIR/goal-first-design"

command -v git >/dev/null 2>&1 || { echo "git is required. Install git and run this again." >&2; exit 1; }

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

echo "Downloading goal-first-design..."
git clone --quiet --depth 1 "$REPO" "$TMP/repo"

mkdir -p "$DEST_DIR"
if [ -e "$DEST" ]; then
  BACKUP="$DEST.backup-$(date +%Y%m%d-%H%M%S)"
  mv "$DEST" "$BACKUP"
  echo "Moved your previous copy to $BACKUP"
fi

cp -R "$TMP/repo/goal-first-design" "$DEST"
echo "Installed to $DEST"
echo "Restart Claude Code, then ask it to build or redesign a settings page."
