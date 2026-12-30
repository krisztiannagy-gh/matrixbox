### System 0.990 — security release

Closes functions on the box's web page that anyone on your Wi-Fi could use without a password. Details: `docs/security-0.990.md`.

- **Removed:** code runner (`/repl`), web terminal, AI chat, file manager and the settings dump (`/settingsx`). Anyone on the same network could use them to run code on the box or read your Wi-Fi password.
- **Update address locked:** it's no longer shown or changeable on the settings page. The address already on the box stays.
- **Deleting is limited to installed apps.** It could previously delete any folder, including the system.
- **Cleanup:** on first start the box deletes the removed files (~58 KB freed).
- **Unchanged:** Departures, skins, settings, Wi-Fi, app updates, USB recovery.

**Install:** at home on stable Wi-Fi. On the box's web page, open **Apps** (restart the box first so it sees the new version) and press **Update** next to *System*. Stay near the box for 15 minutes. If it doesn't start: hold the button while plugging in USB to open it as a drive.
