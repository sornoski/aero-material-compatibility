package dev.sornoski.scccompat;

import com.mojang.serialization.MapCodec;
import net.neoforged.neoforge.common.conditions.ICondition;

public record SawdustEnabledCondition() implements ICondition {
    public static final MapCodec<SawdustEnabledCondition> CODEC = MapCodec.unit(new SawdustEnabledCondition());

    @Override public boolean test(IContext context) { return CompatibilityConfig.sawdustEnabled(); }
    @Override public MapCodec<? extends ICondition> codec() { return CODEC; }
}
