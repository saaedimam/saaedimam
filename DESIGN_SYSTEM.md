---
name: Systems Atlas
description: Editorial cartography for software, intelligent systems, and device engineering.
colors:
  ocean-950: "#0B1C26"
  ocean-900: "#122B38"
  ocean-800: "#1C3D4A"
  paper-50: "#F6F3EA"
  paper-100: "#EEEADF"
  surface: "#FFFCF5"
  ink: "#172920"
  muted: "#596B64"
  line: "#C8CEC3"
  copper: "#B9754B"
  copper-deep: "#965A38"
  sea-glass: "#315D49"
  gold: "#E7B96D"
typography:
  display:
    fontFamily: "Instrument Serif, Iowan Old Style, Palatino Linotype, serif"
    fontSize: "clamp(2.5rem, 6vw, 4.5rem)"
    fontWeight: 400
    lineHeight: 0.98
    letterSpacing: "-0.035em"
  body:
    fontFamily: "Geist, Avenir Next, Segoe UI, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "Geist Mono, SFMono-Regular, Consolas, monospace"
    fontSize: "0.7rem"
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: "0.12em"
rounded:
  micro: "3px"
  small: "6px"
  medium: "10px"
  large: "16px"
  plate: "20px"
spacing:
  1: "4px"
  2: "8px"
  3: "12px"
  4: "16px"
  6: "24px"
  8: "32px"
  12: "48px"
  16: "64px"
  24: "96px"
components:
  link:
    textColor: "{colors.copper-deep}"
  panel:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.large}"
    padding: "24px"
  dark-plate:
    backgroundColor: "{colors.ocean-950}"
    textColor: "{colors.paper-50}"
    rounded: "{rounded.plate}"
    padding: "32px"
---

# Design System: Systems Atlas

> **Status:** Active visual direction for the public GitHub profile repository.  
> **Scope:** Profile README, its local SVG illustrations, project plates, and companion documentation.  
> **Intent:** A coherent visual identity for an engineer whose work connects software, intelligent systems, automation, and physical devices.

## Overview

**Creative North Star: The Cartographer’s Field Manual.**

Systems Atlas treats engineering as navigation through constraints. The visual language combines the precision of a technical field manual with the warmth of an expedition journal: measured rules, generous paper, deep ocean panels, fine cartographic marks, deliberate typography, and a single copper signal.

The profile is an **Experience + Read** surface. The work and its artifacts lead; the documentation should be easy to scan and credible. It is not a SaaS landing page, a badge wall, or a dashboard. Layout should feel editorial and composed rather than assembled from repeated cards.

The nautical language is original visual metaphor. The BRAVIA NEXUS PRIME feature may use One Piece-inspired voyage cues, but no official franchise logos, character likenesses, copied manga panels, or protected artwork. The illustration must remain clearly identified as original concept artwork.

**Key characteristics**
- Editorial cartography; paper-and-ink foundations.
- Deep ocean surfaces used as deliberate focal plates, not as the whole page.
- Copper is the single primary accent; gold and sea-glass are semantic signals.
- Serif display typography, humanist sans body text, and restrained mono metadata.
- Asymmetric composition with disciplined alignment and negative space.
- One motion focal point at most; every other visual is still by default.
- Public, private, concept, and research work are labelled truthfully.

## Colors

### Primary accent

| Token | Hex | Functional role |
|---|---:|---|
| Copper | `#B9754B` | Primary accent for links, selected marks, rules, and key emphasis. Use sparingly. |
| Copper deep | `#965A38` | Text links and small copper labels on light paper where the standard copper is too low-contrast. |

Copper is the only general-purpose accent. It should occupy a small proportion of the composition; scarcity creates hierarchy.

### Core surfaces

| Token | Hex | Functional role |
|---|---:|---|
| Paper 50 | `#F6F3EA` | Main light canvas and field-guide illustrations. |
| Paper 100 | `#EEEADF` | Secondary paper surface, inset panel, or alternate band. |
| Surface | `#FFFCF5` | High-contrast content plate on the paper canvas. |
| Ocean 950 | `#0B1C26` | Deepest dark plate; hero and project artwork background. |
| Ocean 900 | `#122B38` | Main dark panel and illustration midtone. |
| Ocean 800 | `#1C3D4A` | Secondary ocean surface, route field, and depth. |

