# AscensionWorlds

Abandoned Laboratories, expeditions and their world generation, for Cobblemon servers on Minecraft 1.21.1 (Fabric). It plugs into [AscensionLib](https://github.com/SnobblemonRegions/AscensionLib), which it needs on the same server. Server-side only.

## Building

The build compiles against AscensionLib from a `maven` folder beside this checkout. Clone both next to each other, then:

```
cd AscensionLib
gradlew publishLibrary        # again after every change to AscensionLib
cd ../AscensionWorlds
gradlew build                 # tests and the jar, build/libs/AscensionWorlds-<version>.jar
gradlew runServer             # a development server with AscensionLib and this mod
```

`gradle.properties` says which AscensionLib version it uses. JDK 21 is needed.

## Where things are

The structures, pools, loot and marker tables under `src/main/resources/data` are written by the scripts in `tools/` (Python 3 with NumPy). Change the script and run it, never the output. World data keeps
the `ascensionlib` namespace, so existing worlds and saved structures stay valid.

- [`docs/LABORATORY-DESIGN.md`](docs/LABORATORY-DESIGN.md): the three laboratories
- [`docs/EXPEDITIONS-DESIGN.md`](docs/EXPEDITIONS-DESIGN.md): the expeditions

What players and server owners notice is in AscensionLib's changelog. Player data, the wallet, the rules and the item art belong to AscensionLib; this mod reaches it through `com.ascensionlib.feature` and never
names a class of the other feature mods.

MIT, see [`LICENSE`](LICENSE).
