---
name: heating-schedule
description: The Scheduler-driven comfort-setpoint schedules (six weekday/weekend schedules, the Heating Schedule dashboard), why they write the comfort helper and not the PID, how the vendored scheduler differs from upstream, and its gotchas. Read before creating, editing or renaming a schedule, or touching custom_components/scheduler.
aliases: [scheduler, heating schedule, Heating Schedule dashboard, scheduler-card, comfort schedule, marketplace]
updated: 2026-12-02
---

# Heating schedules (Scheduler component, since 2026-11-22)

## How it is wired

- `[stated]` (Charles, 2026-11-22) The editor is the Scheduler card (nielsfaber), not a home-made one or the core
  `schedule` helper. Each schedule's action is `input_number.set_value` on
  `input_number.{room}_comfort_setpoint`; nothing else is wired to the heating.
- **A schedule must write the comfort helper, never the PID climate** `[inferred from trv-room-policy.yaml, 2026-11-22]`:
  during setback the [policy](memory/notes/heating-policy.md) reads a PID setpoint edit as comfort + offset, so a
  climate-targeting scheduler would inflate comfort by 2 degC.
- Component 3.3.9 and the card are vendored by hand (PR #111): `custom_components/scheduler`,
  `www/community/scheduler-card/`. One marked local patch (PR #112) pops the stale entity when a schedule is renamed.
  `[stated]` (Charles, 2026-11-22) stay on the vendored copy until upstream nielsfaber/scheduler-component PR #555
  (same one-line fix, issue #556, open since 2026-11-06) is merged and released; then move to the marketplace version
  and delete the vendored copy. Unchecked: whether the marketplace can install scheduler (component and card). The
  switch restarts HA. Nothing was filed upstream; a +1 on #556 is Charles's call.
- Live-only, in `.storage`, not in git `[found: live, 2026-11-22]`: the Scheduler config entry, the card resource
  `/local/community/scheduler-card/scheduler-card.js?v=1`, the schedules, and the dashboard
  "Heating Schedule" (storage id `dashboard_scheduler_preview`, url `dashboard-scheduler-preview`; the url cannot be
  renamed). `[stated]` (Charles) separate dashboard rather than converting the generated Tech strategy dashboard.
  Opened to all users (`require_admin: false`, websocket `lovelace/dashboards/update`) at Charles's request; the
  scheduler's websocket commands carry no admin check, so non-admins can view and edit schedules from it.

## The six schedules `[found: live, 2026-11-22]`

Slots 00:00-06:00 / 06:00-10:00 / 10:00-00:00 per schedule. "workday" falls back to Mon-Fri and "weekend" to Sat/Sun
because the Workday integration is not installed.

| Room | Weekday entity | Weekend entity | Values at creation (weekday / weekend) |
|---|---|---|---|
| Master bedroom | `switch.schedule_443c4f` | `switch.schedule_d1ae0e` | 20 / 24 / 20 both |
| Living room | `switch.schedule_2a1e35` | `switch.schedule_b41f96` | 18 / 18 / 22 both (created 22 / 22 / 22, Charles edited the weekday first) |
| Bedroom | `switch.schedule_db51cd` | `switch.schedule_8e5241` | 23 / 23 / 23 both |

Names are "<Room> weekday" / "<Room> weekend" (stored in the scheduler store, set via `scheduler.edit`). Values are
Charles's to edit; read them live.

## Gotchas `[found: live + scheduler source, 2026-11-22]`

- **Creating or editing a schedule fires its currently active slot at once** and overwrites a hand-set comfort value
  (creating the weekend master bedroom schedule on a Sunday moved 21 to 20; put back by hand). A Git-pull restart does
  NOT re-fire active slots (checked across the PR #112 restart): a hand-set override holds until the next slot start.
- Nothing runs at slot end; only slot starts write.
- Before PR #112, renaming a schedule in the card removed its entity (`async_add_entity` skipped ids still in
  `hass.data["scheduler"]["schedules"]`); the store kept it. Fixed and verified live: all six renamed, entity_ids
  (`switch.schedule_<id>`) unchanged.
- The card logs a `TypeError` in `_updateSchedule` on the name input's change event; harmless noise. It ignores a
  `title` option. The numeric Value box for input_number is a plain input (no slider); `customize` is YAML-only.
- A schedule action is one service call, so weekday/weekend means two schedules per room.
