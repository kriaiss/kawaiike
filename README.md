<div align="center">
    <pre>
     ____  __.  _____  __      __  _____  .___.___ ____  __.___________
    |    |/ _| /  _  \/  \    /  \/  _  \ |   |   |    |/ _|\_   _____/
    |      <  /  /_\  \   \/\/   /  /_\  \|   |   |      <   |    __)_ 
    |    |  \/    |    \        /    |    \   |   |    |  \  |        \
    |____|__ \____|__  /\__/\  /\____|__  /___|___|____|__ \/_______  /
            \/       \/      \/         \/                \/        \/ 
    </pre>
</div>
<p align="center">
    Anti-sleep power management utility for ktools.
</p>
<p align="center">
    <img src="https://img.shields.io/badge/python-3.9+-blue?style=flat-square" alt="Python">
    <img src="https://img.shields.io/badge/platform-macOS-lightgrey?style=flat-square" alt="Platform">
    <img src="https://img.shields.io/badge/ktools-2.0.0+-brightgreen?style=flat-square" alt="ktools">
</p>

⠀

## What is kawaiike?

`kawaiike` is an anti-sleep toggle for `ktools`. It lets you keep your Mac awake on demand directly from the `ktools` menu bar tray menu.

> **Note:** `kawaiike` may work unstably due to macOS limitations.

## Screenshots section

<div align="center">
<table>
  <tr>
    <td align="center"><b>Light Mode</b><br><img src="kawaiike_light.png" alt="Light Mode" width="420"></td>
    <td align="center"><b>Dark Mode</b><br><img src="kawaiike_dark.png" alt="Dark Mode" width="420"></td>
  </tr>
</table>
</div>

## Features
* **Sleep Prevention**: Keeps display sleep, idle sleep, and system sleep disabled while active.
* **Menu Bar Toggle**: Checkable tray item switches between **kawaiike inactive** and **kawaiike active**.
* **Status Toasts**: Displays on-screen notifications when anti-sleep turns on, off, or fails to start.

⠀

## How to Use (For Users)

1. Open **ktools Plugin Manager → repository manager**, find **kawaiike**, and click **install** (or import `kawaiike.zip` via **import plugins**).
2. Click the `ktools` icon in your macOS menu bar.
3. Click **kawaiike inactive** to keep your Mac awake — the item switches to **kawaiike active** and shows a notification.
4. Click **kawaiike active** again to allow normal sleep.

⠀

---

## For Developers

### 1. Architecture & Implementation
* **Window / Layer**: Headless tray plugin (`self.window` / `self.shell` / `self.monitor` not defined, `self.name = "kawaiike"`).
* **Tray Action**: Creates a checkable `QAction("kawaiike inactive", self.ktools.manager)` connected to `toggle_kawaiike` and calls `self.ktools.refresh_menu()` on state changes.
* **Power Assertion Subprocess**: `start_caffeinate()` launches `subprocess.Popen(["caffeinate", "-d", "-i", "-s"], stdin=DEVNULL, stdout=DEVNULL, stderr=DEVNULL)` to block display (`-d`), idle (`-i`), and AC system (`-s`) sleep.
* **Notifications**: Calls `self.ktools.notify("system will stay awake")`, `"kawaiike start failed"`, and `"system can now sleep"`.

### 2. Configuration, Dependencies & Hooks
* **Config / `preserve`**: None (`preserve: []`, no `.json` config file or `config_path`).
* **Dependencies**: None (`dependencies: []`; relies on macOS built-in `caffeinate`).
* **Settings & Hotkeys**: None (`settings` and `hotkeys` omitted in `inf.json`; `Plugin` has no `.toggle` attribute).
* **Lifecycle Hooks**:
  * `get_actions()` returns `[self.action]`.
  * `update_theme()` is a no-op.
  * `unload()` invokes `stop_caffeinate()`, which calls `self.process.terminate()`, waits `1` second, falls back to `self.process.kill()` on `subprocess.TimeoutExpired`, resets `self.is_active = False`, resets the menu item text, and calls `self.ktools.refresh_menu()`.
