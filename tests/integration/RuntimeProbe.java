package dev.sornoski.scccompat.test;

import de.scc.machinery.MachineKind;
import de.scc.machinery.block.MachineBlockEntity;
import de.scc.machinery.recipe.MachineRecipes;
import de.scc.machinery.recipe.Proc;
import dev.sornoski.scccompat.CompatibilityConfig;
import java.util.ArrayList;
import java.util.List;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.crafting.CraftingInput;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.server.ServerStartedEvent;
import net.neoforged.neoforge.items.ItemStackHandler;

@Mod("scc_compat_test")
public final class RuntimeProbe {
    private static int checks;

    public RuntimeProbe() { NeoForge.EVENT_BUS.addListener(RuntimeProbe::started); }

    private static void check(boolean value, String name) {
        if (!value) throw new AssertionError(name);
        checks++;
        System.out.println("SCC_COMPAT_TEST PASS " + name);
    }

    private static void started(ServerStartedEvent event) {
        MinecraftServer server = event.getServer();
        try {
            if (Boolean.getBoolean("scccompat.test.withoutMachinery")) {
                check(CompatibilityConfig.sawdustEnabled(), "optional_machinery_absence_is_safe");
                check(server.getRecipeManager().byKey(ResourceLocation.parse("aero_compat:sawdust_to_pack")).isPresent(), "recipes_work_without_machinery");
                System.out.println("SCC_COMPAT_TEST SUCCESS optional_absent checks="+checks);
            } else if (Boolean.getBoolean("scccompat.test.baseline")) {
                int legacy = 0;
                for (Proc recipe : MachineRecipes.of(server.overworld()).all(MachineKind.SAWING)) {
                    if (BuiltInRegistries.ITEM.getKey(recipe.extra().getItem()).toString().equals("mekanism:sawdust")) legacy++;
                }
                check(legacy > 0, "baseline_without_compat_mod_generates_legacy_mekanism_sawdust");
                System.out.println("SCC_COMPAT_TEST SUCCESS baseline legacy_recipes="+legacy);
            } else run(server);
        }
        catch (Throwable failure) {
            System.out.println("SCC_COMPAT_TEST FAILED " + failure);
            failure.printStackTrace();
        }
        finally { server.halt(false); }
    }

