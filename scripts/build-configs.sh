#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
base_file="$repo_root/shadowrocket/base/base.conf"
modules_dir="$repo_root/shadowrocket/modules"
builds_dir="${BUILD_OUTPUT_DIR:-$repo_root/shadowrocket/builds}"
mkdir -p "$builds_dir"
build_tmp="$(mktemp -d)"
trap 'rm -rf "$build_tmp"' EXIT

extract_section() {
  local file="$1"
  local section="$2"
  awk -v wanted="[$section]" '
    /^\[/ { active = ($0 == wanted); next }
    active { print }
  ' "$file"
}

# Modules stay untouched and standalone; deduplication happens only in generated builds.
append_rules() {
  local output="$1"
  local file="$2"
  local label="$3"
  printf '\n# Source: %s\n' "$label" >> "$output"
  extract_section "$file" Rule >> "$output"
}

generate_build() {
  local build_name="$1"
  local display_name="$2"
  local final_action="$3"
  shift 3

  local output="$builds_dir/$build_name.conf"
  local rule_source="$build_tmp/$build_name.rules"
  local rewrite_source="$build_tmp/$build_name.rewrites"
  : > "$rule_source"
  : > "$rewrite_source"

  append_rules "$rule_source" "$base_file" "base/base.conf"

  local module group groups="$build_tmp/$build_name.groups"
  for module in "$@"; do
    case "$module" in
      41-apple.conf) group=Apple ;;
      42-github.conf) group=GitHub ;;
      *) group="" ;;
    esac
    if [[ -n "$group" ]]; then
      printf '%s = select,PROXY,DIRECT\n' "$group" >> "$groups"
      printf '\n# Source: modules/%s\n' "$module" >> "$rule_source"
      extract_section "$modules_dir/$module" Rule |
        sed "s/,PROXY$/,$group/" >> "$rule_source"
    else
      append_rules "$rule_source" "$modules_dir/$module" "modules/$module"
    fi
    if grep -q '^\[URL Rewrite\]$' "$modules_dir/$module"; then
      extract_section "$modules_dir/$module" "URL Rewrite" >> "$rewrite_source"
    fi
  done

  {
    printf '#!name=Shadowrocket Rules RU — %s\n' "$display_name"
    printf '#!desc=Generated profile. Do not edit; use scripts/build-configs.sh\n'
    printf '#!author=Sergey Nazarov\n'
    printf '#!updated=2026-12-30\n\n'
    printf '[General]\n'
    extract_section "$base_file" General
    if [[ -s "$groups" ]]; then
      printf '\n[Proxy Group]\n'
      cat "$groups"
    fi
    printf '\n[Rule]\n'
    # Preserve source comments while removing exact duplicate rules in first-seen order.
    awk '
      /^[[:space:]]*$/ { if (!blank) print; blank=1; next }
      /^#/ { print; blank=0; next }
      !seen[$0]++ { print; blank=0 }
    ' "$rule_source"
    printf '\nFINAL,%s\n' "$final_action"
    printf '\n[Host]\n'
    extract_section "$base_file" Host
    if [[ -s "$rewrite_source" ]]; then
      printf '\n[URL Rewrite]\n'
      awk 'NF && !seen[$0]++' "$rewrite_source"
    fi
  } > "$output"
}

# MINIMAL proxies only commonly restricted communication and media services.
generate_build minimal Minimal DIRECT \
  30-social-messaging.conf \
  50-streaming.conf \
  20-russian-services.conf \
  10-geo-ru.conf

# ADVANCED uses the proxy by default while preserving Russian services directly.
generate_build advanced Advanced PROXY \
  30-social-messaging.conf \
  40-ai-developer.conf \
  50-streaming.conf \
  20-russian-services.conf \
  25-vk.conf \
  26-yandex.conf \
  10-geo-ru.conf

# FULL adds privacy, security, crypto, and optional URL rewrites.
full_modules=(
  30-social-messaging.conf
  40-ai-developer.conf
  50-streaming.conf
  60-privacy-crypto.conf
  20-russian-services.conf
  25-vk.conf
  26-yandex.conf
  10-geo-ru.conf
  90-rewriters.conf
)
generate_build full Full PROXY "${full_modules[@]}"
generate_build full_plus "Full Plus" PROXY 41-apple.conf 42-github.conf "${full_modules[@]}"

python3 "$repo_root/scripts/build_v2.py" "$builds_dir"
printf 'Generated standard.conf, custom.conf and four legacy profiles\n'
