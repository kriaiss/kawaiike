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
    Anti-sleep utility wrapper for ktools.
</p>
<p align="center">
    <img src="https://img.shields.io/badge/python-3.12+-blue?style=flat-square" alt="Python">
    <img src="https://img.shields.io/badge/platform-macOS-lightgrey?style=flat-square" alt="Platform">
</p>

⠀

## What is kawaiike?

`kawaiike` is a very simple power management plugin for `ktools`. It runs a native Python script that hooks into Darwin's subsystem to prevent your Mac from going to sleep.

### Core Features
* **Low Overhead**: Runs inside the `ktools` lifecycle rather than as an independent daemon.
* **Darwin Native**: Traps the system power state using the native `/usr/bin/caffeinate` binary.
* **Leak-Proof**: Cleans up the process tree on hot-reload to prevent background instances from surviving. If the process is "high" and refuses to die, it gets a `SIGKILL`.

⠀

## How to Use (For Users)

1. Download the `kawaiike` `.zip` archive from the Releases page.
2. Open the **ktools Plugin Manager** from your menu bar and click **import plugins** to install it.
3. The plugin registers a single menu action. Click **kawaiike inactive**.
4. It instantly transforms into **kawaiike active** and fires a `ktoast` notification letting you know the system will stay awake.
5. Your display can turn off normally, but the system core will stay awake until you toggle the plugin off.

⠀

> P.S. That's literally it. There's no developer API or complex Qt wizardry here. It just runs `caffeinate`. Enjoy!

by kriaiss.
