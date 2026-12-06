package net.minecraft.server.level;
import java.util.ArrayList;
import java.util.List;
public class ServerLevel {
    public final List<ServerPlayer> players = new ArrayList<>();
    public List<ServerPlayer> players() { return players; }
}
