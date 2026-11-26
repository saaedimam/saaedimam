<!-- SYSTEMS ATLAS | GitHub-native portfolio -->

<div align="center">

# Saaed Imam

### I build systems that make other systems work.

**AI infrastructure · Software systems · Device engineering · Applied research**

A portfolio across the stack: from agent execution and memory to retail operations, device interfaces, and decision systems.

<br/>

<a href="#the-atlas">THE ATLAS</a> &nbsp;·&nbsp;
<a href="#public-work">PUBLIC WORK</a> &nbsp;·&nbsp;
<a href="#systems-lab">SYSTEMS LAB</a> &nbsp;·&nbsp;
<a href="#research-frontier">RESEARCH FRONTIER</a>

<br/><br/>

<img src="assets/systems-atlas.svg" alt="Systems Atlas: intelligence and memory feed orchestration, applications, and device interfaces, supported by operational foundations. This map describes related engineering disciplines, not a claim that every component is a released product." width="100%" />

</div>

---

## The atlas

I’m interested in the boundaries where complexity accumulates: where a model meets a tool, where software meets a physical device, where a transaction meets a ledger, and where an operational workflow meets unreliable infrastructure.

My work follows those boundaries across five connected layers.

| Layer | The engineering question | Examples |
|---|---|---|
| **01 — Intelligence** | How does a system retain context, reason, and make a decision? | Agent memory, retrieval, forecasting |
| **02 — Orchestration** | How does intent become a bounded, verifiable action? | MCP, tool routing, authorization, execution control |
| **03 — Applications** | How does software represent real work and state? | POS, inventory, workflow systems |
| **04 — Interfaces** | How does software interact with devices and environments? | macOS tools, Android / BRAVIA, browser automation |
| **05 — Operations** | How does the whole thing remain safe and useful in production? | Reconciliation, observability, reliability, recovery |

The layers are connected, not isolated specialties. A reliable product depends on all of them.

## Public work

These repositories are publicly inspectable. Descriptions are grounded in their current repository documentation.

### [LuckyStorePOS ↗](https://github.com/saaedimam/luckystorePOS)

**Retail operations, expressed as software.**

An open-source point-of-sale system for retail shops in Bangladesh, designed around offline use, bilingual workflows, barcode and label printing, payment flows, and inventory operations.

- **Mobile POS:** Flutter, Drift / SQLite, background synchronization.
- **Web administration:** React, TypeScript, Vite.
- **Data and services:** Supabase and PostgreSQL.
- **Focus:** counter operations and inventory that remain useful when connectivity is unreliable.

<sub>PUBLIC REPOSITORY · APACHE-2.0</sub>

### [BraviaHUD ↗](https://github.com/saaedimam/BraviaHud)

**A device interface beyond the screen.**

A macOS menu-bar utility for Sony BRAVIA Android TVs, bringing remote control and device workflows into a desktop interface.

- Remote control through ADB and Sony IRCC.
- TV-to-Mac screen mirroring through scrcpy.
- Mac-to-TV video workflow using FFmpeg HLS.
- File transfer, keyboard passthrough, and clipboard support.

<sub>PUBLIC REPOSITORY · MIT</sub>

### [FPL Skill ↗](https://github.com/saaedimam/fpl-skill)

**Decision support under uncertainty.**

A read-oriented Fantasy Premier League toolkit for probabilistic forecasting, transfer analysis, squad optimization, and decision calibration.

- Player-point distributions and expected-value analysis.
- Constraint-based squad optimization using MILP / CBC.
- Historical replay and forecast-calibration workflows.
- Account writes are deliberately refused before transmission.

<sub>PUBLIC REPOSITORY · MIT · PROJECT README IDENTIFIES VERSION 2.1.0-RC1</sub>

## Systems lab

Work on infrastructure, tools, and reusable engineering patterns. Some systems are internal or documented in the private workspace; this section describes their purpose without exposing implementation secrets.

### Agent systems and execution infrastructure

**NEXUS PRIME / APEX**  
A private operating and execution architecture centered on durable context, explicit scope, bounded capabilities, evidence, verification, and recovery. This is a working architecture and documented protocol—not a claim of a fully autonomous production platform.

**OmniRoute**  
An MCP gateway and model-routing environment. The Notion Brain records a deployed 3.8.52 runtime and a verified defensive authorization patch as of 15 November 2026. That is a deployment snapshot, not a perpetual uptime guarantee.

**NEXUS PROOF**  
A prototype for portable action authorization at the execution boundary. The project documentation describes an MVP with signed action passports and an evidence chain; real production trust-provider integrations remain separate gates.

**Jervis**  
A local-first runtime and context operating-system project for AI agents. The repository is private, so this is a portfolio-level description rather than a public code link.

### Developer tooling and workflow systems

**Browser automation and harness experiments**  
Research and integration work around controlled browser sessions, typed browser interactions, and reliable web automation.

**Notion Workers / MCP services**  
Tools for structured workspace access, persistent context, and repeatable knowledge workflows.

## Research frontier

These are ventures, architecture studies, or exploratory prototypes—not assertions of launched products.

| Workstream | Focus | Stage described in source material |
|---|---|---|
| **IORI AI Pocket Lab** | Local-first mobile AI, Android control plane, rootless Linux, and modular hardware interfaces | Blueprint / proposed phases |
| **PAKKA** | Programmable transaction trust, escrow workflows, evidence, disputes, ledger, and settlement orchestration | Discovery / regulatory validation |
| **StitchOS** | Software and IoT concepts for garment-factory operations | Product concept / architecture |
| **TextileTrack** | Traceability and tracking for textile workflows | Product concept |
| **Procurement intelligence** | Tender research, structured data, and decision support | Research / tooling |
| **Renewable energy** | Eco-solar project exploration and system planning | Research |

## Engineering practice

I prefer engineering that can explain itself.

| Concern | Default approach |
|---|---|
| **Correctness** | Explicit contracts, typed boundaries, deterministic state transitions |
| **Security** | Least privilege, fail-closed behavior, scoped capabilities |
| **Data** | Schema-first design, PostgreSQL, SQLite, auditable changes |
| **Reliability** | Idempotency, bounded retries, observable failures, recovery plans |
| **Delivery** | Small changes, reproducible checks, verification against observed state |

### Tools by domain

**Application engineering**  
TypeScript · Python · Dart · Swift · React · Next.js · Flutter · FastAPI

**Data and infrastructure**  
PostgreSQL · Supabase · SQLite · Docker · GitHub Actions

**Agent and integration systems**  
MCP · retrieval · browser automation · API integration · workflow orchestration

**Device and systems work**  
macOS · Android · ADB · scrcpy · Linux · local inference experiments

---

<div align="center">

**Build with intent. Connect the layers. Verify the result.**

[GitHub](https://github.com/saaedimam)

<sub>SYSTEMS ATLAS · A living map of public work, private engineering, and open research.</sub>

</div>
