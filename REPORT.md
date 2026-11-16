# KubeJS Compendium

Jar: `/root/home/forks/kubejs-addons/KubeJSCompendium/build/libs/kubejs-compendium-0.1.0-26.1.2-neoforge.jar`
SHA256: `6f6bbe916284f1146cfdd1ca3f6713b490111dfa33de7eae3e558f1cc23208cd`

Build only; no games/runServer/runClient/smoke, commits or pushes. Existing trees read-only.

## Inputs
- `/root/home/forks/kubejs-addons/KubeJSMekanism/build/libs/kubejs-mekanism-neoforge-2101.1.7-26.1.2-local.1794416968.jar`
  - mtime UTC: 2026-11-11T17:09:34.884547+00:00; SHA256: `e5f7de5b0345edb298b35d4074a4bf35d174ca5fb047addb06a8bfd8fe3af50c`
- `/root/home/forks/kubejs-addons/LootJS-ref/build/libs/lootjs-neoforge-26.1.2-4.0.0.jar`
  - mtime UTC: 2026-11-11T10:17:57.184542+00:00; SHA256: `84fcef7bd402ccbfe8930516b74f63a4641d376741d133d9a2bb45e1ecca7d26`
- `/root/home/forks/kubejs-addons/MoreJS/build/libs/morejs-neoforge-26.1.2-0.16.0.jar`
  - mtime UTC: 2026-11-11T11:38:39.193546+00:00; SHA256: `db100750602dad5384617b3fd091d8b47a02e0fa64e1a8867ad7a6f36b96cb97`

## Metadata (complete final TOML)
```toml
modLoader="javafml"
loaderVersion="[4,)"
license="MIT; bundled kubejs_mekanism: MIT; lootjs and morejs: LGPL-3.0"

[[mods]]
modId="kubejs_compendium"
version="0.1.0-26.1.2"
displayName="KubeJS Compendium"
authors="mehtm"
description="Flat aggregation of KubeJS Mekanism, LootJS and MoreJS. Aggregate: MIT (mehtm); bundled addons retain their licenses; see LICENSE-*."

[[dependencies.kubejs_compendium]]
modId="neoforge"
type="required"
versionRange="[26.1.2.126,26.1.3)"
ordering="NONE"
side="BOTH"

[[dependencies.kubejs_compendium]]
modId="minecraft"
type="required"
versionRange="[26.1.2,26.1.3)"
ordering="NONE"
side="BOTH"

[[mods]]
modId = "kubejs_mekanism"
version = "2101.1.7-26.1.2-local.1794416968"
displayName = "KubeJS Mekanism"
authors = "latvian.dev"
description = '''
KubeJS Mekanism integration
'''
logoFile = "kubejs_mekanism_logo.png"
modUrl = "https://kubejs.com"
displayURL = "https://kubejs.com"

[[dependencies.kubejs_mekanism]]
modId = "neoforge"
type = "required"
versionRange = "[26.1.2.126,26.1.3)"
ordering = "NONE"
side = "BOTH"

[[dependencies.kubejs_mekanism]]
modId = "minecraft"
type = "required"
versionRange = "[26.1.2,26.1.3)"
ordering = "NONE"
side = "BOTH"

[[dependencies.kubejs_mekanism]]
modId = "kubejs"
type = "required"
versionRange = "[26.1.2-8.0.7,)"
ordering = "AFTER"
side = "BOTH"

[[dependencies.kubejs_mekanism]]
modId = "mekanism"
type = "required"
# port-26.1.2: maven-координата (26.1.2-10.8.0.homebaked) ≠ внутренней версии в mods.toml mekanism (10.8.0) — range по фактической
versionRange = "[10.8.0,)"
ordering = "AFTER"
side = "BOTH"

[[mods]]
modId = "lootjs"
version = "26.1.2-4.0.0"
displayName = "LootJS"
authors = "AlmostReliable"
description = '''Modify loot through KubeJS.'''

[[dependencies.lootjs]]
modId = "neoforge"
type = "required"
versionRange = "[26.1.2.126,26.1.3)"
ordering = "NONE"
side = "BOTH"

[[dependencies.lootjs]]
modId = "minecraft"
type = "required"
versionRange = "[26.1.2,26.1.3)"
ordering = "NONE"
side = "BOTH"

[[dependencies.lootjs]]
modId = "kubejs"
type = "required"
versionRange = "[26.1.2-8.0.7,)"
ordering = "NONE"
side = "BOTH"

[[mixins]]
config = "lootjs.mixins.json"

[[accessTransformers]]
file="META-INF/lootjs_at.cfg"

[[mods]]
modId = "morejs"
version = "26.1.2-0.16.0"
displayName = "MoreJS"
authors = "AlmostReliable"
description = '''More KubeJS stuff.'''

[[dependencies.morejs]]
modId = "neoforge"
type = "required"
versionRange = "[26.1.2.126,26.1.3)"
ordering = "NONE"
side = "BOTH"

[[dependencies.morejs]]
modId = "minecraft"
type = "required"
versionRange = "[26.1.2,26.1.3)"
ordering = "NONE"
side = "BOTH"

[[dependencies.morejs]]
modId = "kubejs"
type = "required"
versionRange = "[26.1.2-8.0.7,)"
ordering = "NONE"
side = "BOTH"

[[mixins]]
config = "morejs.mixins.json"

[[accessTransformers]]
file="META-INF/morejs_at.cfg"

```

