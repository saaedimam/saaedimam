# Observatory

A generated, theme-adaptive portfolio of four explicitly allowlisted public repositories.

- Hero: one woven line per sampled revision, derived from its SHA. Geometry is artwork, not a productivity measure.
- Atlas: sampled activity and exact-SHA push workflow results.
- Source layout: selected top-level directories at the exact revision; not inferred runtime dependencies.
- Release journal: at most five returned published GitHub releases per project, with pre-releases labeled. Source revisions remain separate.
- Availability: a single public homepage GET without following redirects, timestamped. HTTP status is not comprehensive service health.
- Daily publication: 03:17 UTC (09:17 Dhaka), GitHub schedules may be delayed. Only generated assets are staged and normal fast-forward pushes are used. A collection or validation failure prevents publication. No PAT or external rendering service. The original fingerprint artwork is historical.

## Commands

`node scripts/atlas.mjs --test` and `node scripts/observatory.mjs --test` validate reproducibility.
`node scripts/atlas.mjs --refresh` followed by `node scripts/observatory.mjs --refresh` regenerates local assets; run both tests afterward. Data sources are public, exact-SHA directory checks and bounded GitHub release lists. No commit messages or release bodies are collected. Disable the workflow in Actions to stop publication.