    private static void run(MinecraftServer server) throws Exception {
        boolean enabled = Boolean.getBoolean("scccompat.test.enabled");
        check(CompatibilityConfig.sawdustEnabled() == enabled, "server_config_matches_case");
        ServerLevel level = server.overworld();
        var manager = server.getRecipeManager();
        var conversion = manager.byKey(ResourceLocation.parse("aero_compat:sawdust_to_pack"));
        var cardboard = manager.byKey(ResourceLocation.parse("aero_compat:cardboard_box_from_sawdust"));
        check(conversion.isPresent() == enabled, "conversion_visibility_matches_config");
        check(cardboard.isPresent() == enabled, "cardboard_visibility_matches_config");
        ItemStack legacy = new ItemStack(BuiltInRegistries.ITEM.get(ResourceLocation.parse("mekanism:sawdust")));
        ItemStack canonical = new ItemStack(BuiltInRegistries.ITEM.get(ResourceLocation.parse("ftbmaterials:saw_dust")));
        if (enabled) {
            var raw = conversion.get().value();
            @SuppressWarnings("unchecked") var recipe = (net.minecraft.world.item.crafting.Recipe<CraftingInput>) raw;
            check(recipe.matches(CraftingInput.of(1,1,List.of(legacy)),level), "conversion_accepts_legacy");
            check(!recipe.matches(CraftingInput.of(1,1,List.of(canonical)),level), "conversion_rejects_self_loop");
            ItemStack result = recipe.assemble(CraftingInput.of(1,1,List.of(legacy)),server.registryAccess());
            check(ItemStack.isSameItemSameComponents(result,canonical) && result.getCount() == 1, "conversion_is_one_to_one");
            @SuppressWarnings("unchecked") var box = (net.minecraft.world.item.crafting.Recipe<CraftingInput>) cardboard.get().value();
            for (List<ItemStack> inputs : List.of(List.of(legacy,legacy,legacy,legacy), List.of(canonical,canonical,canonical,canonical), List.of(legacy,canonical,canonical,legacy))) {
                check(box.matches(CraftingInput.of(2,2,inputs),level), "cardboard_accepts_combination");
            }
        }
        var extraField = Proc.class.getDeclaredField("extra");
        extraField.setAccessible(true);
        var book = MachineRecipes.of(level);
        Proc selected = null;
        int sawdustRecipes = 0;
        for (Proc recipe : book.all(MachineKind.SAWING)) {
            ItemStack rawExtra = (ItemStack) extraField.get(recipe);
            String id = BuiltInRegistries.ITEM.getKey(rawExtra.getItem()).toString();
            if (!id.equals("mekanism:sawdust") && !id.equals("ftbmaterials:saw_dust")) continue;
            sawdustRecipes++;
            check(recipe.extra().isEmpty() != enabled, "derived_byproduct_matches_policy");
            check(!recipe.output().isEmpty(), "primary_output_retained");
            if (recipe.inputs().size() == 1 && recipe.inputs().getFirst().test(new ItemStack(Items.OAK_LOG))) selected = recipe;
        }
        check(sawdustRecipes > 0, "real_derived_sawdust_source_found");
        check(selected != null, "oak_sawing_recipe_found");
        Proc nonSawing = new Proc("test:other",MachineKind.CRUSHING,selected.inputs(),selected.output(),legacy,1.0f,20,1.0f,"",0.0f);
        check(!nonSawing.extra().isEmpty(), "other_machine_kinds_unchanged");
        Proc nonSawdust = new Proc("test:stick",MachineKind.SAWING,selected.inputs(),selected.output(),new ItemStack(Items.STICK),1.0f,20,1.0f,"",0.0f);
        check(nonSawdust.extra().is(Items.STICK), "other_byproducts_unchanged");
        Proc canonicalExtra = new Proc("test:canonical",MachineKind.SAWING,selected.inputs(),selected.output(),canonical,1.0f,20,1.0f,"",0.0f);
        check(canonicalExtra.extra().isEmpty() != enabled, "canonical_byproduct_also_guarded");
        BlockPos pos = new BlockPos(0,100,0);
        var block = BuiltInRegistries.BLOCK.get(ResourceLocation.parse("scc_machinery:sawing_calculator"));
        var machine = new MachineBlockEntity(pos,block.defaultBlockState());
        machine.setLevel(level);
        var inventoryField = MachineBlockEntity.class.getDeclaredField("inv");
        inventoryField.setAccessible(true);
        ItemStackHandler inventory = (ItemStackHandler) inventoryField.get(machine);
        var inSlot = MachineBlockEntity.class.getDeclaredMethod("inSlot",int.class,int.class);
        inSlot.setAccessible(true);
        inventory.setStackInSlot((int)inSlot.invoke(null,0,0),new ItemStack(Items.OAK_LOG));
        var finish = MachineBlockEntity.class.getDeclaredMethod("finish",ServerLevel.class,int.class,Proc.class,int[].class,int.class);
        finish.setAccessible(true);
        finish.invoke(machine,level,0,selected,new int[]{0},1);
        int dust = 0, primary = 0;
        for (int i=0;i<inventory.getSlots();i++) {
            ItemStack item = inventory.getStackInSlot(i);
            if (item.is(legacy.getItem()) || item.is(canonical.getItem())) dust += item.getCount();
            if (item.is(selected.output().getItem())) primary += item.getCount();
        }
        check((dust > 0) == enabled, "actual_machine_finish_respects_byproduct_policy");
        check(primary == selected.output().getCount(), "actual_machine_finish_preserves_planks");
        System.out.println("SCC_COMPAT_TEST SUCCESS enabled="+enabled+" checks="+checks+" derived="+sawdustRecipes);
    }
}
