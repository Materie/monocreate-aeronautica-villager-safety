package net.neoforged.neoforge.event.entity.living;
import net.minecraft.world.entity.LivingEntity;
public class LivingIncomingDamageEvent {
    private final LivingEntity entity;
    private boolean canceled;
    public LivingIncomingDamageEvent(LivingEntity entity) { this.entity=entity; }
    public LivingEntity getEntity() { return entity; }
    public void setCanceled(boolean value) { canceled=value; }
    public boolean isCanceled() { return canceled; }
}