## Entrypoints (javap verified in source and final jars)
- `kubejs_mekanism` → `dev.latvian.mods.kubejs.mekanism.KubeJSMekanism` → `dev/latvian/mods/kubejs/mekanism/KubeJSMekanism.class`
- `lootjs` → `com.almostreliable.lootjs.LootJS` → `com/almostreliable/lootjs/LootJS.class`
- `morejs` → `com.almostreliable.morejs.MoreJS` → `com/almostreliable/morejs/MoreJS.class`

Aggregate has no invented entrypoint; original @Mod classes remain, as in the EMI jarModules pattern.

## Registrations
```
dev.latvian.mods.kubejs.mekanism.MekanismKubeJSPlugin mekanism
com.almostreliable.lootjs.kube.LootJSPlugin
com.almostreliable.morejs.Plugin
```
All source Java service registrations: absent. Merge task also supports META-INF/services/**. KJM classfilter retained.

## Licenses and adaptations
Aggregate build MIT, author mehtm, copied aggregate license from EMI Compendium. KJM MIT; LootJS and MoreJS LGPL-3.0, full original license texts bundled as LICENSE-<modId>. Original jar files contain no license texts; copied read-only from each source tree.
LootJS optional KubeJS changed to required and minimum raised from 8.0.4 to 8.0.7 as requested. All four mod entries restrict NeoForge to [26.1.2.126,26.1.3) and Minecraft to [26.1.2,26.1.3): the upper bound is exclusive, limiting support to 26.1.2. KubeJS [26.1.2-8.0.7,) and Mekanism [10.8.0,) were not changed by this range correction. Source-wide issue tracker URLs remain recorded in inputs.json (one file-level field cannot represent three trackers).
AT collisions renamed per modId and declared explicitly. Three kubejs.plugins.txt files merged in source order. No duplicate classes or other resource collisions (see input-collisions.json).
Mixin compatibilityLevel JAVA_21 preserved byte-for-byte from the built Java25 addons; no runtime compatibility claims.
Gradle reports native-access warnings from its native library; no build failure. Runtime is untested by explicit instruction.

## Build tail
```
> Task :jar
> Task :assemble
> Task :compileTestJava NO-SOURCE
> Task :processTestResources NO-SOURCE
> Task :testClasses UP-TO-DATE
> Task :test NO-SOURCE
> Task :check UP-TO-DATE
> Task :build

[Incubating] Problems report is available at: file:///root/home/forks/kubejs-addons/KubeJSCompendium/build/reports/problems/problems-report.html

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.4.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD SUCCESSFUL in 29s
4 actionable tasks: 2 executed, 2 up-to-date
Consider enabling configuration cache to speed up this build: https://docs.gradle.org/9.4.0/userguide/configuration_cache_enabling.html
```

## Verification
280 original classes and 47 resources byte-identical; all mixin classes present; three @Mod annotations checked in final jar.
```sh
cd /root/home/forks/kubejs-addons/KubeJSCompendium
./gradlew build > build.log 2>&1
python3 verify.py > verification.log 2>&1
unzip -l build/libs/kubejs-compendium-0.1.0-26.1.2-neoforge.jar
```

## Short unzip listing
```
     1068  1980-02-01 00:00   LICENSE-kubejs_mekanism
     7651  1980-02-01 00:00   LICENSE-lootjs
     7652  1980-02-01 00:00   LICENSE-morejs
     2888  1980-02-01 00:00   META-INF/neoforge.mods.toml
      140  1980-02-01 00:00   kubejs.plugins.txt
     1045  1980-02-01 00:00   LICENSE
      502  1980-02-01 00:00   dev/latvian/mods/kubejs/mekanism/KubeJSMekanism.class
    15740  1980-02-01 00:00   kubejs_mekanism_logo.png
     5265  1980-02-01 00:00   META-INF/lootjs_at.cfg
     4106  1980-02-01 00:00   com/almostreliable/lootjs/LootJS.class
      698  1980-02-01 00:00   lootjs.mixins.json
      319  1980-02-01 00:00   META-INF/morejs_at.cfg
     1038  1980-02-01 00:00   com/almostreliable/morejs/MoreJS.class
      772  1980-02-01 00:00   morejs.mixins.json
```
Full listing: jar-listing.txt; verification stdout: verification.log; source javap evidence: entrypoints.javap.txt.
