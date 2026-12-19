#!/usr/bin/env python3
"""UserPromptSubmit: once a chat passes START tokens, show the user a notice suggesting a new chat with a handover. Shows it again at each further STEP tokens."""
import json, os, sys

START = 150_000  # set to the amount the user chooses
STEP = 50_000   # set to the amount the user chooses


def chat_size(path):
    size = 0
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                usage = (entry.get("message") or {}).get("usage") if entry.get("type") == "assistant" else None
                if usage:
                    size = usage.get("input_tokens", 0) + usage.get("cache_read_input_tokens", 0) + usage.get("cache_creation_input_tokens", 0)
    except OSError:
        pass
    return size


data = json.load(sys.stdin)
size = chat_size(data.get("transcript_path", ""))
if size < START:
    sys.exit()
level = START + (size - START) // STEP * STEP
state = os.path.expanduser(f"~/.claude/hooks/chat-size-state/{data.get('session_id', 'unknown')}")
try:
    with open(state) as f:
        if int(f.read() or 0) >= level:
            sys.exit()
except (OSError, ValueError):
    pass
os.makedirs(os.path.dirname(state), exist_ok=True)
with open(state, "w") as f:
    f.write(str(level))
print(json.dumps({"systemMessage":
    f"This chat is now about {size // 1000}k tokens. Every step in a chat this long costs more than in a new chat. "
    "To move to a new chat, ask for a handover."}))
