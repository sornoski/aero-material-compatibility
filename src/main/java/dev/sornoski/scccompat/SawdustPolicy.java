package dev.sornoski.scccompat;

public final class SawdustPolicy {
    private SawdustPolicy() {}

    public static boolean suppress(boolean enabled, String machineKind, String itemId) {
        return !enabled && "sawing".equals(machineKind) &&
                ("mekanism:sawdust".equals(itemId) || "ftbmaterials:saw_dust".equals(itemId));
    }
}
