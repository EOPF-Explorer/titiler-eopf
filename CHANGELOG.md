## 0.9.0 (2026-06-03)

## What's Changed
* feat: add support for scale/offset codec by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/102
* chore(deps): bump the all group across 1 directory with 5 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/100
* chore(deps): bump the all group with 7 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/105
* chore(deps): bump docker/setup-qemu-action from 4.0.0 to 4.1.0 in the all group by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/106
* fix: chunk viewer and remove comment by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/107
* feat: use experimental xarray-GeoZarr Reader by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/99


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.8.0...v0.9.0

## 0.13.0 (2026-12-15)

## What's Changed
* feat(api): add /renders endpoint for STAC render extension by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/229
* chore(deps): bump the python group across 1 directory with 4 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/243
* chore(deps): bump the security group across 1 directory with 5 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/221
* ci: stop grouping Dependabot security updates by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/248
* chore(deps): bump tornado from 6.6 to 6.6.1 by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/250
* chore(deps): raise wcmatch floor to 11.2 by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/251
* fix: add support for rows/columns dimensions by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/254
* fix: remove orjson by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/257
* chore(deps): bump the all group across 1 directory with 7 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/249


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.12.5...v0.13.0

## 0.12.5 (2026-11-12)

## What's Changed
* chore(openeo): upgrade titiler-openeo to version 0.20.0 and add angle band support by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/225
* chore(deps): bump the python group across 1 directory with 14 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/227
* fix: raise proper 400 error when store point to an array by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/165
* chore(deps): bump the docker group with 2 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/218
* refactor(openeo): use the titiler-openeo 0.20 reader seam, drop the _reader/load_collection copies by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/231
* fix: return 400 for missing variables and multidim expression by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/230
* fix(openeo): convert STAC nodata strings to float by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/237
* fix(openeo): read the time slice of the item datetime by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/238
* fix(cache): keep the namespace and prefix in S3 object keys by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/233
* fix(cache): store tiles for tile_ttl by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/235
* fix(cache): report what s3-redis actually invalidated by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/236


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.12.4...v0.12.5

## 0.12.4 (2026-10-26)

## What's Changed
* chore(deps): bump the python group with 2 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/210
* fix(openeo): install psycopg 3, SQLAlchemy 2.1's default Postgres driver by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/212
* chore(deps): bump pillow from 12.3.0 to 13.0.0 in the security group across 1 directory by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/215
* chore(deps): bump the python group with 6 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/214
* chore(deps): bump the docker group with 2 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/213
* fix(deps): bump certifi to 2026.10.23 by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/216


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.12.3...v0.12.4

## 0.12.3 (2026-10-15)

## What's Changed
* fix(deps): require titiler-openeo 0.18.3 by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/190
* ci: fail builds on a stale uv.lock and track titiler-openeo by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/191
* ci: group Dependabot security updates for uv into one PR by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/202
* ci: fix the titiler-openeo Dependabot group and cut weekly PR churn by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/203
* fix: add isochron dep to avoid import error with rio-tiler 9.4.12 by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/184
* ci: let the uv Dependabot groups open next to the security PRs by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/205
* chore(deps): update titiler-openeo[oidc] requirement from <0.19,>=0.18.3 to >=0.18.3,<0.20 in the titiler-openeo group by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/206
* ci: keep Dependabot's uv PR titles inside the allowed scopes by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/208
* chore(deps): bump the docker group across 1 directory with 2 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/204
* chore(deps): bump the python group with 24 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/207
* chore(deps): bump the all group across 1 directory with 4 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/201
* fix(deps): bump the seven packages from open security advisories by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/209


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.12.2...v0.12.3

## 0.12.2 (2026-10-07)

## What's Changed
* fix: set zarr-format=3 for xarray by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/182


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.12.1...v0.12.2

## 0.12.1 (2026-10-06)

## What's Changed
* chore(deps): bump astral-sh/uv from 0.12.9 to 0.12.22 by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/179
* chore(deps): bump the all group across 1 directory with 8 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/169
* chore(deps): bump chainguard/wolfi-base from `103eb3f` to `6f6d440` by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/167
* chore(deps): bump the uv group across 1 directory with 6 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/160


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.12.0...v0.12.1

