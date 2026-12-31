#!/usr/bin/env bash
# PROTOTYPE, throwaway. Send one packet to one drafting model that has no tools, no web and no personal instructions.
# usage: draft.sh claude|gpt|gemini <packet.txt> <schema.json> <out folder>
set -euo pipefail
who=$1; packet=$(realpath "$2"); schema=$(realpath "$3"); mkdir -p "$4"; out=$(realpath "$4")
box=$(mktemp -d /var/tmp/draft-XXXXXX); mkdir -p "$box/work" "$box/home"
trap 'rm -rf "$box"' EXIT
cd "$box/work"
start=$(date +%s)
case $who in
  claude)
    # --safe-mode drops CLAUDE.md, skills, plugins, hooks and MCP servers; --tools "" leaves no tool.
    claude -p --safe-mode --tools "" --strict-mcp-config --no-session-persistence --model claude-opus-5-6 --effort high \
      --output-format stream-json --verbose --json-schema "$(cat "$schema")" < "$packet" > "$out/log.jsonl" 2> "$out/err.txt" ;;
  gpt)
    # A CODEX_HOME of its own holds the login and nothing else, so ~/.codex/AGENTS.md is not read.
    ln -s ~/.codex/auth.json "$box/home/auth.json"
    off=(); for f in shell_tool unified_exec code_mode_host multi_agent apps plugins image_generation goals browser_use \
      browser_use_external computer_use in_app_browser view_image sleep_tool tool_suggest remote_plugin model_catalog_lookup \
      model_catalog_in_context skill_mcp_dependency_install workspace_dependencies hooks; do off+=(--disable "$f"); done
    CODEX_HOME=$box/home codex exec --ephemeral --ignore-rules --skip-git-repo-check -s read-only --web-search disabled "${off[@]}" \
      -m gpt-6.3-astra --effort high --output-schema "$schema" --json - < "$packet" > "$out/log.jsonl" 2> "$out/err.txt" ;;
  gemini)
    # A HOME of its own holds the login and a hook that denies every tool, so ~/.gemini/GEMINI.md is not read.
    g=$box/home/.gemini; mkdir -p "$g/antigravity-cli" "$g/config"
    for f in antigravity-oauth-token-unified antigravity-oauth-token-unified-session installation_id; do ln -s ~/.gemini/antigravity-cli/$f "$g/antigravity-cli/$f"; done
    # `finish` is how it hands in an answer that follows a schema, so it is the one tool let through.
    printf '%s\n' '#!/bin/sh' 'if grep -q "\"name\": *\"finish\""; then echo "{\"decision\":\"allow\"}"; else echo "{\"decision\":\"deny\",\"reason\":\"No tools in this task.\"}"; fi' > "$box/home/gate.sh"
    chmod +x "$box/home/gate.sh"
    echo "{\"no-tools\":{\"PreToolUse\":[{\"matcher\":\"*\",\"hooks\":[{\"type\":\"command\",\"command\":\"$box/home/gate.sh\",\"timeout\":5}]}]}}" > "$g/config/hooks.json"
    python3 -c 'import json,sys; print(json.dumps({"event":"user","message":{"role":"user","content":open(sys.argv[1]).read()}}))' "$packet" |
      HOME=$box/home agy --model "${GEMINI_MODEL:-gemini-4-carbon-high}" --no-server --sandbox --disable-slash-commands \
      --input-format stream-json --output-format stream-json --json-schema "$schema" -p='' > "$out/log.jsonl" 2> "$out/err.txt" ;;
esac
echo "{\"model\": \"$who\", \"seconds\": $(( $(date +%s) - start ))}" > "$out/time.json"
cat "$out/time.json"
