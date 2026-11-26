---
name: Systems Atlas
description: Shared editorial portfolio system with a distinct BRAVIA NEXUS PRIME launcher theme.
colors:
  atlas-ocean-950: "#0B1C26"
  atlas-ocean-900: "#122B38"
  atlas-paper-50: "#F6F3EA"
  atlas-paper-100: "#EEEADF"
  atlas-surface: "#FFFCF5"
  atlas-ink: "#172920"
  atlas-muted: "#596B64"
  atlas-line: "#C8CEC3"
  atlas-copper: "#B9754B"
  atlas-copper-deep: "#965A38"
  atlas-sea-glass: "#315D49"
  atlas-gold: "#E7B96D"
  launcher-night: "#06152B"
  launcher-navy: "#082746"
  launcher-panel: "#071B2D"
  launcher-white: "#F7F8FC"
  launcher-gold: "#FFB52E"
  launcher-amber: "#FF7A18"
  launcher-cyan: "#42D9F4"
  launcher-sunset: "#FF5D55"
typography:
  atlas-display:
    fontFamily: "Instrument Serif, Iowan Old Style, Palatino Linotype, serif"
    fontSize: "clamp(2.5rem, 6vw, 4.5rem)"
    fontWeight: 400
    lineHeight: 0.98
    letterSpacing: "-0.035em"
  atlas-body:
    fontFamily: "Geist, Avenir Next, Segoe UI, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.65
  launcher-ui:
    fontFamily: "Inter, Roboto, Segoe UI, sans-serif"
    fontSize: "1rem"
    fontWeight: 500
    lineHeight: 1.25
  launcher-display:
    fontFamily: "system-ui, Segoe UI, sans-serif"
    fontSize: "clamp(2rem, 4vw, 3.5rem)"
    fontWeight: 700
    lineHeight: 1.05
  launcher-quote:
    fontFamily: "Brush Script MT, Segoe Script, cursive"
    fontSize: "clamp(2.5rem, 5vw, 4.75rem)"
    fontWeight: 400
    lineHeight: 0.95
  technical-label:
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
  launcher-card: "22px"
  launcher-rail: "28px"
  launcher-pill: "999px"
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
---

# Systems Atlas — Visual Design System

> **Status:** Active; launcher visual direction aligned to the Library reference.  
> **Scope:** GitHub profile README, authored portfolio illustrations, and BRAVIA NEXUS PRIME launcher concept.  
> **Reference:** Library image **Bravia Nexus Prime Anime Dashboard.png** (1672 × 941).  
> **Authority:** The reference image defines the launcher composition and visual character. This document defines reusable tokens and implementation rules; it does not claim the debug app already matches the artwork.

## 1. Design intent and two related visual modes

Systems Atlas is the portfolio's editorial cartography language: paper, deep ocean, copper, measured typography, and evidence-first presentation.

BRAVIA NEXUS PRIME is a **separate product theme** within that portfolio. It follows the reference image's cinematic anime-sunset treatment: midnight navy, saturated ocean blue, luminous gold/orange focus, cool cyan edge light, dark translucent panels, and high-contrast white UI. Do not force the portfolio's paper/copper palette onto the launcher.

The two modes share:
- clear hierarchy and intentional negative space;
- restrained, meaningful focus and status colors;
- explicit distinction between concept art and implemented UI;
- consistent alignment, spacing, and accessible labels.

They do **not** share the same surface palette, typography voice, glow intensity, or corner-radius scale.

### Creative north star — BRAVIA

**A cinematic voyage, with a precise control surface.**

The scene supplies emotion; the interface supplies clarity. Background art must never compromise legibility, focus visibility, or D-pad operation. The launcher should feel premium and warm, not like a generic neon dashboard.

## 2. Reference composition

The Library reference is a 16:9 widescreen launcher dashboard. Preserve this order and spatial logic:

