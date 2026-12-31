import dev.sornoski.scccompat.SawdustPolicy;

public final class PolicyTest {
    public static void main(String[] args) {
        check(!SawdustPolicy.suppress(true,"sawing","mekanism:sawdust"));
        check(!SawdustPolicy.suppress(true,"sawing","ftbmaterials:saw_dust"));
        check(SawdustPolicy.suppress(false,"sawing","mekanism:sawdust"));
        check(SawdustPolicy.suppress(false,"sawing","ftbmaterials:saw_dust"));
        check(!SawdustPolicy.suppress(false,"crushing","mekanism:sawdust"));
        check(!SawdustPolicy.suppress(false,"sawing","minecraft:stick"));
        check(!SawdustPolicy.suppress(false,"sawing","other:sawdust"));
        check(!SawdustPolicy.suppress(false,"smelting","ftbmaterials:saw_dust"));
        System.out.println("PASS: eight scoped sawdust policy checks");
    }

    private static void check(boolean value) {
        if (!value) throw new AssertionError("Unexpected sawdust policy result");
    }
}
