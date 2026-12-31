#!/usr/bin/env bash
# PROTOTYPE, throwaway. Send one packet to one drafting model that has no tools, no web and no personal instructions.
# usage: draft.sh claude|gpt|gemini <packet.txt> <schema.json> <out folder> [effort]
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
who=$1; packet=$(realpath "$2"); schema=$(realpath "$3"); mkdir -p "$4"; out=$(realpath "$4")
case $who in
  claude) effort=${5:-high}; model_id="claude-opus-5-6" ;;
  gpt)    effort=${5:-xhigh}; model_id="gpt-6.3-astra" ;;
  gemini) effort=${5:-high}; model_id="${GEMINI_MODEL:-gemini-4-carbon-$effort}" ;;
  *) echo "unknown model: $who" >&2; exit 2 ;;
esac
box=$(mktemp -d /var/tmp/draft-XXXXXX); mkdir -p "$box/work" "$box/home"
# Whatever happens, keep the session that the tool saved, without the links to the login files.
keep() {
  set +e
  mkdir -p "$out/session"
  ok=0
  case $who in
    claude)
      proj="$HOME/.claude/projects/$(echo "$box/work" | tr '/.' '--')"
      if [ -d "$proj" ]; then
        cp -r "$proj"/. "$out/session/"
        echo "$proj" > "$out/session/ORIGIN_PATH.txt"
      fi
      find "$out/session" -maxdepth 2 -name '*.jsonl' -size +0c 2>/dev/null | grep -q . && ok=1
      ;;
    gpt)
      rm -f "$box/home/auth.json" "$box/home/auth.json.lock" "$box/home/auth.lock"
      [ -d "$box/home/sessions" ] && cp -r "$box/home/sessions" "$out/session/sessions"
      [ -f "$box/home/session_index.jsonl" ] && cp "$box/home/session_index.jsonl" "$out/session/"
      find "$out/session" -name 'rollout-*.jsonl' -size +0c 2>/dev/null | grep -q . && ok=1
      ;;
    gemini)
      g="$box/home/.gemini/antigravity-cli"
      rm -f "$g"/antigravity-oauth-token-* "$g/installation_id"
      for item in conversations brain conversation_summaries.db history.jsonl implicit; do
        [ -e "$g/$item" ] && cp -r "$g/$item" "$out/session/"
      done
      find "$out/session/conversations" "$out/session/brain" -type f -size +0c 2>/dev/null | grep -q . && ok=1
      ;;
  esac
  if [ "$ok" -ne 1 ]; then
    echo "NO SESSION SAVED: this answer does not count" | tee "$out/NO_SESSION" >&2
  fi
  rm -rf "$box"
}
trap keep EXIT
cd "$box/work"
start=$(date +%s)
case $who in
  claude)
    # --safe-mode drops CLAUDE.md, skills, plugins, hooks and MCP servers; --tools "" leaves no tool.
    claude -p --safe-mode --tools "" --strict-mcp-config --model "$model_id" --effort "$effort" \
      --output-format stream-json --verbose --json-schema "$(cat "$schema")" < "$packet" > "$out/log.jsonl" 2> "$out/err.txt" ;;
  gpt)
    # A CODEX_HOME of its own holds the login and nothing else, so ~/.codex/AGENTS.md is not read.
    ln -s ~/.codex/auth.json "$box/home/auth.json"
    off=(); for f in shell_tool unified_exec code_mode_host multi_agent apps plugins image_generation goals browser_use \
      browser_use_external computer_use in_app_browser view_image sleep_tool tool_suggest remote_plugin model_catalog_lookup \
      model_catalog_in_context skill_mcp_dependency_install workspace_dependencies hooks; do off+=(--disable "$f"); done
    CODEX_HOME=$box/home codex exec --ignore-rules --skip-git-repo-check -s read-only --web-search disabled "${off[@]}" \
      -m "$model_id" --effort "$effort" --output-schema "$schema" --json - < "$packet" > "$out/log.jsonl" 2> "$out/err.txt" ;;
  gemini)
    # A HOME of its own holds the login and a hook that denies every tool, so ~/.gemini/GEMINI.md is not read.
    g=$box/home/.gemini; mkdir -p "$g/antigravity-cli" "$g/config"
    for f in antigravity-oauth-token-unified antigravity-oauth-token-unified-session installation_id; do ln -s ~/.gemini/antigravity-cli/$f "$g/antigravity-cli/$f"; done
    # `finish` is how it hands in an answer that follows a schema, so it is the one tool let through.
    printf '%s\n' '#!/bin/sh' 'if grep -q "\"name\": *\"finish\""; then echo "{\"decision\":\"allow\"}"; else echo "{\"decision\":\"deny\",\"reason\":\"No tools in this task.\"}"; fi' > "$box/home/gate.sh"
    chmod +x "$box/home/gate.sh"
    echo "{\"no-tools\":{\"PreToolUse\":[{\"matcher\":\"*\",\"hooks\":[{\"type\":\"command\",\"command\":\"$box/home/gate.sh\",\"timeout\":5}]}]}}" > "$g/config/hooks.json"
    python3 -c 'import json,sys; print(json.dumps({"event":"user","message":{"role":"user","content":open(sys.argv[1]).read()}}))' "$packet" |
      HOME=$box/home agy --model "$model_id" --no-server --sandbox --disable-slash-commands \
      --input-format stream-json --output-format stream-json --json-schema "$schema" -p='' > "$out/log.jsonl" 2> "$out/err.txt" ;;
esac
echo "{\"model\": \"$who\", \"model_id\": \"$model_id\", \"effort\": \"$effort\", \"seconds\": $(( $(date +%s) - start ))}" > "$out/time.json"
cat "$out/time.json"
