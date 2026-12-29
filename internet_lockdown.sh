#!/bin/sh
# internet_lockdown.sh off|headscale|dark|status
# The key can run only the kill switch on homeserver (bin/wallfacer-lockdown.sh in homelab-infra).
exec ssh -i /config/.ssh/wallfacer_lockdown -F /dev/null \
  -o UserKnownHostsFile=/config/.ssh/known_hosts -o StrictHostKeyChecking=accept-new \
  -o BatchMode=yes -o ConnectTimeout=5 root@10.0.1.3 "$1"