### Text and semantic signals

| Token | Hex | Functional role |
|---|---:|---|
| Ink | `#172920` | Primary text on light surfaces. |
| Muted | `#596B64` | Secondary body copy and descriptive labels on light surfaces. |
| Line | `#C8CEC3` | Hairline dividers, grid rules, and panel boundaries. |
| Sea glass | `#315D49` | Evidence and verified/public status marker; never decorative accent. |
| Gold | `#E7B96D` | Navigation/wayfinding cue in nautical illustrations and BRAVIA concept art only. |

### Color rules

1. Do not introduce a second general-purpose accent to make a section look different.
2. Gold belongs to navigation and the BRAVIA project plate; it is not a second brand accent.
3. Sea-glass indicates a grounded/public/verified state only. Never imply verification solely through a green dot.
4. Do not use pure black, neon cyan, generic AI-purple gradients, or saturated multi-accent gradients.
5. Maintain WCAG AA contrast for text. For small text, target at least 4.5:1; for large text, at least 3:1. Confirm actual contrast for every new foreground/surface pairing before publication.
6. Avoid low-contrast muted text on dark panels; use the paper tint or a contrast-checked light neutral.

## Typography

**Display:** Instrument Serif, with Iowan Old Style / Palatino Linotype / system serif fallbacks.  
**Body:** Geist, with Avenir Next / Segoe UI / system sans fallbacks.  
**Labels and technical metadata:** Geist Mono, with SFMono-Regular / Consolas / monospace fallbacks.

### Hierarchy

| Role | Size | Weight / leading | Use |
|---|---:|---|---|
| Display | 40–72px fluid | 400 / 0.98 | Hero title and one major editorial statement. |
| H1 | 36–48px | 600 / 1.08 | Document or page title. |
| H2 | 26–32px | 600 / 1.2 | Major content section. |
| H3 | 19–22px | 600 / 1.3 | Project or subsection title. |
| Body | 15–17px | 400 / 1.6–1.7 | Narrative and project descriptions. |
| Small | 13–14px | 400 / 1.5 | Captions and secondary detail. |
| Label | 10–12px | 500 / 1.4 | Uppercase metadata, tracked lightly. |
| Code | 13–14px | 400 / 1.5 | Tokens, file paths, and implementation values. |

### Typography rules

- Keep the display voice editorial, calm, and precise; do not use oversized type as a substitute for hierarchy.
- Body paragraphs should remain readable at roughly 60–75 characters per line where the surface allows it.
- Use all-caps only for short labels, never paragraphs or project descriptions.
- Do not use mono type as decoration. Reserve it for labels, file names, data, and technical values.
- Never rely on font availability for meaning. SVG text must include a sensible fallback stack.
- Avoid Inter, Roboto, Arial, and generic display faces in new premium artwork. Existing assets should be migrated when they are next materially revised; do not rewrite artwork solely to satisfy a font rule if it risks layout regressions.

## Layout

### Spatial model

Use a 12-column editorial grid as the design reference, with a centered content measure of approximately 1,120px on wide screens and 24–32px outer gutters. SVG artwork may use a 1,280px or 1,440px artboard and should scale fluidly to the available Markdown column.

Composition is asymmetric but not chaotic:
- One dominant focal region per visual plate.
- Supporting information aligns to a consistent left edge or shared grid line.
- Use a large feature plate beside or above smaller text regions, not a row of same-sized feature cards.
- Group related facts tightly; place more space before a new section than after its heading.
- Use horizontal rules as cartographic dividers, not as boxes around every paragraph.

### Spacing scale

Base unit: 4px. Preferred steps:

`4, 8, 12, 16, 24, 32, 48, 64, 96px`

Use 8/16/24px for component internals, 32/48px for content group separation, and 64/96px for major chapter changes. Do not invent arbitrary spacing values when a token step works.

### Responsive behavior

| Width | Behavior |
|---|---|
| Under 480px | One-column reading order; artwork remains legible at reduced width; labels and captions stay concise. |
| 480–767px | Single-column content; tables must avoid wide prose cells; do not rely on side-by-side alignment. |
| 768–1,023px | Narrow editorial grid; reduce outer gutters; preserve clear focal hierarchy. |
| 1,024px and above | 12-column composition; maximum content width about 1,120px. |