## 0.12.0 (2026-09-24)

## What's Changed
* fix: better handle group in stac-model by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/158
* feat: use stac api to access EOPF item by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/114
* chore(openeo): bump to titiler-openeo 0.18.x, fix what it broke, dedupe copies by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/152
* fix(openeo): restore per-band metadata dropped since the |bands= notation by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/153
* feat(openeo): wire /healthz and /readyz by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/155
* fix(reader): pick a multiscale level that actually has the requested band by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/156
* fix(openeo): install titiler-openeo's oidc extra so httpx reaches production by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/162
* fix: keep the event loop free so /_mgmt probes answer under load by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/170
* fix(cache): make the cache admin API opt-in and token-protected by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/174


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.11.0...v0.12.0

## 0.11.0 (2026-09-04)

## What's Changed
* chore(deps): bump the all group across 1 directory with 3 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/147
* fix: fix cache key for repeated query params by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/146
* build(docker): base the image on digest-pinned Chainguard Wolfi by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/138
* chore(deps): bump astral-sh/uv from 0.11.17 to 0.12.9 by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/149
* chore(deps): bump chainguard/wolfi-base from `7e62cec` to `103eb3f` by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/150
* feat(api): pre-select viewer rendering options from query parameters by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/132


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.10.1...v0.11.0

## 0.10.1 (2026-08-14)

## What's Changed
* chore(deps): bump astral-sh/setup-uv from 8.3.0 to 8.3.2 in the all group by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/133
* ci: scan the Docker image with Trivy before publishing it by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/136
* chore(deps): bump the all group across 1 directory with 5 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/137
* fix: select correct overview when tilesize=None in endpoint by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/140


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.10.0...v0.10.1

## 0.10.0 (2026-07-07)

## What's Changed
* chore(deps): bump the all group with 3 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/109
* fix: chunck viewer by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/116
* chore(deps): bump the all group across 1 directory with 9 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/129
* fix: graceful 400 on datetime sel against a stale int64 axis by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/123
* fix: version-aware datatree cache (stale-on-append) by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/122
* fix(cache): align Redis settings and fix Helm env-var wiring for cache TTLs by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/128


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.9.1...v0.10.0

## 0.9.1 (2026-06-09)

## What's Changed
* fix: remove legacy cache implementation by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/111
* fix: update release-please action to use a personal access token by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/112
* fix: update Python command for version checks to use specified pythonLocation by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/113


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.9.0...v0.9.1

## 0.8.0 (2026-04-02)

