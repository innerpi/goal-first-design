#!/usr/bin/env bash
# Publish the newest worked example as the site's live demo (docs/mockup.html).
set -euo pipefail
cd "$(dirname "$0")/.."
latest=$(ls goal-first-design/examples/texts-tab-mockup-*.html | sort | tail -n 1)
cp "$latest" docs/mockup.html
echo "docs/mockup.html now matches $latest"
