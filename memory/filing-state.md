# Memory filing state

<!--
Written by the memory-compact skill's filing pass (last_run, last_commit,
last_sessions, retry) and the migrate skill (migrated), and by nothing else.
last_run is when the last pass started gathering: the next pass reads the
sessions, commits and log entries that came after it. retry lists sessions
whose review failed and must be read next time. migrated lists the major-
version migrations this memory has been through; a workspace born on a major
already has that major's structure. Git history keeps the earlier values.
-->

last_run: 2026-12-02T23:41:24Z
last_commit: c4f8e3a4abaa69d559e55065ff6f0ce15cb2fc3c
last_sessions: 0
retry: 
migrated: 1.0.0
