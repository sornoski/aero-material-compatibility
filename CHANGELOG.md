# 1.2.0 Beta

Renames the display name to SCC Material Compatibility (Unofficial), preserving mod ID aero_compat and upgrade compatibility.

Adds a server-synchronized sawdust.enabled setting, default true. False disables the two compatibility recipes and suppresses sawdust secondary outputs from SCC: Calculated Machinery Sawing Calculator recipes, retaining primary outputs and unrelated byproducts. Existing stock and ordinary Mekanism machines are unaffected. SCC Machinery remains optional.

Validated in an isolated NeoForge dedicated server with real dependency JARs, including actual machine finalization. Not installed on production. Graphical client/world-join and full-pack integration remain pending; this release is beta. Existing 1.1.0 stable release is not obsolete.
# 1.1.0 Stable

Promotes the unchanged 1.1.0 artifact after repeated dedicated-server recipe-manager validation and a successful client world join. Supports one-way 1:1 legacy sawdust conversion and an additive cardboard box recipe accepting legacy, canonical and mixed 2x2 inputs. Canonical self-conversion is rejected.

Stable scope: the two documented recipes and additive tags. Visual JEI/SCC terminal presentation and other modpacks are not certified. See VALIDATION.md for evidence and limits. No Applied Pneumatics or SG Economy patches are included.

SHA-256: `5f7d83105683275724c1c394ec99c7ed7f6fc86431eed988f81fdcf4f0db938d`.

# 1.1.0 Beta

EN: Standalone packaging of the sawdust/wood-dust compatibility recipes, with original icon, MIT licensing and bilingual documentation. Dedicated-server startup and crafting-manager validation passed: conversion is 1:1, rejects canonical self-conversion; cardboard accepts legacy, canonical and mixed 2x2 inputs. Client launch, JEI and SCC terminal runtime validation remain pending. No unrelated overrides.

PT: Empacotamento autónomo das receitas de compatibilidade de serradura, com ícone original, licença MIT e documentação bilingue. Arranque do servidor dedicado e testes do gestor de receitas aprovados: conversão 1:1 sem autoconversão; caixa de cartão aceita misturas 2x2 antigas, canónicas e mistas. Arranque do cliente, JEI e terminal SCC ainda por validar. Sem patches não relacionados.