GitHub README rendering is constrained. Markdown tables, limited HTML, and SVG image embeds do not provide a full CSS layout system. Use semantic headings, images, lists, and simple tables instead of fragile nested HTML. Every illustration must remain understandable when scaled down.

## Elevation & Depth

Depth is atmospheric, not card-heavy. The paper canvas is the ground plane; ocean plates are deliberate dark insets; fine lines and tonal shifts provide structure. Use shadows only when they communicate a real layer separation.

- Prefer nested framing and thin tonal boundaries over heavy drop shadows.
- Avoid generic glassmorphism, blurred panels, glowing borders, and stacked card-on-card UI.
- Avoid hard offset shadows unless a specific illustration requires a printed/physical artifact effect.
- Keep shadows soft, low-opacity, and tinted toward the ocean or ink surface.
- Do not put a decorative shadow around every image; let the artwork's own framing establish its boundary.

## Shapes

| Token | Value | Use |
|---|---:|---|
| Micro | 3px | Small markers and fine details. |
| Small | 6px | Tight image corners and compact labels. |
| Medium | 10px | UI-like panel details in illustrations. |
| Large | 16px | Main content plate and feature region. |
| Plate | 20px | Large hero/illustration frame. |

Use moderate corner radii. Do not round every element to a pill. Circles are reserved for route nodes, compass details, and compact status marks.

## Components

### Profile hero

- Use one wide illustration with a simple, legible title and one clear proposition.
- The title must remain readable without animation.
- Keep supporting role keywords to one line or a short wrap.
- Do not add GitHub stat counters or visitor counters to the hero.

### Project plate

- Project title and stage lead the section.
- One substantial image or technical artifact is sufficient.
- Copy names what exists now, what is a concept, and what remains unverified.
- Do not mix public repositories, private architectures, and research concepts in one undifferentiated grid.

### Evidence label

Use explicit text: **Public build**, **Private prototype**, **Concept**, **Research**, or **Unverified**. Color may reinforce this label but never replaces it. No star ratings, arbitrary scores, or decorative badges.

### Links

- Use descriptive link text that identifies the destination or action.
- Do not use bare "click here" or icon-only links.
- Keep links close to the project or statement they support.
- Do not make the whole paragraph one enormous link.

### Tables

Use simple tables for compact comparisons such as area/focus/stage. Keep each cell short. If a cell needs a paragraph, use headings and prose instead. Avoid tables that become unreadable on phones.

### Divider

Use one horizontal rule between major chapters. Avoid stacked dividers, decorative section numbering, or repeated line art without a structural role.

### Lists

Use native Markdown list syntax for features and constraints. Keep lists short and parallel. Do not replace lists with rows of emojis or image badges.

## Motion & Interaction

**Motion intensity: restrained.** The profile is a reading and portfolio surface, not an interactive dashboard.

| Token | Value | Use |
|---|---:|---|
| Micro transition | 160ms | Small focus/opacity change where interaction exists. |
| Panel transition | 260ms | A panel or focus change in a product concept. |
| Editorial reveal | 600–800ms | One deliberate entrance sequence, if supported. |
| Route motion | 18–24s | Optional slow route-dash movement in a single hero SVG only. |

Use a single focal motion moment at most. A very slow route dash is the only persistent motion allowed in the portfolio hero. All capability, process, and project plates should be static. Avoid pulsing every card, looping glows, perpetual shimmer, marquee, and motion that competes with reading.

Motion should be expressed through opacity and transform where possible. Do not animate layout geometry. Respect reduced-motion where the renderer supports it. For SVGs embedded in GitHub README, ensure the static frame still communicates the full message; GitHub's image proxy/cache behavior can vary, so never rely on animation to explain content.

## Imagery & Illustration

