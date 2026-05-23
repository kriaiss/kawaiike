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
    zero-bloat macos anti-sleep utility wrapper for ktools.
    stay awake. no background electron trash. stay on style.
</p>
<p align="center">
    <img src="https://img.shields.io/badge/python-3.12+-blue?style=flat-square" alt="Python">
    <img src="https://img.shields.io/badge/platform-macOS-lightgrey?style=flat-square" alt="Platform">
</p>

⠀

# what is this?

kawaiike is a minimalist power management injection plugin for ktools. it replaces bloated 50MB standalone menu bar apps with a clean, native 40-line python script that hooks directly into darwin's subsystem to prevent ur mac from going to sleep during long compiles, rendering, or audio exports.

### features

* **zero memory overhead**: runs entirely inside the ktools lifecycle. no independent running daemons.
* **darwin native**: traps the system power state using the native `/usr/bin/caffeinate` binary.
* **leak-proof**: automatic process-tree cleanup on hot-reload to prevent orphan background instances.

⠀

# how to use

* click the ktools menu bar icon.
* hit **kawaiike inactive** -> it transforms into **kawaiike active** and fires a system toast.
* ur display can turn off safely, but the system core will stay awake until u toggle it back off.

⠀

### final thoughts

this plugin is so microscopic i straight up named it a "kawaii" utility just because of how cute and tiny the code is. had nowhere else to put it though, so here is a 40 lines readme for a pocket-sized script. deal with it lol.

by kriaiss.
