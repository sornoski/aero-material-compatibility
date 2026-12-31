# SCC Material Compatibility (Unofficial)

Version 1.2.0 beta. Author: Sornoski. Contact: sornoski@gmail.com.

Compatibility and bug-fix add-on for **SCC - Super Cool Calculator**, **SCC: Calculated Machinery**, Mekanism and FTB Materials in FTB Skies 2: Aero. This independent project is not endorsed by FTB or the SCC authors. Existing 1.1.0 stable releases remain supported within their documented recipe scope.

SCC: Calculated Machinery derives Sawing Calculator recipes from log-to-plank crafting and selects a wood-dust secondary output using its preferred-mod list. In the tested combination this selects Mekanism sawdust, while the pack uses FTB Materials saw dust. This is a compatibility issue in that combination; it is not evidence of a fault in an unmodified official Aero installation.

## Default behavior

- One-way 1:1 conversion from Mekanism sawdust to FTB Materials saw dust, rejecting canonical self-conversion.
- An additional cardboard box recipe accepts legacy, canonical and mixed 2x2 wood dust ingredients.
- Sawing Calculator sawdust generation remains enabled.

## Server configuration

After the first launch, edit `config/aero_compat-server.toml` while the server is stopped. A world-specific `world/serverconfig/aero_compat-server.toml` can override the global setting. NeoForge synchronizes SERVER configuration to clients.

```toml
[sawdust]
enabled = true
```

Set `enabled = false` to disable both recipes supplied by this add-on and suppress Mekanism/FTB Materials sawdust **secondary outputs** from SCC: Calculated Machinery's Sawing Calculator. Primary outputs, other byproducts, existing stored items and ordinary Mekanism machines remain unchanged. This is not a global ban on all sawdust recipes. Restart the server after changing the setting. The example in `defaultconfigs` is documentation for pack authors, not an automatically installed override.

## Installation and compatibility

Minecraft 1.21.1; Java 21; NeoForge 21.1.268. Tested with Mekanism 10.7.19.85, FTB Materials 21.1.4, SCC 1.7.3 and SCC: Calculated Machinery 1.1.3. Mekanism and FTB Materials are required; SCC Machinery is optional. Other versions are not certified.

Install the same JAR on client and server after backing up and stopping both. Remove the old compatibility JAR from `mods` first: the mod ID remains `aero_compat`, so two versions must never be installed together. Keep the previous artifact for rollback. Version 1.2.0 adds Java runtime logic and is beta pending a normal graphical client/world-join test. It has not been installed on the production server or current AERO client by this development run.

No world migration, automatic stock deletion, global unifier change, KubeJS installation or modification of third-party JARs is included. Roll back by stopping both sides and replacing this JAR with the previous version; retain the world backup.

## Build and tests

Python 3.11+ and JDK 21 are required. The build uses an existing NeoForge 21.1.268 client library installation and compatible dependency JARs; it does not download them.

```sh
python build.py --jdk-bin /path/to/jdk/bin --libraries /path/to/Install/libraries --mods /path/to/instance/mods
python tests.py
```

The integration harness in `tests/run_integration.py` requires a separate NeoForge dedicated-server installation. It runs only in that isolated directory with fresh test worlds and loopback networking. Never point it at a production server. See `VALIDATION.md` for results and limitations. The runtime probe is excluded from the published JAR.

Source: https://github.com/sornoski/aero-material-compatibility

This mod retains its existing MIT license. Reports may be in English or Portuguese; include exact versions, reproduction steps and sanitized logs. Do not include server addresses, personal information or credentials.