1. **Brand block, top-left:** BRAVIA over NEXUS PRIME, small straw-hat accent, ANIME EDITION subtitle.
2. **Top navigation:** Home (selected), Apps, Inputs, Settings.
3. **Clock/date, top-right:** right-aligned, two-line hierarchy.
4. **Left navigation rail:** five vertically stacked destinations; Home selected.
5. **Hero copy, center-left:** large brush-script headline, warm quotation marks, red underline, short supporting quote and attribution.
6. **Scene:** sunset horizon and ocean; ship near the sun; character/foreground on right; cliff/island detail on left. Maintain an unobstructed copy zone on the left.
7. **Your Apps:** section label with vertical gold rule; seven app tiles in this exact order: Netflix, YouTube, Disney+, Crunchyroll, Prime Video, VLC, Spotify.
8. **Quick-action strip, bottom:** Inputs, Network, Display, Power / Sleep, separated by thin vertical rules; each has icon, title, and supporting state/options.

The top navigation and left rail are both present in the reference. Treat them as two navigation surfaces only if their roles remain distinct: top bar for named destinations, rail for compact icon access. Do not let them become competing focus systems.

### Reference-derived visual facts

- Dominant background: deep blue night/ocean framing a warm orange-pink sunset.
- Main UI text: white or near-white, with bold sans-serif labels.
- Selected state: bright gold/orange outline and glow; selected app tile is Netflix.
- Sidebar: dark translucent vertical capsule with cool cyan edge treatment and warm selected icon.
- App tiles: large, rounded, evenly spaced, individually branded, with restrained colored edge highlights.
- Bottom strip: dark translucent glass-like capsule with a thin warm/cool rim and clear dividers.
- Hero quote: expressive brush lettering; supporting quote is a readable serif-like face.
- Overall image is high-detail and cinematic; UI remains sharply separated from the art.

The reference includes recognizable One Piece characters, ship/insignia, and branded streaming-service marks. Use the supplied image as a private visual reference. For public redistribution or production assets, use original/licensed artwork and authorized app marks; do not imply official affiliation with Sony, Toei, Shueisha, or any franchise owner.

## 3. Launcher color tokens

The following values are **design-token targets approximated from the reference**, not pixel-sampled source values. Validate against the approved master image when implementing.

### Core surfaces

| Token | Value | Role |
|---|---|---|
| Launcher Night | `#06152B` | Deepest background and dark edge |
| Launcher Navy | `#082746` | Ocean/sky midtone and primary dark surface |
| Launcher Panel | `#071B2D` | Translucent UI panel base |
| Launcher Panel Raised | `#0B2942` | Raised tile or rail surface |
| Launcher White | `#F7F8FC` | Primary UI text and icon strokes |
| Launcher Muted | `#C7D3E2` | Secondary text; check contrast over image |
| Launcher Divider | `#7890A8` | Thin dividers at reduced opacity |

### Focus and accent

| Token | Value | Role |
|---|---|---|
| Launcher Gold | `#FFB52E` | Primary focus border, selected icon, section marker |
| Launcher Amber | `#FF7A18` | Warm focus glow and sunset-linked highlight |
| Launcher Cyan | `#42D9F4` | Secondary rail edge / cool rim only |
| Launcher Sunset | `#FF5D55` | Quote underline or restrained scene accent |
| Launcher Focus Text | `#FFFFFF` | Selected item text |

### Color rules

- Gold/amber is the only **selection** family. Cyan is a secondary structural rim, never a competing selected state.
- Sunset red is reserved for the quote underline or scene; do not use it for alerts or focus.
- Keep text on translucent panels near-white. Do not put small white text directly over bright clouds, sun, or water without a scrim.
- The app tile's native brand color may appear inside its tile; it does not become a global UI accent.
- Use glow as an edge cue, not a large diffuse fog. Preserve a crisp solid focus boundary underneath.
- The focus state must remain identifiable without glow (for high ambient light, display variation, and motion sensitivity).
- Never communicate connected/disconnected, selected/unselected, or power state by color alone; include text or a clear icon/state label.

