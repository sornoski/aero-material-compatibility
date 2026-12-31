# Validation: 1.2.0 beta

Author: Sornoski. Contact: sornoski@gmail.com.

Real NeoForge 21.1.268 dedicated-server tests used fresh disposable worlds, loopback-only networking and copies of installed dependency JARs: Minecraft 1.21.1, Mekanism 10.7.19.85, FTB Materials 21.1.4, SCC 1.7.3 and SCC: Calculated Machinery 1.1.3, plus required libraries. No production world or current client profile was modified.

- Enabled: 40 checks passed. Both compatibility recipes present; conversion rejects self-conversion; cardboard accepts legacy/canonical/mixed inputs. Actual Sawing Calculator finalization preserves planks and produces sawdust.
- Disabled: 34 checks passed. Both compatibility recipes absent; 12 derived sawdust recipes expose no secondary output. Actual machine finalization preserves planks and produces no sawdust. Unrelated machine kinds and byproducts remain intact.
- Baseline without our mod: passed. SCC Machinery derived recipes selected Mekanism sawdust. This identifies a reproducible mechanism, not the historical origin of each stored item.
- Pure policy: eight assertions passed.
- Archive/metadata: passed CRC, resources, conditional recipes, backward-compatible mod ID and production-only class checks.

The probe mod and test classes are excluded from the release artifact. Build logs and integration-results.json are generated under ignored build/.

Limits: this dependency subset is not a clean official Aero installation. Normal graphical client loading, multiplayer world join, JEI presentation and full-pack operation for 1.2.0 remain unverified. Version 1.2.0 is therefore beta. The prior 1.1.0 stable validation is described in the release history and does not certify the new runtime patch.

Optional SCC Machinery absence: two additional runtime checks passed; the mixin is skipped safely and the compatibility recipes remain functional.
