<!-- SYSTEMS ATLAS / The Cartographer's Field Manual -->

<div align="center">

# Saaed Imam

### Systems engineering · AI infrastructure · Product engineering

I build software that connects intelligent workflows, applications, and devices—then verify that it behaves as intended.

<img src="assets/profile-header.png" width="100%" alt="Cinematic Straw Hat Jolly Roger at sunset over the sea." />

**AI systems / Product engineering / Automation / Device integration / Decision systems**

</div>

---

## Systems atlas

The work spans four connected layers: intelligence and orchestration, application software, device interfaces, and operational foundations. The common thread is making systems useful, bounded, and verifiable.

<img src="assets/systems-atlas.svg" width="100%" alt="Systems topology: intelligence and memory feed orchestration and verification, then applications and device interfaces, supported by reliability, data integrity, security, and observability." />

## Featured build

### BRAVIA NEXUS PRIME — Android TV launcher concept

A nautical One Piece-inspired direction for a custom Sony BRAVIA home screen: focused app access, D-pad navigation, and device-control entry points.

<img src="assets/DCA33BAE-37BB-40AB-98E4-9E89AA62F0A0.png" width="100%" alt="BRAVIA NEXUS PRIME launcher concept artwork featuring the Straw Hat Jolly Roger, sunset ocean, app tiles, navigation rail, and utility strip. Concept art, not a television screenshot." />

**Implementation status**
- Native Android TV launcher structure using Leanback; HOME intent is present in the manifest.
- Custom Canvas UI with BRAVIA / NEXUS PRIME / ANIME EDITION identity, navigation header, left rail, and featured area.
- Seven app positions: Netflix, YouTube, Disney+, Crunchyroll, Prime Video, VLC, and Spotify. PackageManager checks availability before launch.
- D-pad focus transitions are implemented in source.
- Bottom utility strip for Inputs, Network, Display, and Power/Sleep.

**Verification boundary**
- Local debug build and lint completed; one existing vector-raster warning.
- Unit tests are not defined; the test task reported NO-SOURCE.
- Physical remote navigation, overscan/clipping, and final visual comparison remain unverified.
- The installed TV APK was not byte-identical to the latest local build in the saved comparison. This is not presented as release-ready.

Related: [BraviaHUD](https://github.com/saaedimam/BraviaHud) — macOS BRAVIA control and integration tools.

## Selected public builds

| Project | What it does |
|---|---|
| [LuckyStorePOS](https://github.com/saaedimam/luckystorePOS) | POS and inventory: Flutter, SQLite/Drift, background sync, React/TypeScript administration, and Supabase/PostgreSQL services. |
| [BraviaHUD](https://github.com/saaedimam/BraviaHud) | macOS menu-bar utility for Sony BRAVIA Android TVs: ADB and IRCC control, screen mirroring, file transfer, keyboard passthrough, and clipboard workflows. |
| [FPL Skill](https://github.com/saaedimam/fpl-skill) | Read-oriented Python toolkit for FPL analysis, player-point distributions, constrained squad optimization, historical replay, and calibration. Account writes fail closed before transmission. |

## Private engineering systems

- **NEXUS PRIME / APEX** — Private operating and execution architecture for durable context, bounded capabilities, approvals, evidence, verification, and recovery.
- **OmniRoute** — MCP gateway and model-routing environment.
- **NEXUS PROOF** — MVP prototype for signed action authorization and evidence at the execution boundary; production trust integrations remain separate work.

## Research and product concepts

| Area | Focus | Stage |
|---|---|---|
| **IORI AI Pocket Lab** | Local-first mobile AI, Android control plane, rootless Linux, modular hardware | Blueprint / proposed phases |
| **PAKKA** | Transaction trust, escrow workflows, evidence, disputes, settlement architecture | Discovery / regulatory validation |
| **StitchOS / TextileTrack** | Garment-factory software, IoT workflows, textile traceability | Product concepts |
| **Procurement intelligence** | Spend categorization, supplier analysis, tender research | Research / tooling |

## Engineering practice

**Understand → Model → Build → Integrate → Verify → Improve**

<img src="assets/engineering-loop-v2.svg" width="100%" alt="Six-stage engineering loop: understand, model, build, integrate, verify, improve." />

**Working stack**

TypeScript · Python · Dart · Swift · SQL · React · Next.js · Flutter · FastAPI · PostgreSQL · Supabase · SQLite · Docker · MCP · ADB · scrcpy · Linux

## Design system

The portfolio uses **Systems Atlas**: editorial cartography, warm paper, deep-ocean surfaces, and a restrained copper signal. The BRAVIA launcher has a separate cinematic theme—midnight navy, sunset gold/amber focus, cyan edge light, and a 16:9 TV-first layout.

See [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md) for tokens, reference mapping, layout and focus rules, motion guidance, accessibility criteria, asset governance, and validation.

---

<div align="center">

**Find the route. Build the system. Verify the voyage.**

[GitHub profile](https://github.com/saaedimam)

<sub>PUBLIC BUILDS · PRIVATE ENGINEERING · RESEARCH — STAGES KEPT DISTINCT</sub>

</div>