## 4. Typography

### Launcher roles

| Role | Direction | Usage |
|---|---|---|
| Brand | Bold geometric/system sans | BRAVIA / NEXUS PRIME wordmark treatment; keep custom artwork separate from live text where needed. |
| Navigation | Clean sans, medium/semibold | Home, Apps, Inputs, Settings. |
| Hero headline | Brush-script / handwritten display | Two-line quote only; decorative voice must not spread to controls. |
| Hero supporting copy | Readable serif or humanist text | Short quote and attribution; preserve line length and contrast. |
| Tile label | Sans, semibold | App names, consistent baseline and size. |
| Utility title | Sans, semibold | Inputs, Network, Display, Power / Sleep. |
| Utility detail | Sans, regular | HDMI · AV · TV; Wi-Fi · Ethernet; Picture · Sound; Standby · Restart. |
| Clock | Sans, bold numerals | Time prominent; date smaller below. |

Use local/system fallbacks; do not depend on remote fonts on Android TV. If a brush face is unavailable, choose a bundled/licensed font or replace it with a restrained italic display face. Avoid synthetic script that becomes hard to read at TV distance.

### TV readability

- Design at a 1920 × 1080 reference canvas, then validate at the device's actual output resolution.
- All essential text must be legible from normal viewing distance; do not use README/mobile typography sizes as TV sizing guidance.
- Keep supporting copy to short lines and avoid thin font weights over image detail.
- Use a consistent baseline grid across app labels and utility segments.
- Avoid text baked into wallpaper for anything dynamic, selectable, localized, or accessibility-critical.

## 5. Layout, safe area, and sizing

### Canvas and safe area

- Master composition: 16:9. Reference asset is 1672 × 941 (approximately 16:9).
- Keep interactive content inside a conservative 5% inset from each edge until physical overscan is measured. Treat the inset as a validation target, not a verified device requirement.
- Background artwork may bleed to all edges; navigation, labels, focus outlines, and utility content must stay inside the safe region.
- Do not crop the face/foreground subject, ship, horizon, or hero copy when adapting aspect ratios.

### Relative hierarchy

- Brand/navigation/clock occupy a compact top band.
- Hero text is left-of-center and above the app row.
- The app row is the primary interaction surface and must have the strongest predictable focus affordance.
- Bottom utility strip spans most of the width but remains visually subordinate to app tiles.
- The right side of the hero remains visually rich; do not place critical text over the character or ship.

### Spacing

Use an 8px working rhythm for the launcher, with 4px micro-adjustments:
`4, 8, 12, 16, 24, 32, 40, 48, 64px`.

- Keep app-tile gaps equal.
- Align section marker, app row, and left content edge.
- Use consistent interior padding within all seven tiles.
- Use a larger gap between hero copy and app row than between the app label and tiles.
- Bottom-strip segments share equal vertical alignment and consistent icon-to-text spacing.

### Responsive and device adaptation

This is a TV-first interface, not a responsive web dashboard. Adapt by preserving hierarchy and focus order:
- 16:9: canonical composition.
- 16:10 or 4:3: reflow or crop only decorative art; never squeeze app tiles or clip navigation.
- Overscan: verify on the actual BRAVIA; keep a configurable safe inset.
- Larger system font/accessibility settings: increase text and permit controlled wrapping; do not shrink below readable minimums to preserve the mockup.
- Do not claim device/overscan validation until tested on the target TV.

## 6. Surfaces, translucency, and depth

The reference uses dark glass-like UI over a vivid scene.

- Use a dark navy scrim beneath text-heavy zones; prefer a gradient that fades into the art rather than a hard rectangle.
- Rail and bottom strip may use translucent navy, subtle inner highlight, and a thin edge.
- Tiles use a dark or brand-colored base, controlled highlight, and consistent radius.
- Do not blur the entire wallpaper or stack multiple glass layers; preserve scene detail.
- A translucent surface must still meet contrast requirements under the brightest background frame.
- Keep borders crisp. A glow may extend beyond the border, but the border itself must remain visible.
- Avoid excessive bloom, strong drop shadows, and bright outlines on every unselected tile.

