#!/usr/bin/env bash
set -euo pipefail

# Batch MP4 exporter for re-video (wraps export_mp4.py)
# Usage:
#   bash export_all.sh                              # Export all videos missing MP4 (ardi, 30fps)
#   bash export_all.sh --force                      # Re-export every video
#   bash export_all.sh --voice gadis --fps 60       # Custom voice & FPS
#   bash export_all.sh apa-itu-malam-natal          # Export specific folder(s)
#   bash export_all.sh --dry-run                    # Preview queue without rendering

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

VOICE="ardi"
FPS="30"
FORCE=0
DRY_RUN=0
TARGETS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --voice)
      VOICE="${2:?Missing value for --voice}"
      shift 2
      ;;
    --fps)
      FPS="${2:?Missing value for --fps}"
      shift 2
      ;;
    --force|-f)
      FORCE=1
      shift
      ;;
    --dry-run|-n)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      sed -n '3,10p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      TARGETS+=("${1%/}")
      shift
      ;;
  esac
done

PYTHON_BIN="python"
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  PYTHON_BIN="python3"
fi

# Auto-discover all video folders containing index.html when no target args given
if [[ ${#TARGETS[@]} -eq 0 ]]; then
  while IFS= read -r html; do
    dir="${html#./}"
    dir="${dir%/index.html}"
    TARGETS+=("$dir")
  done < <(find . -maxdepth 3 -name "index.html" -not -path "./.agents/*" -not -path "./.git/*" | sort)
fi

TOTAL=${#TARGETS[@]}
EXPORTED=0
SKIPPED=0
FAILED=0
VOICE_TAG="$VOICE"
[[ "$VOICE" == "none" ]] && VOICE_TAG="silent"

echo "=== re-video Batch Exporter (voice=$VOICE, fps=$FPS, force=$FORCE, total=$TOTAL) ==="

for i in "${!TARGETS[@]}"; do
  dir="${TARGETS[$i]}"
  idx=$((i + 1))
  base="$(basename "$dir")"
  out_mp4="$dir/${base}_${VOICE_TAG}.mp4"

  if [[ ! -f "$dir/index.html" ]]; then
    echo "[$idx/$TOTAL] SKIP (no index.html): $dir"
    SKIPPED=$((SKIPPED + 1))
    continue
  fi

  if [[ $FORCE -eq 0 && -f "$out_mp4" && -s "$out_mp4" ]]; then
    echo "[$idx/$TOTAL] SKIP (exists): $out_mp4"
    SKIPPED=$((SKIPPED + 1))
    continue
  fi

  if [[ $DRY_RUN -eq 1 ]]; then
    echo "[$idx/$TOTAL] WOULD EXPORT: $dir -> $out_mp4"
    continue
  fi

  echo "[$idx/$TOTAL] EXPORTING: $dir -> $out_mp4"
  if "$PYTHON_BIN" export_mp4.py "$dir" --voice "$VOICE" --fps "$FPS"; then
    EXPORTED=$((EXPORTED + 1))
  else
    echo "[$idx/$TOTAL] FAILED: $dir" >&2
    FAILED=$((FAILED + 1))
  fi
done

echo "=== Done: exported=$EXPORTED, skipped=$SKIPPED, failed=$FAILED ==="
[[ $FAILED -eq 0 ]]
