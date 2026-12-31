package dev.sornoski.scccompat.mixin;

import de.scc.machinery.MachineKind;
import dev.sornoski.scccompat.CompatibilityConfig;
import dev.sornoski.scccompat.SawdustPolicy;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(targets = "de.scc.machinery.recipe.Proc", remap = false)
public abstract class ProcMixin {
    @Shadow @Final private ItemStack extra;
    @Shadow @Final private MachineKind kind;

    private boolean scccompat$suppress() {
        return !extra.isEmpty() && SawdustPolicy.suppress(CompatibilityConfig.sawdustEnabled(),
                kind.id(), BuiltInRegistries.ITEM.getKey(extra.getItem()).toString());
    }

    @Inject(method = "extra()Lnet/minecraft/world/item/ItemStack;", at = @At("HEAD"), cancellable = true, require = 1)
    private void scccompat$extra(CallbackInfoReturnable<ItemStack> callback) {
        if (scccompat$suppress()) callback.setReturnValue(ItemStack.EMPTY);
    }

    @Inject(method = "extraIsChance()Z", at = @At("HEAD"), cancellable = true, require = 1)
    private void scccompat$chance(CallbackInfoReturnable<Boolean> callback) {
        if (scccompat$suppress()) callback.setReturnValue(false);
    }
}
