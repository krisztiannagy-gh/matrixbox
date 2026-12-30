# Security changes in system 0.990

This fork's system (based on MatrixBOX system 0.989) had several functions on the box's web server that answered anyone on the same Wi-Fi without a password. System 0.990 removes them. They are also still present in upstream MatrixBOX system 1.035 (checked 2026-12-30).

## What was open

| Function | Address | What anyone on the network could do |
|---|---|---|
| Code runner | `POST /repl` | Run any Python code on the box |
| Web terminal | `/system/cmd` | Run any Python code from a terminal page |
| AI chat | `/f/ai`, `/ai/*` | Have an AI write code that runs on the box |
| File manager | `/system/fm`, `/system/fm/*` | Read, write, upload, rename and delete any file, including `settings.txt` with the Wi-Fi password |
| Settings dump | `/settingsx` | Read all settings, including the Wi-Fi password, as text |
| Update address | `repository_url` on `/system/settings` | Point system and app updates at someone else's code |
| App delete | `/?delete=<path>` | Delete any folder, including `lib` (the box would no longer start) |

## What 0.990 changes

- Removes the code runner, web terminal, AI chat, file manager and settings dump, and their menu entries.
- The update address (`repository_url`, `repository_file`) is no longer shown or accepted on the settings page. The address already on the box stays as it is.
- Deleting is limited to installed apps: one folder name with an `__init__.py` inside, never `lib` or a path.
- On first start, `main.py` deletes the removed files from the box (`lib/ai_agent.py`, `lib/cmd.py`, `lib/filemanager.py`, `system_prompt.md`, `ai_log.json`) and the old version file `v0.989`. About 58 KB are freed.
- Removed from the repository: `tools/push.py` and `tools/README.md` (a development tool that used the code runner and file manager).

## What stays the same

- The Departures app, skins, settings and Wi-Fi setup.
- Installing and updating apps and the system from the Apps page.
- USB access: hold the button while plugging in to get the drive; the serial console still works (see README).
- Recovery: T-Skylt's web flasher can always restore stock firmware.

## Still open (not fixed by 0.990)

- The remaining settings pages and app install/update actions still need no password. They can change ordinary settings or reinstall apps from the locked update address, not run code.
- The Wi-Fi password is stored unencrypted on the box (readable with physical access over USB).

## Tested

In the MatrixBOX simulator, booting the whole checkout (old 0.989 vs new 0.990):
- 0.989: `/repl` ran code; `/settingsx` showed the Wi-Fi password; file manager, terminal and AI pages loaded.
- 0.990: all of them gone (redirect to home); settings page loads without the update address; a posted `repository_url` was ignored while other settings saved; `/?delete=lib` refused with 400; Departures 0.995 starts from the menu.
- Not tested on a real box yet.
