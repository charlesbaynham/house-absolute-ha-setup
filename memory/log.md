# Memory log (append-only)

<!--
Every session APPENDS terse observations here as it works — never edit or
reorder existing lines. The memory-compact skill's filing pass files them into
memory/notes/ and the digest, then removes exactly the lines it filed. Git
history preserves everything.

Format, one observation per line:

- [YYYY-MM-DD] TYPE: observation

TYPE is one of:
  DECISION  — a choice was made (record the choice AND the reason)
  STATE     — something changed: built, fixed, broke, merged, deployed
  LEARNED   — a fact worth not re-discovering (gotcha, quirk, preference)
  OPEN      — a question raised or task deferred
  RESOURCE  — an ID, path, URL, or environment fact worth keeping
  CORRECTION— something previously believed/recorded is wrong

Rules for writers:
- One line each, written at the moment the thing happens — not batched at the end
  (sessions die without warning; unlogged observations are lost).
- Provenance matters: "User decided X" vs "I suggested X (not yet confirmed)".
  Never log your own suggestion as the user's decision.
- Never log secrets, tokens, or credentials.
- Hypotheticals stay marked as hypothetical.
-->

<!-- compaction-baseline: filed 2026-12-02T23:42:54Z -->
- [2026-12-19] GOTCHA: bedside Hue dimmer 'on' (top) button does nothing: script.master_bedroom_full calls scene.master_bedroom_full, but the live entity_id of scene 'Master bedroom full' (unique_id 1771801736357) is scene.master_bedroom_on (stale registry id; scene.turn_on on a missing entity is a silent no-op, trace shows no error). Same script serves the door switch's right button. Fix pending Charles's choice: rename registry id live vs point script at _on (PR). scenes.yaml already worked around this for 'minimum' by issuing a new id.
- [2026-12-19] STATE: renamed live scene.master_bedroom_on -> scene.master_bedroom_full (registry, unique_id 1771801736357); verified script.master_bedroom_full lights lamp 255 + main lights; no dashboard referenced the old id. Bedside 'on' and door-switch right button fixed. PR #117 (comment-only) records the registry-drift trap in packages/master_bedroom_lights.yaml.
