package net.minecraft.server.level;
import net.minecraft.world.entity.LivingEntity;
public class ServerPlayer extends LivingEntity {
    public boolean alive = true, spectator;
    public boolean isAlive() { return alive; }
    public boolean isSpectator() { return spectator; }
    public double distanceToSqr(LivingEntity entity) {
        double dx=x-entity.x, dy=y-entity.y, dz=z-entity.z;
        return dx*dx+dy*dy+dz*dz;
    }
}