- Original vector illustrations are the preferred authored visual asset.
- Use a restrained palette and fine linework, clear negative space, and a single visual metaphor per image.
- Nautical elements may include compass roses, chart lines, route markers, sailing vessels, coast contours, horizon bands, and map annotations.
- Do not copy existing One Piece character art, manga panels, logos, or official franchise iconography. The BRAVIA feature is a clearly labelled fan-inspired concept, not an official Sony or One Piece collaboration.
- Product screenshots must be genuine captures. Concept artwork must say **concept**, **illustration**, or **mockup** in visible copy or alt text.
- Avoid stock photos, arbitrary 3D blobs, random abstract gradients, and AI-generated image collages that do not add evidence.

## Iconography

Use custom SVG line symbols or one consistent thin-line icon family. Keep stroke weight consistent within a graphic. Do not mix Unicode pictograms, emoji, Font Awesome, and arbitrary outline icons. Icon marks must never carry information that is absent from adjacent text.

## README & GitHub rendering rules

- The rendered README must remain useful with images disabled: identity, focus, project stage, and links stay in Markdown text.
- Use one top-level title, then orderly H2/H3 hierarchy. Do not skip heading levels to simulate font sizing.
- Give every image descriptive alt text; keep it concise but meaningful.
- Prefer local repository assets over remote image URLs so the page has reproducible, stable inputs.
- Keep image intrinsic aspect ratios. Do not force tall images into wide banners or vice versa.
- Use no more than one primary animated illustration in the rendered profile.
- Avoid badge walls, contribution snakes, visitor counters, generic skill meters, and unsubstantiated statistics.
- Keep link labels meaningful and verify every repository URL before publishing.

## Do's and Don'ts

### Do

- Use the paper/ocean/copper vocabulary consistently.
- Make the page feel authored: one focal visual, strong section rhythm, disciplined typography, and evidence-backed project descriptions.
- Label public projects, private prototypes, concepts, and research distinctly.
- Prefer visual assets that explain a system or reveal a real artifact.
- Keep the README concise enough to scan, with the full visual contract in this file.

### Don't

- Do not add extra accent colors to decorate a section.
- Do not use default AI-generated aesthetics: neon purple, glowing blue gradients, stock bento cards, generic icon grids, fake metrics.
- Do not use every section as a card or every card as a container.
- Do not make motion constant or essential to comprehension.
- Do not claim a concept is implemented or a debug build is release-ready.
- Do not imply private prototypes are publicly available repositories.
- Do not use protected franchise artwork or suggest official affiliation.

## Asset governance

| Asset | Purpose | State |
|---|---|---|
| `assets/grand-line-atlas.svg` | Portfolio hero / original nautical scene | Primary; one optional slow route motion |
| `assets/capability-atlas-v2.svg` | Six-domain capability map | Use as static plate; remove looped card pulses when revising |
| `assets/engineering-loop-v2.svg` | Engineering workflow | Use as static plate; remove repeated pulsing on next revision |
| `assets/bravia-grand-line-concept.svg` | BRAVIA NEXUS PRIME concept art | Project-specific visual; not a device capture |
| `assets/profile-header.svg` | Earlier cyber/cyan dashboard header | Legacy; do not use in the active profile |
| `assets/systems-atlas.svg` | Prior systems topology diagram | Reference asset; not currently embedded in profile |

### Asset naming and change control

- Use lowercase kebab-case filenames.
- Keep SVGs self-contained: no external fonts, scripts, filters that require network assets, or remote references.
- Every SVG requires `title`, `desc`, and an accessible role.
- Preserve the `viewBox` aspect ratio and test narrow rendering.
- When a change affects the shared palette, update this file, the token specimen, and affected SVGs in one commit.
- Never delete legacy assets as cleanup without explicit approval.

## Validation checklist

Before publishing a visual change:

- [ ] Markdown headings are sequential and semantic.
- [ ] Every project and claim has the correct stage label.
- [ ] Every image has useful alt text and a valid local path.
- [ ] Only one image relies on animation, and its static state remains complete.
- [ ] SVGs have title/description metadata and no scripts or external dependencies.
- [ ] No unverified metrics, fake status, inaccessible low-contrast labels, or placeholder links.
- [ ] Palette values are used consistently across new and revised assets.
- [ ] Profile page remains readable at approximately 390px and on desktop.
- [ ] README works with images disabled and links remain descriptive.
- [ ] Changes are reviewed against the visible rendered profile, not only source text.