## What's Changed
* chore(openeo): update titiler-openeo to version 0.12.0 and refactor related code by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/71
* test: dynamic fixture creation by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/78
* feat: support GeoZarr V1 by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/79
* fix: add tilesize in tilejson endpoint by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/83
* feat: add stac mosaic by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/73
* fix: update viewer for SAR viz by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/86
* ci: pin GitHub Actions to commit SHAs (coordination#239) by @lhoupert in https://github.com/EOPF-Explorer/titiler-eopf/pull/87
* feat: update titiler-openeo by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/90
* chore(deps): bump the all group across 1 directory with 9 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/91
* feat: add support for multiband variables and better dimension selection by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/93
* feat: add pytest benchmark by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/94
* feat: update dependencies and set python >=3.12 by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/95
* perf: avoid writing CRS to dataarray by @vincentsarago in https://github.com/EOPF-Explorer/titiler-eopf/pull/96

## New Contributors
* @lhoupert made their first contribution in https://github.com/EOPF-Explorer/titiler-eopf/pull/87

**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.7.0...v0.8.0

## 0.7.0 (2026-01-25)

## What's Changed
* feat: update titiler.core and titiler.xarray dependencies to version 1.1.1 and titiler-openeo to version 0.10.0 by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/67
* chore(deps): update titiler-openeo dependency to version 0.10.1 by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/69
* chore(deps): update titiler-openeo dependency to version 0.11.0 by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/70


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.6.0...v0.7.0

## 0.6.0 (2026-01-21)

## What's Changed
* chore(deps): bump the all group across 1 directory with 4 updates by @dependabot[bot] in https://github.com/EOPF-Explorer/titiler-eopf/pull/63
* chore(deps): update titiler-openeo dependency to v0.9.0 by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/65


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.5.0...v0.6.0

## 0.5.0 (2026-01-15)

## What's Changed
* Update titiler-openeo dependency to use all-parameters support by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/54
* feat(cache): Implement S3+Redis composite cache backend by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/57
* feat: update project metadata and add release automation by @emmanuelmathot in https://github.com/EOPF-Explorer/titiler-eopf/pull/58


**Full Changelog**: https://github.com/EOPF-Explorer/titiler-eopf/compare/v0.4.0...v0.5.0

## [0.4.0] - 2025-12-10

### Added

* Custom STAC API backend for EOPF Zarr collections with enhanced band management (#41)
* Support for asset|band format in band references (e.g., "reflectance|b04") (#41)
* Datacube extension with proper dimensions and variables for EOPF collections (#41)
* Enhanced band extraction from multiple STAC asset formats (#41)
* Improved error handling and resilient reading in case of missing data (#50)
* Enhanced code organization in STACReader and LazyZarrRasterStack classes (#50)
* Better logging for data loading traceability (#50)
* Graceful handling of missing data to ensure processing continuity (#50)
* IndexError to allowed exceptions for improved robustness (#52)
* Folium dependency for notebook visualizations (#52)

### Changed

* Initialize cache settings in main application and openeo (#49)
* Centralized cache management for better handling of cache settings (#49)
* Updated titiler-openeo dependency to v0.7.0 (#50)
* Fixed environment variable naming: `TITILER_OPENEO_SERVICE_STORE_URL` → `TITILER_OPENEO_STORE_URL` (#50)
* Improved bounds checking with proper exception handling (#50)
* Enhanced variable name handling in band descriptions (#50)
* Updated OpenEO processing max items limit to 1000 (#50)
* Updated STAC version from 1.0.0 to 1.1.0 (#41)
* Enhanced dimension naming from "spectral" to "bands" for OpenEO processes (#41)
* Updated notebooks to use the new band referencing format (#41)
* Improved default height parameter in load_collection (set to 1024) (#41, #52)

### Fixed

* Resilient data reading with retry logic for network errors (#50)
* Better handling of Zarr data loading edge cases (#50)
* Improved variable filtering and band name extraction (#50)
* Enhanced error handling in STACReader and LoadCollection classes (#52)
* Better robustness with IndexError exception handling (#52)


## [0.3.0] - 2025-12-04

### Added

* Ability to deploy redis via chart or to bring your own redis deployment (#43)
* Updated titiler-openeo dependency to use v0.6.1 (#44)

## [0.2.0] - 2025-12-04

### Added

* OpenEO API support (#30, #33)
* Redis cache support (#26)
* Chunk viewer with enhanced metadata (#21, #27)
* Preview endpoint (#24)
* `/bbox` and `/feature` endpoints (#25)
* `/viewer` endpoint (#16)
* Multiscale pyramid support with optimized variable collection (#22)
* AWS_PROFILE environment variable support (#19)
* Timing middleware
* Mercator grid support
* CI: tag latest when default branch merge (#39)

### Changed

* Updated to titiler 0.24 (#20)
* Enhanced multiscale level parameter to support both string and integer values (#36)
* Improved logging configuration
* Refactored code structure for improved readability and maintainability
* Updated zarr dependency to version 3.1.3

### Fixed

* Adjusted pixel sizes for pyramid datasets (#23)
* Improved handling of missing variables in pyramids (#22)

## [0.1.0] - TBD

* initial release

[Unreleased]: <https://github.com/EOPF-Explorer/titiler-eopf/compare/0.4.0..main>
[0.4.0]: <https://github.com/EOPF-Explorer/titiler-eopf/compare/0.3.0..0.4.0>
[0.3.0]: <https://github.com/EOPF-Explorer/titiler-eopf/compare/0.2.0..0.3.0>
[0.2.0]: <https://github.com/EOPF-Explorer/titiler-eopf/compare/0.1.0..0.2.0>
[0.1.0]: <https://github.com/EOPF-Explorer/titiler-eopf/tree/0.1.0>
