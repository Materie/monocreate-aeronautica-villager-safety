package local.monocreate.villagersafety;

import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.npc.Villager;
import net.neoforged.bus.api.EventPriority;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.entity.living.LivingIncomingDamageEvent;

/** Independently authored, AI-assisted 2026-11-28. See LICENSE and PROVENANCE.md. */
@Mod(VillagerSafety.MOD_ID)
public final class VillagerSafety {
    public static final String MOD_ID = "monocreate_villager_safety";
    public static final double PLAYER_RADIUS = 128.0;
    private static final double PLAYER_RADIUS_SQUARED = PLAYER_RADIUS * PLAYER_RADIUS;

    public VillagerSafety() {
        NeoForge.EVENT_BUS.addListener(EventPriority.LOWEST, VillagerSafety::onDamage);
    }

    static void onDamage(LivingIncomingDamageEvent event) {
        if (!(event.getEntity() instanceof Villager villager)
                || !(villager.level() instanceof ServerLevel level)) return;
        // No residency, structure, chunk, ticket, disk or persistent-state lookup.
        // Recompute on damage so arrival/departure has no cached grace period.
        for (var player : level.players()) {
            if (player.isAlive() && !player.isSpectator()
                    && player.distanceToSqr(villager) <= PLAYER_RADIUS_SQUARED) return;
        }
        // Never un-cancel another mod's decision, and do not filter damage sources.
        event.setCanceled(true);
    }
}
