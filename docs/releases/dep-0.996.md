### HTTPS speed test (temporary)

- **New page `/pa/https`:** measures how long encrypted requests stop the board's animation. It compares an unencrypted request, an encrypted one with a new connection, and an encrypted one over a connection that stays open. It takes about 2 minutes and only contacts linieno.com.
- Nothing else changes: departures, skins, announcements and settings work as before. The test code is loaded only when you open the page; after a restart it uses no memory.
- It will be removed in a later version.

**How to use:** open `http://<your box's address>/pa/https`, press **Start**, keep the page visible, then press **Copy result**.

**Tested:** in the simulator only, not on a real box yet.

**Undo:** not needed. To be safe, reinstall 0.995 by reverting this change on GitHub and updating from the Apps page.

Update from the box's **Apps** page (restart the box first so it sees the new version).