## 7. Shape and component rules

| Component | Shape | Behavior |
|---|---|---|
| Top selected nav | Rounded pill | Gold border/glow; clear selected label and icon |
| Left rail | Tall rounded capsule | Five icon targets; selected Home has gold treatment |
| App tile | Rounded rectangle, consistent radius | Focus outline is at least 2px at the 1080p design scale; selected tile scales only subtly, if at all |
| Utility strip | Wide rounded capsule | Four equal or deliberately weighted segments; thin dividers |
| Section marker | Short vertical gold rule | Aligns to “Your Apps” label |
| Quote underline | Organic red brush stroke | Decorative only; no meaning conveyed |
| Icons | Consistent outline family | Similar stroke, optical size, and padding |

### App tile content

Keep icon/mark and label centered on a shared axis. Do not stretch or redraw proprietary marks. Use approved brand assets where available; otherwise use a neutral app glyph and text label. Preserve the seven-item order from the reference unless the actual installed-app model dictates a different runtime order.

## 8. D-pad focus and navigation

Focus is a core interaction state, not a decorative animation.

- Exactly one focus target is active at a time.
- The selected item must be obvious through a crisp gold outline, selected icon/text treatment, and optional restrained glow.
- Focus order must be deterministic across top navigation, rail, app row, and bottom utilities.
- Define directional transitions explicitly; no dead ends, invisible focus, or jumps caused by screen geometry alone.
- A focus change must not trigger an action. Activation is a separate input.
- When a target is unavailable, disabled, or absent, skip it predictably and expose the reason where useful.
- On returning from an app/settings/input, restore focus to the originating control when it still exists.
- Test with the physical remote. Emulator/keyboard navigation alone is not proof of remote correctness.
- Focus motion should be short and stable; no bounce, overshoot, or continuous pulsing.

## 9. Motion

Motion intensity: **low-to-moderate, interaction-led**.

| Motion | Target | Rule |
|---|---|---|
| Focus transition | 140–220ms | Short opacity/scale or border transition; no layout shift |
| Panel/nav transition | 180–260ms | Only when it clarifies a real state change |
| Ambient wallpaper | Optional | Scene-only motion; never required to understand UI |
| Glow | Static by default | Do not pulse continuously |
| Loading | Explicit state | Use a restrained progress indicator and accessible label |

- Avoid animating every tile, icon, cloud, wave, and glow simultaneously.
- Keep UI focus animation independent of wallpaper motion.
- Provide a static wallpaper fallback and respect system reduced-motion preferences where available.
- The concept art's cinematic movement is not a promise that the debug launcher implements animated wallpaper.

## 10. Imagery and art direction

### Composition

- Sunset horizon is the light source and focal axis.
- Preserve readable negative space behind hero copy at left.
- Keep the ship around the horizon/sun region; foreground character/landmass balances the right side.
- Left-side cliffs and foliage may frame the scene but must not compete with the navigation rail.
- Avoid bright high-frequency details behind app labels and bottom utility copy.
- Grade the scene toward deep navy in UI zones and warm orange at the horizon.

### IP and provenance

The uploaded launcher image is user-provided concept art and is now included in the public repository. Its inclusion does not establish copyright or trademark permission. For further public README assets or a distributable launcher:
- use original nautical/anime-inspired artwork or artwork the user has rights to use;
- do not reproduce One Piece character likenesses, official insignia, manga panels, or the Thousand Sunny design without appropriate rights;
- avoid presenting the concept as official Sony or franchise work;
- keep concept art clearly labelled and separate from genuine device screenshots.

## 11. Portfolio / GitHub profile mode

The README remains Systems Atlas, not the BRAVIA launcher UI.

