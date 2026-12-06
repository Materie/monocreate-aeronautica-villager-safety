package net.neoforged.neoforge.common;
import java.util.function.Consumer;
import net.neoforged.bus.api.EventPriority;
import net.neoforged.neoforge.event.entity.living.LivingIncomingDamageEvent;
public final class NeoForge {
    public static final Bus EVENT_BUS = new Bus();
    public static final class Bus {
        public Consumer<LivingIncomingDamageEvent> listener;
        public void addListener(EventPriority priority, Consumer<LivingIncomingDamageEvent> listener) {
            this.listener=listener;
        }
    }
}
