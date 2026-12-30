# Aero Material Compatibility (unofficial) v1.1.0 (Stable)

## English
Small standalone original NeoForge low-code resource mod. Intended for FTB Skies 2: Aero 1.19.0, Minecraft 1.21.1, NeoForge 21.1.268, Mekanism 10.7.19.85 and FTB Materials 21.1.4; SCC 1.7.3 is optional and was present in the previously validated environment. Requires Mekanism and FTB Materials, not SCC. No KubeJS installation required for the two recipes.

- One-way 1:1 conversion from legacy Mekanism sawdust to FTB Materials saw dust. Component ingredient prevents canonical self-conversion.
- Additional cardboard box recipe accepts canonical, legacy and mixed 2x2 wood dust combinations, retains original recipe and produces one box.
- Additive wood/saw tag entries; no global unifier alteration, automatic stock migration, reverse conversion, original JAR changes, world data, credentials, or third-party assets.
- Other canonical-only recipes can use the manual conversion; this does not globally unify SCC storage. JEI/SCC terminal visibility is not guaranteed. No claim that SCC created legacy stock. Version 1.1.0 passed dedicated-server startup and recipe-manager checks: 1:1 legacy conversion with no self-conversion; cardboard recipes accepted legacy, canonical and mixed 2x2 stacks. The original Mekanism recipe remains present in its source JAR; no original recipe removal is included. Client loading and a multiplayer world join are confirmed. Version 1.1.0 is stable for the two documented recipes and additive tags. Visual JEI and SCC-terminal presentation remains unverified and is not a release guarantee. Existing unrelated modpack errors are outside this package scope.

Install on both client and dedicated server with compatible dependency versions. Stop them and make an off-host complete world backup first. Remove/move any prior aero_compat JAR outside mods (same mod ID), keeping its bytes for rollback. Put the release JAR in mods on both sides. Do not copy other AERO pack patches or third-party mods from this project. Previously installed separate KubeJS sidecars remain separate, not included or required. Launch and verify logs and recipes. To roll back, stop both, remove only this JAR and restore the old one; preserve the world backup. Never install two versions of aero_compat.

## Português
Mod de recursos independente e não oficial, para Minecraft 1.21.1/NeoForge 21.1.268, Aero 1.19.0, Mekanism 10.7.19.85 e FTB Materials 21.1.4; SCC 1.7.3 é opcional (integrava o ambiente validado). As duas receitas não dependem de KubeJS.

- Conversão num único sentido, 1:1, da serradura antiga Mekanism para FTB Materials; o ingrediente por componentes evita a autoconversão.
- Receita adicional de caixa de cartão aceita os materiais canónico, antigo e misto, em 2x2, preserva a receita original e produz uma caixa.
- Tags aditivas; sem alteração global do unificador, migração automática, receita inversa, alterações aos JARs originais, dados do mundo, credenciais ou recursos de terceiros.
- Outras receitas que exigem o material canónico podem utilizar a conversão manual. Não há unificação global automática de stock SCC. Visibilidade do JEI/terminal SCC por testar; não se atribui a origem do stock antigo ao SCC. A versão 1.1.0 passou nos testes de arranque do servidor dedicado e do gestor de receitas: conversão 1:1 sem autoconversão; caixa de cartão com combinações antigas, canónicas e mistas em 2x2. A receita original do Mekanism mantém-se presente no JAR de origem; não removemos receitas originais. Carregamento do cliente e entrada num mundo multijogador confirmados. A versão 1.1.0 é estável para as duas receitas e tags aditivas documentadas. A apresentação visual no JEI e terminal SCC continua sem validação e não é uma garantia desta publicação. Erros de outros mods ficam fora do âmbito deste pacote.

Instalar em cliente e servidor compatíveis, ambos parados, só após backup integral externo do mundo. Mover qualquer JAR aero_compat antigo para fora de mods, guardando-o para rollback (mesmo ID); instalar este JAR em ambos. Os scripts laterais KubeJS já existentes ficam separados. Para reverter, parar ambos, retirar apenas este JAR e repor o anterior. Nunca manter duas versões de aero_compat.

Issues/reports: English or Portuguese. Include exact game/loader/pack/mod versions, steps, expected vs actual, sanitized minimal logs and whether clean or modified pack. Never include personal data, server addresses or authentication tokens. See BUG_REPORT.md.

Source and build: MIT, Python >=3.11. Run python build.py then python tests.py. No external build dependencies.
