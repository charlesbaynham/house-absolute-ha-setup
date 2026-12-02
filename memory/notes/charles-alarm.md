---
name: charles-alarm
description: Charles's alarm package (packages/alarm_charles.yaml, Charles alarm dashboard), the Leave House Time light flash (PR #116) and the nightly "Morning alarm check" scheduled task that drives it. Read before changing the alarm, the leave-house helpers or that task.
aliases: [leave house time, leave warning, morning alarm check, charles alarm dashboard, leave house flash]
updated: 2026-12-02
---

# Charles's alarm and the Leave House Time flash

## Leave House Time (live 2026-12-02, PR #116)

- `[stated]` (Charles, 2026-11-30) A "Leave House Time" box on the Charles alarm dashboard with its own on/off boolean:
  `input_datetime.charles_leave_house_time` and `input_boolean.charles_leave_house_enabled`, no initial values
  (live defaults 00:00:00 / off, so nothing flashes until something sets them). Automation "Charles's leave warning"
  (`automation.charles_s_leave_warning`) flashes the house lights 5 min before and at the time (6 flashes at the time,
  3 before) when the boolean is on, then restores them from a scene. Gaby's room (`light.bedroom_*`) is excluded, every
  other room is in.
- `[inferred]` (not stated) the garden lights and `light.master_bedroom_lamp` are also excluded (the lamp's off to on
  after 05:00 would fire the rain warning early; master ceiling lights are flashed instead).
- History: a first version (PRs #114, #115, fixed time 06:05, helper `input_datetime.charles_leave_time`) went live
  2026-11-29 and really fired on 2026-11-30 at 06:05 UTC. Charles reverted it (1224c8b) because 06:05 was his own
  error, not a bug, and asked for the reworked helper-driven version (#116). The old helper no longer exists.
- Not yet flash-tested live (household home late evening). The helpers have no area, like the other
  `charles_alarm` helpers; WORKSPACE.md's area rule applies to anything a person operates.
- Gotcha `[found: live, 2026-11-29]`: a time trigger on an entity takes its offset inside `at:`
  (`at: {entity_id: ..., offset: '-00:05:00'}`). A top-level `offset:` made the automation load `unavailable` while
  `/api/config/core/check_config` still said valid. Check the automation's state after merging.

## Morning alarm check (scheduled task)

`trig_01AreLffssvdsiwEpVb9JrEX`, nightly 21:42 London, Haiku. Resets the alarm time to 09:00 (R1). Updated 2026-11-30 at Charles's request (`[stated]`) to also handle the leave-house helpers:
it skips them silently if they do not exist; housekeeping R3 turns the leave switch off if it was left on for over
60 min (every day); on a "yes" to the alarm it also sets the leave time to T (the leave-home time) and turns the switch
on. `[inferred]` choice, not stated: a "No" sets neither.
