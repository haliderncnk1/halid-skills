---
name: tiktok-live-connector
description: Integrate and debug the unofficial Node.js tiktok-live-connector for TikTok LIVE gifts, comments, joins, like and follow events, reconnects and live game overlays. Use for inbound event handling and tests in Gift Games.
---
# TikTok LIVE connector

Read [the connector API](references/connector.md) for event shapes and lifecycle. Check the project lockfile and installed TypeScript declarations against this snapshot first. Do not assume a receiving connection grants permission to send chat or moderate users.

1. Locate the existing Node service and event adapter. Keep one connection per active room, register listeners before connecting, catch errors and distinguish offline from transient failures. Use bounded backoff with jitter and cancel retries on stop or room change. Remove duplicate listeners.
2. Normalize the username and pass it to TikTokLiveConnection. Keep credentials server-side. Inspect any external signing configuration and avoid logging session values. Use the project's package manager to add tiktok-live-connector only in an intended target project.
3. Normalize event IDs, room, sender, timestamps and counts. For streak gifts, either apply deltas against the previous cumulative total or settle the final total once. Never do both. Bound deduplication state and expire completed streaks. Preserve signed comment commands as strings until the active game validates them. Render usernames as text.
4. Test recorded or synthetic input for single gifts, repeated counts, a delayed final event, two identical gifts with distinct IDs, reconnect replay, comments, likes, follows, and room changes. Verify the resulting game state and overlay separately. Keep live verification distinct from fixture results and use only an authorized stream for live checks.
