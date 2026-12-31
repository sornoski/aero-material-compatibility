package dev.sornoski.scccompat;

import net.neoforged.neoforge.common.ModConfigSpec;

public final class CompatibilityConfig {
    public static final ModConfigSpec SPEC;
    private static final ModConfigSpec.BooleanValue SAWDUST_ENABLED;

    static {
        var builder = new ModConfigSpec.Builder();
        builder.push("sawdust");
        SAWDUST_ENABLED = builder.comment("Enable compatibility recipes and retain Sawing Calculator sawdust byproducts. False disables these two recipes and suppresses only sawdust secondary outputs from SCC: Calculated Machinery. Existing stock, primary outputs and ordinary Mekanism machines are unchanged. Restart the server after changing this setting.")
                .worldRestart().define("enabled", true);
        builder.pop();
        SPEC = builder.build();
    }

    private CompatibilityConfig() {}

    public static boolean sawdustEnabled() {
        return !SPEC.isLoaded() || SAWDUST_ENABLED.get();
    }
}
