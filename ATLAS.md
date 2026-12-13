# Atlas

The hero is generated from an explicit four-repository public allowlist. It shows at most twelve sampled default-branch commits per repository and the last 28 UTC calendar days within that sample. Zero sampled marks do not imply zero activity. CI uses push-triggered runs on the exact latest sampled revision, not overall health or production availability. The legacy fingerprint panel is a historical snapshot.

Run `node scripts/atlas.mjs --test` for assertions, `node scripts/atlas.mjs` to reproduce assets, `node scripts/atlas.mjs --check-live` for read-only API validation, or `node scripts/atlas.mjs --refresh` to regenerate the local atlas. All API responses are validated before writing output. No private repository data, PATs, external rendering services or automatic commits are required. Scheduled publication is intentionally not enabled on the review branch.
