# Publishing — current approval policy

## Official Kyro X iOS (Rooms)

Use only `--app kyro-rooms` for new official Kyro X iOS releases. Its bundle
is `com.cubbiestream.kyro.rooms`, and its public release and catalog host is
`jmargocubs/feather-apps`. Use the existing catalog entry; version and build
are the actual IPA plist values (for example 1.0.166, build 27), not a
version derived from the build number. Verify the highest existing Rooms
build and source ancestry before allocating a new build number.

Use a clean checkout and explicit approval for the specific build. Publish
only after the exact sanitized corresponding-source archive, license/notices,
recipient rebuild with the public source link, modified-library relink,
unsigned IPA, checksum and catalog validation gates pass. Verify Pages and
the direct public download after updating the catalog. The older `kyro` and
`kyro-labs` iOS identities are not publishable. Keep historical downloads, active
tvOS releases and unrelated apps unchanged.

**Builds start manually. A build publishes only when it is approved for
distribution; then it publishes automatically** — GitHub Release + existing
catalog entry, with no further manual steps. Unapproved builds are never
published.

Every path below runs the same publisher, `scripts/publish_ipa.py`, so release
tag, title, notes, IPA asset name, download URL, catalog entry and the
"App — Build N" listing name are identical whichever environment you use
(enforced by `tests/test_publish_parity.py`).

| App (id) | Listing | Local Mac | GitHub Actions (build + publish) |
|---|---|---|---|
| `kyro-rooms` | Kyro X — Build N | Existing Rooms workflow described above, then `publish_ipa.py --app kyro-rooms --approved` | Not offered by Publish Beta |
| `kyro-tvos` | Kyro X tvOS — Build N | Existing `--app kyro-tvos` workflow | Existing tvOS lane, ref `kyro/tvos-recovered` |
| `zepzi` | Zepzi — Build N | build, then `publish_ipa.py --app zepzi --approved` | flippy → *Build Unsigned iOS Beta IPA* (manual) on `main` with **publish_approved ✓** |
| `sunnymeadow` | Sunny Meadow — Build N | build, then `publish_ipa.py --app sunnymeadow --approved` | sunnyhill → *Build Unsigned iOS Beta IPA* (manual) on `main` or the active development branch with **publish_approved ✓** |
| `infraforge` | InfraForge — Build N | build the unsigned iOS IPA, then `publish_ipa.py --app infraforge --version <version> --build <build> --approved` | Local publishing only; publish only a specifically approved release |

For supported apps, feather-apps *Publish Beta* can stage, validate and publish
an already-built IPA with **publish_approved ✓**. The Kyro tvOS path uses
`KYRO_PUBLISH_TOKEN`. Rooms is not offered in that workflow.

## The approval gate
- Local: `publish_ipa.py` without `--approved` only validates and prints the exact
  plan (including the catalog entry), then exits 3 — nothing is uploaded or pushed.
- Actions: every workflow has a `publish_approved` checkbox (default off). Off =
  build/validate only.
- Only tick the box / pass `--approved` for a build that is approved for distribution.
- InfraForge is not published merely because an IPA was built; each release
  requires explicit owner approval before publishing.

## Shared rules (apps.py)
- Tag: `kyro-x-ios-v{V}-build{B}`, `kyro-tvos-v{V}-build{B}-rc1`, `zepzi-v{V}-b{B}`, `sunnymeadow-v{V}-b{B}`
- Asset: `Kyro-X-iOS-v{V}-Build{B}-Unsigned.ipa`, `Kyro-tvOS-v{V}-Build{B}-Unsigned.ipa`,
  `Zepzi-v{V}-b{B}-unsigned.ipa`, `SunnyMeadow-v{V}-b{B}-beta-unsigned.ipa` (input file name doesn't matter)
- Title: `{App} {V} (Build {B}) Beta`; standard notes + optional extra notes; prerelease
- Version: numeric version and build; the separate Kyro X tvOS workflow retains its version alignment rule.
- Release repo: Kyro X Rooms, Zepzi, Sunny Meadow and InfraForge → `jmargocubs/feather-apps`; the existing Kyro X tvOS workflow → `jmargocubs/Kyro`.
- Catalog: existing entry by bundle ID; retired listings are refused

## Plan-only check (no upload)
```sh
python3 scripts/publish_ipa.py /path/to/App.ipa --app kyro-rooms --version 1.0.166 --build 27 --dry-run
```
