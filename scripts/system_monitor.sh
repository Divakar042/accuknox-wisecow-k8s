#!/usr/bin/env bash
set -Eeuo pipefail

# Simple Linux system health report. Uses standard Linux utilities.
section() {
  printf '\n========== %s ==========\n' "$1"
}

section "SYSTEM"
printf 'Hostname: %s\n' "$(hostname)"
printf 'Date: %s\n' "$(date)"
printf 'Uptime: %s\n' "$(uptime -p 2>/dev/null || uptime)"

section "CPU LOAD"
if [[ -r /proc/loadavg ]]; then
  read -r load1 load5 load15 _ < /proc/loadavg
  printf 'Load average (1/5/15 min): %s %s %s\n' "$load1" "$load5" "$load15"
else
  echo "Load average information unavailable."
fi

section "MEMORY"
if command -v free >/dev/null 2>&1; then
  free -h
else
  echo "'free' command not found."
fi

section "DISK"
df -h -x tmpfs -x devtmpfs

section "TOP PROCESSES"
ps -eo pid,comm,%cpu,%mem --sort=-%cpu | head -n 6

section "HEALTH SUMMARY"
root_usage=$(df -P / | awk 'NR==2 {gsub(/%/, "", $5); print $5}')
if [[ "$root_usage" =~ ^[0-9]+$ ]] && (( root_usage >= 90 )); then
  printf 'WARNING: Root filesystem usage is %s%%\n' "$root_usage"
else
  printf 'Root filesystem usage: %s%% (below 90%% threshold)\n' "$root_usage"
fi
