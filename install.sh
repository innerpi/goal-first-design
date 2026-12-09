#!/usr/bin/env bash
# Installs the goal-first-design skill into ~/.claude/skills/goal-first-design.
# An existing copy is moved to ~/.claude/skill-backups, never deleted.
# To get automatic updates, install it as a plugin instead (see README).
# Everything runs inside main, so a cut-off download cannot run half a script.
set -euo pipefail

main() {
  local repo="https://github.com/innerpi/goal-first-design"
  local ref="${GOAL_FIRST_REF:-v1.2.0}"
  local dest="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/goal-first-design"
  local backup_dir="${GOAL_FIRST_BACKUP_DIR:-$HOME/.claude/skill-backups}"
  local backup=""

  command -v curl >/dev/null 2>&1 || { echo "curl is required. Install curl and run this again." >&2; exit 1; }

  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT

  echo "Downloading goal-first-design ($ref)..."
  mkdir "$tmp/repo"
  curl -fsSL "$repo/archive/$ref.tar.gz" | tar -xz -C "$tmp/repo" --strip-components=1
  [ -f "$tmp/repo/skills/goal-first-design/SKILL.md" ] || { echo "Download is missing SKILL.md. Nothing was changed." >&2; exit 1; }

  mkdir -p "$(dirname "$dest")"
  if [ -e "$dest" ]; then
    mkdir -p "$backup_dir"
    backup="$backup_dir/goal-first-design-$(date +%Y%m%d-%H%M%S)"
    [ -e "$backup" ] && backup="$backup-$$"
    mv "$dest" "$backup"
  fi

  if ! cp -R "$tmp/repo/skills/goal-first-design" "$dest"; then
    rm -rf "$dest"
    if [ -n "$backup" ]; then
      mv "$backup" "$dest"
      echo "Copy failed. Your previous copy was put back." >&2
    else
      echo "Copy failed. Nothing was installed." >&2
    fi
    exit 1
  fi

  echo "Installed to $dest"
  [ -n "$backup" ] && echo "Moved your previous copy to $backup"
  echo "Restart Claude Code, then ask it to build or redesign a settings page."
}

main "$@"