- Use the paper/ocean/copper palette for portfolio diagrams and documentation.
- Use the launcher palette only inside the BRAVIA project artwork and its documentation.
- Keep one dominant visual per section; avoid repeating the same content as both image and long prose.
- Project stage must be explicit: public build, private prototype, concept, research, or unverified.
- No fake metrics, visitor counters, skill meters, badge walls, or unsupported release claims.
- Every image needs meaningful alt text and a local, valid path.
- Prefer static SVG/PNG for the profile. GitHub documents that SVGs do not support inline scripting or animation in its image viewer; do not rely on animation to convey content. [GitHub image rendering documentation](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files).

## 12. Accessibility and contrast

- Target WCAG AA contrast: 4.5:1 for normal text and 3:1 for large text and meaningful UI boundaries.
- Validate contrast against the composite wallpaper plus scrim, not just the panel's nominal hex value.
- Maintain a visible focus boundary with or without glow.
- Never encode state through hue alone.
- Give icon-only controls accessible names and keep visible labels for essential destinations.
- Do not put essential controls into wallpaper art.
- Validate at normal TV distance, high ambient light, and with reduced-motion enabled.

## 13. Asset governance

| Asset | Role | System |
|---|---|---|
| `assets/grand-line-atlas.svg` | Profile hero | Systems Atlas / editorial |
| `assets/systems-atlas.svg` | System topology | Systems Atlas / editorial |
| `assets/capability-atlas-v2.svg` | Capability map | Systems Atlas / editorial |
| `assets/engineering-loop-v2.svg` | Engineering workflow | Systems Atlas / editorial |
| `assets/visual-system-board.svg` | Portfolio token specimen | Systems Atlas / editorial |
| `assets/DCA33BAE-37BB-40AB-98E4-9E89AA62F0A0.png` | User-provided launcher concept image | BRAVIA launcher theme; concept only |
| `assets/profile-header.svg` | Legacy profile art | Legacy; do not use in active README |
| `assets/DCA33BAE-37BB-40AB-98E4-9E89AA62F0A0.png` | Uploaded visual asset | Public repository image; concept art, not a device screenshot |

Asset rules:
- Lowercase kebab-case filenames; preserve existing filenames unless an intentional migration is approved.
- SVGs must be self-contained and include `title`, `desc`, and `role="img"`.
- No scripts, external images, external font imports, or network dependencies in SVG.
- Keep the SVG viewBox proportional; test at the actual rendered width.
- Do not replace concept art with a generated “screenshot” or label concept artwork as a capture.
- Do not delete legacy assets as cleanup without explicit approval.

## 14. Validation checklist

### Visual
- [ ] Composition follows the reference hierarchy and 16:9 layout.
- [ ] Hero copy has a clear darkened reading zone.
- [ ] Seven app tiles are equally spaced, correctly ordered, and baseline-aligned.
- [ ] Gold/amber is the sole selected-state family; cyan remains secondary.
- [ ] Bottom utility strip has four clear segments and readable supporting labels.
- [ ] No UI is clipped by safe-area or overscan.
- [ ] Contrast is checked against the actual wallpaper and scrim.
- [ ] Concept art and actual implementation are not conflated.

### Interaction
- [ ] One deterministic focus target at a time.
- [ ] D-pad transitions are explicit and tested on a physical remote.
- [ ] Activation is separate from focus movement.
- [ ] Focus restoration works after returning from apps/settings/inputs.
- [ ] Disabled or unavailable destinations are handled predictably.
- [ ] Reduced-motion/static fallback is available.

### Repository
- [ ] README images have descriptive alt text and valid local paths.
- [ ] SVGs have accessible metadata and no scripts/external resources.
- [ ] Public/private/concept/research stages are accurate.
- [ ] Profile palette and launcher palette are not mixed.
- [ ] Rendering is checked on GitHub at desktop and narrow/mobile widths.
- [ ] No claim of release readiness without device verification.
