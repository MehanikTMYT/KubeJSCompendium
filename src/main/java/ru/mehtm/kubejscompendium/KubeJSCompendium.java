package ru.mehtm.kubejscompendium;

import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;

// port-26.1.2: контейнер агрегата. ОДИН контейнер на jar — kubejs читает kubejs.plugins.txt на КАЖДЫЙ
// контейнер файла (KubeJS.<init>: ModList.get().getMods() → файл), поэтому при4 [[mods]] плагины
// загружались4× и падали «Wrapper for class ChemicalStack already exists». Аддоны инициализируются
// вручную на нашем bus: KubeJSMekanism — пустой конектор (функция через плагин), LootJS/MoreJS —
// ровно то, что их @Mod-конструкторы делали бы сами (addListener + DeferredRegister.register).
@Mod(KubeJSCompendium.MOD_ID)
public class KubeJSCompendium {
    public static final String MOD_ID = "kubejs_compendium";

    public KubeJSCompendium(IEventBus modEventBus) {
        new dev.latvian.mods.kubejs.mekanism.KubeJSMekanism();
        new com.almostreliable.lootjs.LootJS(modEventBus);
        new com.almostreliable.morejs.MoreJS(modEventBus);
    }
}
