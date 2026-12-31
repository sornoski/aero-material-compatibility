package dev.sornoski.scccompat;

import com.mojang.serialization.MapCodec;
import net.minecraft.resources.ResourceLocation;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.ModContainer;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.config.ModConfig;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.common.conditions.ICondition;
import net.neoforged.neoforge.event.server.ServerAboutToStartEvent;
import net.neoforged.neoforge.registries.DeferredRegister;
import net.neoforged.neoforge.registries.NeoForgeRegistries;

@Mod("aero_compat")
public final class SccMaterialCompatibility {
    private static final DeferredRegister<MapCodec<? extends ICondition>> CONDITIONS =
            DeferredRegister.create(NeoForgeRegistries.Keys.CONDITION_CODECS, "aero_compat");

    public SccMaterialCompatibility(IEventBus bus, ModContainer container) {
        container.registerConfig(ModConfig.Type.SERVER, CompatibilityConfig.SPEC);
        CONDITIONS.register("sawdust_enabled", () -> SawdustEnabledCondition.CODEC);
        CONDITIONS.register(bus);
        NeoForge.EVENT_BUS.addListener(SccMaterialCompatibility::beforeServerStart);
    }

    private static void beforeServerStart(ServerAboutToStartEvent event) {
        if (CompatibilityConfig.sawdustEnabled()) return;
        var manager = event.getServer().getRecipeManager();
        var retained = manager.getRecipes().stream().filter(holder -> !isCompatibilityRecipe(holder.id())).toList();
        manager.replaceRecipes(retained);
    }

    private static boolean isCompatibilityRecipe(ResourceLocation id) {
        return id.getNamespace().equals("aero_compat") &&
                (id.getPath().equals("sawdust_to_pack") || id.getPath().equals("cardboard_box_from_sawdust"));
    }
}
