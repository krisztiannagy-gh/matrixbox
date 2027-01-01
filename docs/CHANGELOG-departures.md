# Departures app — changelog (krisztiannagy-gh build)

Builds of the official MatrixBOX Departures app (based on official v0.985, 15 Nov 2026) with Budapest/BKK support.
Install/update from the box's **Apps** page with `repository_url` set to this fork. Restart the box after a new release so it sees the new version.

## 0.997 — HTTPS speed test: certificate fix (2027-01-01)
- The test page `/pa/https` brings its own list of certificate authorities (`https_roots.txt`, 17 KB), because the firmware refused linieno.com's certificate (`OSError -12288`). It also reports which authority signed it. Certificates are still checked.

Update from the box's **Apps** page (restart the box first so it sees the new version).

## 0.996 — HTTPS speed test (2027-01-01)
- **New temporary page `/pa/https`:** measures how long requests to linieno.com stop the board: unencrypted, encrypted with a new connection, encrypted with a connection kept open. Nothing else changes. Loaded only when opened (7 KB on the box).

Update from the box's **Apps** page (restart the box first so it sees the new version).

## 0.995 — London Underground skin (2026-11-20)
- **New skin: London Underground** (needs London Underground skin v1, which downloads when you pick it). Its settings block: *Long station names* (scroll or cut), *Hide trains to* (destinations of the other direction), and the *Line* and *Direction* shown when there are no trains.
- The station's *Direction* dropdown is hidden while this skin is active: T-Skylt sends no direction for London, so it has no effect there.
- Skins can now ask the app for the seconds to each train's expected time (the London skin uses them to time a train's departure). Other skins are unchanged.

Update from the box's **Apps** page (restart the box first so it sees the new version).

## 0.994 — Smoother PA scrolling (2026-11-20)
- **Settings page:** the announcements card checks the box's status only while the page is visible, every 10 s instead of 5 (each check stops the board's animation for a moment).
- **New page `/pa/perf`:** scrolling statistics from the box: stalls, memory clean-ups, requests, main-loop time, free memory. `?reset=1` starts a new measurement. Linked at the bottom of the announcements card.
- The PA engine no longer makes garbage on every animation frame. Needs BKK skin v12 (installs automatically) for the rest of the smoothing.

Update from the box's **Apps** page (restart the box first so it sees the new version).

## 0.993 — Smaller install (2026-11-20)
- The app's README moved to `docs/README-departures.md`, so the box no longer downloads it. The app removes the old copy from the box the first time it starts (3 KB). The box's installer never deletes files by itself, so this one-off cleanup is needed.
- The announcement preview on the settings page reads the new compact font files of BKK skin v9 and Wiener Linien skin v4 (fonts **20 KB smaller** together). Older font files still work.

Update from the box's **Apps** page (restart the box first so it sees the new version).

## 0.992 — Passenger announcements (2026-11-20)
- **New card on the settings page: Passenger announcements** (shown while the BKK FUTÁR skin is active; needs BKK skin v8, which installs automatically). One of each:
  - **Full-screen PA:** every board row is fixed or scrolling text, with a pixel-exact counter and a preview. Start now or at a date and time; end never or at a date and time. It hides the Scrolling PA and skips reminders while it's up.
  - **Scrolling PA:** one text up to 250 characters in the bottom row, looping. Same start and end options. Hidden under a full-screen PA and back afterwards if still live.
  - **Reminder:** a bottom-row text every 2–60 minutes, 1–5 loops each time. Skipped while another PA is on the board.
  - Each PA has its own separator (default `***`; empty = a gap). Scroll speed slow / normal / fast for all.
  - A PA is locked while it's on. Switching off (or reaching its end) lets the current pass finish. A PA that reaches its end switches itself off.
  - **Box time** is shown, because start and end times use the box clock.
- PAs are stored in the app's settings (not per skin), so other skins can show them later.
- Host: the box clock records when it was last set; skins can ask for spare departure rows.

Update from the box's **Apps** page (restart the box first so it sees the new version).

## 0.991 — BKK static mode: text or logo (2026-11-18)
- **BKK FUTÁR skin:** new setting *Static mode shows* (BKK FUTÁR text / BKK logo), next to *Show BKK FUTÁR instead of departures*. Needs BKK skin v7, which installs automatically.

Update from the box's **Apps** page (restart the box first so it sees the new version).

## 0.990 — Vienna skin (2026-11-17)
- **New skin: Wiener Linien (Vienna).** Pick it in the skin list on the settings page; it downloads from your fork (see Wiener Linien skin v1 for what it shows).
- **Its settings** appear under the skin picker while it's active: *Board style* (Street (tram & bus) / U-Bahn), *Shorten long names*, *Show departures up to (minutes)*.
- Settings the skin doesn't use are hidden while it's active, now including the **LED tone** (the skin has its own amber and green).

Update from the box's **Apps** page (restart the box first so it sees the new version).

## 0.989 — No more dark board (2026-11-17)
- **Shorter wait for stalled requests:** a data request now gives up after **10 seconds instead of 50**. Before, one stuck request could freeze the board for up to a minute. The T-skylt server can no longer raise this limit remotely.
- **BKK FUTÁR skin:** the general "No more departures" text setting is hidden while the skin is active, because the skin now has its own status screens (see BKK skin v6, which installs automatically).

Update from the box's **Apps** page (restart the box first so it sees the new version).

## 0.988 — BKK static mode simplified (2026-11-17)
- The BKK FUTÁR skin's static mode is now a single switch: **Show BKK FUTÁR instead of departures**. The picture option from 0.987 has been removed.

## 0.987 — Brightness control (2026-11-17)
- **New Brightness setting (1–5)** under *Advanced*, next to *Tone*. The setting already existed in the app but had no control on the settings page.
  Tip: at the lowest level the orange can briefly shift lighter while new data loads; level 2 or higher keeps it steady.
- **BKK FUTÁR skin:** setting to show static content instead of departures. Its picture option was removed again in 0.988.

## 0.986 — Budapest (BKK FUTÁR) support: first release of this build (2026-11-17)
**New**
- **BKK FUTÁR (Budapest) skin** available in the skin picker. Skins can now be downloaded from their own repository; this one comes from `krisztiannagy-gh/departures_skins`.
- **Departures under 1 minute stay on the board** instead of disappearing.
  - Skins can ask for them (the BKK skin does).
  - In the stock list view, the new **Departing / at stop** switch keeps them on the board with the minutes column empty and the destination blinking, until 15 s after departure. Blink speed is adjustable.
- **Route before destination (►)**: BKK headsigns like "Alkotás utca ► Bécsi út / Vörösvári út" now show only the final destination by default.
  - Switch to *Show* to see the full headsign.
  - Any arrow-like separator is recognised. The stock fonts draw it as `>` instead of an empty box.
  - The option appears next to the stop picker when the operator is Budapest.

**Improved**
- **The settings page only shows what applies to the active skin.** Skins declare which general settings they don't use; those are hidden while the skin is active. Other skins are unchanged.

**Fixed**
- The periodic "show station name" text is no longer drawn over skins that hide that setting.

**Installing**
Set the box's `repository_url` to `https://raw.githubusercontent.com/krisztiannagy-gh/matrixbox/refs/heads/main/`, then update **Departures** from the **Apps** page.
