<!-- SYSTEMS ATLAS / The Cartographer's Field Manual -->

<div align="center">

# Saaed Imam

### Systems engineering · AI infrastructure · Product engineering

I build software that connects intelligent workflows, applications, and devices.

<img src="assets/grand-line-atlas.svg" width="100%" alt="Original Grand Line-inspired nautical illustration: a ship follows a charted route across a deep ocean toward a compass. The banner reads Chart a course. Build the vessel." />

**AI systems / Product engineering / Automation / Device integration / Decision systems**

</div>

---

## What the work connects

The work crosses four connected layers: intelligence and orchestration, application software, device interfaces, and operational foundations. The common thread is making systems useful, bounded, and verifiable.

<img src="assets/systems-atlas.svg" width="100%" alt="Systems topology diagram showing intelligence and memory feeding orchestration and verification, then applications and device interfaces, supported by reliability, data integrity, security, and observability." />

## Capability map

<img src="assets/capability-atlas-v2.svg" width="100%" alt="Six capability areas: AI and agent systems, product engineering, automation and workflows, device integration, data and optimization, and security and reliability. Each area is labelled with its actual public or private evidence stage." />

## Featured build — BRAVIA NEXUS PRIME

**One Piece-inspired ANIME EDITION / Android TV launcher**

An original nautical direction for a custom Sony BRAVIA home-screen concept: focused app access, D-pad navigation, and device-control entry points.

<img src="assets/bravia-grand-line-concept.svg" width="100%" alt="BRAVIA NEXUS PRIME anime edition launcher concept art, with nautical hero artwork, a D-pad navigation rail, seven app positions and a lower Inputs, Network, Display and Power strip. This is concept artwork, not a television screenshot." />

**Current debug implementation**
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

Related public work: [BraviaHUD — macOS BRAVIA control and integration tools](https://github.com/saaedimam/BraviaHud).

## Selected public builds

### [LuckyStorePOS](https://github.com/saaedimam/luckystorePOS)

Point-of-sale and inventory software with a Flutter mobile app, local SQLite/Drift storage, background sync, React/TypeScript web administration, and Supabase/PostgreSQL services.

### [BraviaHUD](https://github.com/saaedimam/BraviaHud)

A macOS menu-bar utility for Sony BRAVIA Android TVs: ADB and IRCC remote control, screen mirroring, file transfer, keyboard passthrough, and clipboard workflows.

### [FPL Skill](https://github.com/saaedimam/fpl-skill)

A read-oriented Python toolkit for FPL analysis, player-point probability distributions, constrained squad optimization, historical replay, and calibration. Account writes fail closed before transmission.

## Private engineering systems

**NEXUS PRIME / APEX** — Private operating and execution architecture for durable context, bounded capabilities, approvals, evidence, verification, and recovery.

**OmniRoute** — MCP gateway and model-routing environment.

**NEXUS PROOF** — MVP prototype for signed action authorization and evidence at the execution boundary; production trust integrations remain separate work.

## Research and product concepts

| Area | Focus | Stage |
|---|---|---|
| **IORI AI Pocket Lab** | Local-first mobile AI, Android control plane, rootless Linux, modular hardware | Blueprint / proposed phases |
| **PAKKA** | Transaction trust, escrow workflows, evidence, disputes, settlement architecture | Discovery / regulatory validation |
| **StitchOS / TextileTrack** | Garment-factory software, IoT workflows, textile traceability | Product concepts |
| **Procurement intelligence** | Spend categorization, supplier analysis, tender research | Research / tooling |

## Engineering practice

Understand the problem → model boundaries and data → build small components → integrate → verify → improve.

<img src="assets/engineering-loop-v2.svg" width="100%" alt="Six-stage engineering loop: understand, model, build, integrate, verify, improve. Each stage is explicitly labelled." />

**Working stack**

TypeScript · Python · Dart · Swift · SQL · React · Next.js · Flutter · FastAPI · PostgreSQL · Supabase · SQLite · Docker · MCP · ADB · scrcpy · Linux

## Visual system

The profile uses an editorial cartography language: paper and ocean surfaces, copper signals, measured typography, and original nautical linework.

<img src="assets/visual-system-board.svg" width="100%" alt="Systems Atlas visual system specimen showing its paper and ocean palette, copper accent, editorial typography, twelve-column layout, and spacing scale." />

The full visual rules, tokens, component patterns, motion limits, asset policy, and validation checklist live in [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md).

---

<div align="center">

**Find the route. Build the system. Verify the voyage.**

[GitHub profile](https://github.com/saaedimam)

<sub>PUBLIC BUILDS · PRIVATE ENGINEERING · RESEARCH — STAGES KEPT DISTINCT</sub>

</div>
