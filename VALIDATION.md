# Version 1.1.0 stable validation

Author: Sornoski. Contact: sornoski@gmail.com. Updated: 2026-12-30.

The stable release retains the exact JAR published as the 1.1.0 beta. No recipe, tag, dependency, mod identifier or executable class was changed for promotion.

SHA-256: `5f7d83105683275724c1c394ec99c7ed7f6fc86431eed988f81fdcf4f0db938d`.

Validated environment: FTB Skies 2: Aero 1.19.0, Minecraft 1.21.1, NeoForge 21.1.268, Mekanism 10.7.19.85, FTB Materials 21.1.4; optional SCC 1.7.3.

Completed checks:

- Archive CRC, exact entry scope, loader/dependency metadata, recipe inputs/results, additive tags and icon dimensions.
- Original public beta asset matches the installed client artifact byte for byte.
- Dedicated server startup and recipe-manager checks repeated after an unrelated SG Economy update.
- Legacy Mekanism sawdust converts to FTB Materials saw dust at 1:1, and canonical self-conversion is rejected.
- Legacy, canonical and mixed 2x2 sawdust stacks resolve to one cardboard box through the actual crafting manager.
- The client loaded the resource mod and completed a multiplayer world join.

Limitations:

- JEI layout and SCC terminal presentation were not manually verified. The release guarantees the documented recipes and tags, not viewer layout or automatic stock migration.
- Other packs and dependency versions have not been certified.
- The environment has unrelated mod errors. Applied Pneumatics menu registration and SG Economy configuration synchronization fixes are separate and are not bundled in this package.

Only sanitized validation statements are published. Raw logs, player identifiers, server addresses and credentials are excluded.
