package local.monocreate.villagersafety;

import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.npc.Villager;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.entity.living.LivingIncomingDamageEvent;

/** Executes the actual production handler with local API-shape doubles. */
public final class VillagerSafetyTest {
    private static int checks;
    private static void check(boolean condition, String label) {
        checks++;
        if (!condition) throw new AssertionError(label);
    }
    private static boolean canceled(LivingEntity entity) {
        var event = new LivingIncomingDamageEvent(entity);
        NeoForge.EVENT_BUS.listener.accept(event);
        return event.isCanceled();
    }
    public static void main(String[] args) {
        new VillagerSafety();
        check(NeoForge.EVENT_BUS.listener != null, "registration");
        var level = new ServerLevel();
        var villager = new Villager();
        villager.level=level;
        check(canceled(villager), "no players / imported villager without residency");
        var player = new ServerPlayer();
        level.players.add(player);
        check(!canceled(villager), "player at same position");
        player.x=128;
        check(!canceled(villager), "inclusive positive boundary");
        player.x=128.0001;
        check(canceled(villager), "just outside");
        player.x=-128;
        check(!canceled(villager), "inclusive negative boundary");
        player.x=0; player.y=129;
        check(canceled(villager), "vertical separation");
        player.y=100; player.x=100;
        check(canceled(villager), "sphere not cube");
        player.y=0; player.x=0; player.spectator=true;
        check(canceled(villager), "spectator ignored");
        player.spectator=false; player.alive=false;
        check(canceled(villager), "dead player ignored");
        player.alive=true;
        check(!canceled(villager), "revived/creative eligible without mode filter");
        level.players.clear();
        var otherDimension = new ServerLevel();
        otherDimension.players.add(player);
        check(canceled(villager), "other dimension does not disable protection");
        level.players.add(player);
        check(!canceled(villager), "arrival immediate");
        level.players.clear();
        check(canceled(villager), "departure immediate");
        var outside = new ServerPlayer(); outside.x=500;
        level.players.add(outside); level.players.add(player);
        check(!canceled(villager), "later qualifying player found");
        var preCanceled = new LivingIncomingDamageEvent(villager);
        preCanceled.setCanceled(true);
        NeoForge.EVENT_BUS.listener.accept(preCanceled);
        check(preCanceled.isCanceled(), "never uncancel");
        var nonVillager = new LivingEntity(); nonVillager.level=level;
        level.players.clear();
        check(!canceled(nonVillager), "unrelated NPC/mob not protected");
        var clientVillager = new Villager(); clientVillager.level=new Object();
        check(!canceled(clientVillager), "client untouched");
        class ImportedVillager extends Villager {}
        var imported = new ImportedVillager(); imported.level=level;
        check(canceled(imported), "villager subclass without saved state");
        // No source filtering exists: every incoming-damage event follows the same rule.
        check(canceled(villager), "repeated damage without nearby players");
        System.out.println("PASS " + checks + " handler checks (API-shape doubles; not game runtime)");
    }
}
