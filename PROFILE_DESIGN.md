# Form & Function — profile identity

A personal portfolio, not an agency or a product brand. The name is the primary identity. The visual mark is a secondary signature.

## Design contract

- Use the two local, static SVGs through a native HTML `picture` element. The light image is the fallback.
- The masthead wordmark is vector outlines, not embedded font files. All substantive portfolio content is native, selectable Markdown. The image's alternative text provides its accessible name.
- Maintain a single restrained jade accent. Avoid badge walls, tracking images, animation, remote fonts and generated statistics.
- Lead with two representative projects. Keep subsequent contributions compact. Label contribution scope accurately.
- No custom page CSS or JavaScript is required by the published README. GitHub owns the surrounding typography, spacing, colors and sanitization.

| Token | Light | Dark |
| --- | --- | --- |
| Panel | `#F4F3EF` | `#161B20` |
| Ink | `#17211F` | `#F0F2ED` |
| Accent | `#316D5C` | `#88B6A5` |
| Rule | `#D2D8D2` | `#394843` |

## Evidence and scope

The public project READMEs were read using GitHub on 2026-12-13. Blob identifiers are recorded for provenance (these are not commit SHAs).

| Repository | README blob |
| --- | --- |
| `fpl-skill` | `e6db0179ed3f639b59bc3a9cde35a1d8192c2647` |
| `the-abusement-park` | `559a017f088ada6fae20da20e1d5b50bda3b5068` |
| `luckystorePOS` | `ae596b71b1b111503db036bc5748f06159d82bb4` |
| `BraviaHud` | `9e161a7a3cd5537853e32c2e8ebf49bdae6cda1c` |
| `Kattali-Textile-Ltd---Official-Website` | `dd3c293d5393e2c1645849075b9331f7fa609547` |

The current Abusement Park README identifies `https://the-abusement-park.pages.dev/` as the live site. The LuckyStorePOS contribution link and wording were retained from the previously retrieved profile README; the PR merge state was not freshly checked. No CI pass or uptime claims are made. Private projects are excluded.

## Installation and maintenance

The root `README.md` is the profile entry point. Both `assets/identity-*.svg` files are required. The earlier `saaedimam.md` and unrelated files are preserved. Check actual GitHub rendering on desktop and mobile before merging. No generated preview images or local QA tools are required for publication.
