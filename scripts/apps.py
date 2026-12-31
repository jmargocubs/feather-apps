#!/usr/bin/env python3
"""Canonical app catalog for AltStore-compatible beta publishing."""

from __future__ import annotations

import json
import re
import sys

# Hosting:
# - Kyro X iOS (Rooms) IPAs live on jmargocubs/feather-apps releases.
# - Legacy Kyro and tvOS IPAs live on jmargocubs/Kyro releases.
# - Zepzi / Sunny Meadow IPAs live on jmargocubs/feather-apps releases.
# Catalog metadata always lives in jmargocubs/feather-apps source.json
# (AltStore-compatible source for compatible source clients).
#
# Listing title vs installed name:
# - source.json apps[].name is the repository listing title shown by compatible
#   source clients. It is generated as "{source_name} — Build {N}".
# - The name inside the installed IPA (CFBundleDisplayName / bundle display name)
#   is never rewritten by this catalog.
# - Marketing version (CFBundleShortVersionString / versions[].version) and build
#   (CFBundleVersion / versions[].buildVersion) are independent fields.
LISTING_NAME_SEP = " — Build "
_LISTING_NAME_RE = re.compile(r"^(?P<base>.+?) — Build (?P<build>\S+)$")

APPS = {
    "kyro-rooms": {
        "bundle": "com.cubbiestream.kyro.rooms",
        "min_os": "18.0",
        "display_name": "Kyro X",
        "platform": "ios",
        "release_repo": "jmargocubs/feather-apps",
        "source_repo": "jmargocubs/Kyro",
        "tag_template": "kyro-x-ios-v{version}-build{build}",
        "asset_template": "Kyro-X-iOS-v{version}-Build{build}-Unsigned.ipa",
        "version_aligned": False,
        "source_name": "Kyro X",
        "subtitle": "Kyro X for iPhone",
        "localized_description": (
            "Kyro X for iPhone. Keeps the existing Rooms installation identity. "
            "Re-sign this unsigned build before installing."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/kyro/icon.png",
        "tint_color": "#DC2626",
        "update_tvos_source": False,
    },
    "kyro-labs": {
        "bundle": "com.cubbiestream.kyro.labs",
        "min_os": "18.0",
        "display_name": "Kyro Labs",
        "platform": "ios",
        "release_repo": "jmargocubs/Kyro",
        "source_repo": "jmargocubs/Kyro",
        "tag_template": "kyro-labs-ios-v{version}-build{build}-rc1",
        "asset_template": "Kyro-Labs-iOS-v{version}-Build{build}-Unsigned.ipa",
        "version_aligned": True,
        "source_name": "Kyro Labs",
        "subtitle": "Experimental iPhone builds of Kyro (separate install)",
        "localized_description": (
            "Opt-in experimental builds for iPhone. Kyro Labs installs separately "
            "from Kyro X and does not replace its stable release. Re-sign this "
            "unsigned beta with a profile for Labs, not Kyro X."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/kyro-x-labs/icon.png",
        "tint_color": "#F59E0B",
        "update_tvos_source": False,
    },
    "kyro": {
        "bundle": "com.cubbiestream.kyro",
        "min_os": "18.0",
        "display_name": "Kyro X Legacy Migration",
        "platform": "ios",
        "release_repo": "jmargocubs/Kyro",
        "tag_template": "kyro-ios-v{version}-build{build}-rc1",
        "asset_template": "Kyro-iOS-v{version}-Build{build}-Unsigned.ipa",
        "source_repo": "jmargocubs/Kyro",
        "version_aligned": True,
        "source_name": "Kyro X Legacy Migration",
        "subtitle": "Export an encrypted backup from your legacy Kyro X installation",
        "localized_description": (
            "Updates the legacy Kyro X installation in place so you can export "
            "an encrypted backup and import it into the separate Kyro X app. "
            "Re-sign this unsigned build before installing."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/kyro/icon.png",
        "tint_color": "#4F46E5",
        "update_tvos_source": False,
    },
    "kyro-marquee-tv": {
        "bundle": "com.cubbiestream.kyro.tvos.marquee",
        "min_os": "26.0",
        "display_name": "Kyro X Marquee TV",
        "platform": "tvos",
        "release_repo": "jmargocubs/Kyro",
        "tag_template": "kyro-tvos-marquee-v{version}-build{build}",
        "asset_template": "Kyro-X-Marquee-TV-{version}-{build}-unsigned-arm64.ipa",
        "source_repo": "jmargocubs/Kyro",
        "version_aligned": False,
        "source_name": "Kyro X TV — Marquee",
        "listing_template": "Kyro X TV — Marquee Experimental {build}",
        "subtitle": "Experimental Apple TV redesign (separate install)",
        "localized_description": "Unsigned experimental Kyro X Marquee app for Apple TV.",
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/kyro/icon.png",
        "tint_color": "#DC2626",
        "update_tvos_source": True,
    },
    "kyro-rooms-tv": {
        "bundle": "com.cubbiestream.kyro.tvos.rooms",
        "min_os": "26.0",
        "display_name": "Kyro X Rooms TV",
        "platform": "tvos",
        "release_repo": "jmargocubs/Kyro",
        "tag_template": "kyro-tvos-rooms-v{version}-build{build}",
        "asset_template": "Kyro-X-Rooms-TV-{version}-{build}-unsigned-arm64.ipa",
        "source_repo": "jmargocubs/Kyro",
        "version_aligned": False,
        "source_name": "Kyro X Rooms TV",
        "listing_template": "Kyro X Rooms TV — Experimental {build}",
        "subtitle": "Experimental Apple TV layout (separate install)",
        "localized_description": "Unsigned experimental Kyro X Rooms app for Apple TV.",
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/kyro/icon.png",
        "tint_color": "#DC2626",
        "update_tvos_source": True,
    },
    "kyro-tvos": {
        "bundle": "com.cubbiestream.kyro.tvos",
        "min_os": "26.0",
        "display_name": "Kyro X tvOS",
        "platform": "tvos",
        "release_repo": "jmargocubs/Kyro",
        "tag_template": "kyro-tvos-v{version}-build{build}-rc1",
        "asset_template": "Kyro-tvOS-v{version}-Build{build}-Unsigned.ipa",
        "source_repo": "jmargocubs/Kyro",
        "version_aligned": True,
        "source_name": "Kyro X tvOS",
        "subtitle": "Kyro X for Apple TV: Live TV, guide and Sports",
        "localized_description": (
            "Kyro X tvOS is the Apple TV streaming client for self-hosted media "
            "libraries, live channels, and Sports Hub features. This unsigned "
            "beta requires your own signing and sideloading setup."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/kyro/icon.png",
        "tint_color": "#4F46E5",
        "update_tvos_source": True,
    },
    "zepzi": {
        "bundle": "app.flippy.reader",
        "min_os": "18.0",
        "display_name": "Zepzi",
        "platform": "ios",
        "release_repo": "jmargocubs/feather-apps",
        "tag_template": "zepzi-v{version}-b{build}",
        "asset_template": "Zepzi-v{version}-b{build}-unsigned.ipa",
        "source_repo": "jmargocubs/flippy",
        "version_aligned": False,
        "source_name": "Zepzi",
        "subtitle": "Comic reader for Komga",
        "localized_description": (
            "Zepzi is a colorful, customizable comic-reading app for iPhone, "
            "built for readers who host their collections with Komga. Explore "
            "your library, enjoy a smooth reading experience, track your "
            "progress, unlock achievements, and personalize your adventure "
            "with unique themes."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/zepzi/icon.png",
        "tint_color": "#4F46E5",
        "update_tvos_source": False,
    },
    "sunnymeadow": {
        "bundle": "com.sunnymeadow.app.beta",
        "min_os": "17.0",
        "display_name": "Sunny Meadow",
        "platform": "ios",
        "release_repo": "jmargocubs/feather-apps",
        "tag_template": "sunnymeadow-v{version}-b{build}",
        "asset_template": "SunnyMeadow-v{version}-b{build}-beta-unsigned.ipa",
        "source_repo": "jmargocubs/sunnyhill",
        "version_aligned": False,
        "source_name": "Sunny Meadow",
        "subtitle": "Private recovery and mood journaling",
        "localized_description": (
            "Sunny Meadow is a calm, private iPhone app for mood check-ins and "
            "Recovery Journeys. Track how you feel, keep gentle recovery "
            "journeys with your own intention, and watch a Living Tree grow as "
            "you show up. Personal data stays on your device. This beta build "
            "is unsigned; testers must use their own signing setup."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/sunnymeadow/icon.png",
        "tint_color": "#EA580C",
        "update_tvos_source": False,
    },
    "rechord": {
        "bundle": "com.rechord.ios",
        "min_os": "17.2",
        "display_name": "ReChord",
        "platform": "ios",
        "release_repo": "jmargocubs/feather-apps",
        "tag_template": "rechord-1.21.4-ios-v{version}-b{build}",
        "asset_template": "ReChord-1.21.4-compatible.ipa",
        "source_repo": "Chips07/ReChord",
        "version_aligned": False,
        "source_name": "ReChord",
        "developer_name": "Chips07 and ReChord contributors",
        "subtitle": "ReChord 1.21.4 · iOS preview",
        "localized_description": (
            "ReChord by Chips07 and contributors, based on BitChord. Unsigned iOS preview, "
            "repacked for signer compatibility without changing the app. GPL-3.0, no warranty. "
            "Source, license and credits: https://github.com/Chips07/ReChord/tree/5c8f00ca58f751ba8adc86b7e1f6de86b5eae5c0"
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/rechord/icon.png",
        "tint_color": "#47568C",
        "update_tvos_source": False,
    },
    "auris": {
        "bundle": "app.auris.Auris",
        "min_os": "16.0",
        "display_name": "Auris",
        "platform": "ios",
        "release_repo": "jmargocubs/feather-apps",
        "tag_template": "auris-v{version}-b{build}",
        "asset_template": "Auris-v{version}-b{build}-unsigned.ipa",
        "source_repo": "OreoMuncher45/Auris-iOS",
        "version_aligned": False,
        "source_name": "Auris",
        "developer_name": "OreoMuncher45 and Auris contributors",
        "subtitle": "Music and podcasts for iPhone",
        "localized_description": (
            "Independent unsigned build of Auris with podcast search and RSS playback. "
            "Uses system fonts; Chromecast is not included. Based on Auris and BitChord. "
            "GPL-3.0, no warranty. Modified source, credits and build instructions: "
            "https://github.com/jmargocubs/feather-apps/releases/tag/auris-v1.9.4-b35"
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/auris/icon.png",
        "tint_color": "#8D70E7",
        "update_tvos_source": False,
    },
    "bitchord-podcasts": {
        "bundle": "com.jmargocubs.bitchordpodcasts",
        "min_os": "17.0",
        "display_name": "BitChord Podcasts",
        "platform": "ios",
        "release_repo": "jmargocubs/feather-apps",
        "tag_template": "bitchord-podcasts-v{version}-b{build}",
        "asset_template": "BitChord-Podcasts-v{version}-b{build}-unsigned.ipa",
        "source_repo": "jmargocubs/bitchord-ios-podcasts",
        "version_aligned": False,
        "source_name": "BitChord Podcasts",
        "developer_name": "maanya145 and BitChord contributors; podcast fork by jmargocubs",
        "subtitle": "BitChord for iOS with native podcasts",
        "localized_description": (
            "Fork of BitChord for iOS (maanya145/BitChord-iOS, a port of BitChord for Android by "
            "Kushagra Singh) with native podcast search, subscriptions, RSS episodes, resume, speed "
            "and skip controls. Music streaming, quality, cache and UI are unchanged. Separate "
            "bundle ID so the original BitChord stays installed. GPL-3.0, no warranty. Source, "
            "credits and build instructions: https://github.com/jmargocubs/bitchord-ios-podcasts"
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/bitchord-podcasts/icon.png",
        "tint_color": "#FA2D48",
        "update_tvos_source": False,
    },
    "infraforge": {
        "bundle": "app.infraforge",
        "min_os": "26.0",
        "display_name": "InfraForge",
        "platform": "ios",
        "release_repo": "jmargocubs/feather-apps",
        "tag_template": "infraforge-v{version}-b{build}",
        "asset_template": "InfraForge-v{version}-b{build}-unsigned.ipa",
        "source_repo": "jmargocubs/infraforge",
        "version_aligned": False,
        "source_name": "InfraForge",
        "subtitle": "Read-only homelab infrastructure monitoring",
        "localized_description": (
            "InfraForge is a native iPhone and iPad dashboard for monitoring "
            "homelab hosts, storage, networking, containers and services. "
            "This unsigned beta requires your own signing setup before install."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/infraforge/icon.png",
        "tint_color": "#22C55E",
        "update_tvos_source": False,
    },
    "hayreel": {
        "bundle": "com.cubbiestream.hayreel",
        "min_os": "18.0",
        "display_name": "HayReel",
        "platform": "ios",
        "release_repo": "jmargocubs/feather-apps",
        "tag_template": "hayreel-ios-v{version}-b{build}",
        "asset_template": "HayReel-iOS-v{version}-b{build}-unsigned.ipa",
        "source_repo": "jmargocubs/CubbieStream",
        "version_aligned": False,
        "source_name": "HayReel",
        "subtitle": "HayReel for iPhone: movies, shows, Live TV and Sports",
        "localized_description": (
            "HayReel is an independent media client for self-hosted libraries, "
            "Live TV and Sports. This unsigned build requires your own signing "
            "setup before installing."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/kyrox/icon.png",
        "tint_color": "#D97706",
        "update_tvos_source": False,
    },
    "hayreel-tvos": {
        "bundle": "com.cubbiestream.hayreel.tvos",
        "min_os": "26.0",
        "display_name": "HayReel",
        "platform": "tvos",
        "release_repo": "jmargocubs/feather-apps",
        "tag_template": "hayreel-tvos-v{version}-b{build}",
        "asset_template": "HayReel-tvOS-v{version}-b{build}-unsigned.ipa",
        "source_repo": "jmargocubs/CubbieStream",
        "version_aligned": False,
        "source_name": "HayReel TV",
        "subtitle": "HayReel for Apple TV: Live TV, guide and Sports",
        "localized_description": (
            "HayReel for Apple TV: self-hosted libraries, Live TV guide and "
            "Sports. This unsigned build requires your own signing setup "
            "before installing."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/kyrox/icon.png",
        "tint_color": "#D97706",
        "update_tvos_source": True,
    },
}

# Retired listings (audit 2026-11-27, approved by Jon). Removed from the catalog
# only: their source code, tags, GitHub releases and historical IPA assets are kept.
# They are deliberately NOT in APPS, so no script, CLI choice or workflow can publish
# them, and validate_source.py / update_source.py refuse any catalog that contains
# one of these bundle IDs. Re-activating one requires an explicit decision and a
# code change here.
RETIRED_APPS = {
    # Kyro Labs Apple TV: experimental tvOS builds on their own bundle ID, beside Kyro Apple TV.
    # Never reuse "kyro-tvos"'s bundle, tag template or listing.
    "kyro-labs-tvos": {
        "bundle": "com.cubbiestream.kyro.tvos.labs",
        "min_os": "26.0",
        "display_name": "Kyro Labs",
        "platform": "tvos",
        "release_repo": "jmargocubs/Kyro",
        "tag_template": "kyro-labs-tvos-v{version}-build{build}-rc1",
        "source_name": "Kyro Labs Apple TV",
        "subtitle": "Experimental Apple TV builds of Kyro (separate install)",
        "localized_description": (
            "Kyro Labs Apple TV is the experimental edition of Kyro for tvOS. It "
            "installs separately from Kyro Apple TV, keeps its own data and "
            "sign-in, and may be less stable. This unsigned beta requires your "
            "own signing and sideloading setup."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/kyro-labs/icon.png",
        "tint_color": "#F59E0B",
        "update_tvos_source": True,
    },
    "kyrox": {
        "bundle": "com.cubbiestream.kyrox",
        "min_os": "18.0",
        "display_name": "Kyro X",
        "platform": "ios",
        "release_repo": "jmargocubs/feather-apps",
        "tag_template": "kyrox-v{version}-b{build}",
        "source_name": "Kyro X",
        "subtitle": "Separate independent Kyro X rebuild (Jellyfin, Silo, IPTV)",
        "localized_description": (
            "Kyro X (independent) is a separate, from-scratch iPhone streaming "
            "client with local profiles, direct Jellyfin and Silo server "
            "integration, IPTV support and a cinematic player. It is a "
            "different app from the main Kyro listing and installs beside it, "
            "even though both may show Kyro X on the Home Screen. This unsigned "
            "beta requires your own signing and sideloading setup."
        ),
        "icon_url": "https://jmargocubs.github.io/feather-apps/assets/kyrox/icon.png",
        "tint_color": "#DC2626",
        "update_tvos_source": False,
    },
}
RETIRED_BUNDLES = frozenset(meta["bundle"] for meta in RETIRED_APPS.values())

# The catalog carries exactly these active listings (audit 2026-11-27).
ACTIVE_BUNDLES = frozenset(meta["bundle"] for meta in APPS.values())
TVOS_SOURCE_BUNDLES = frozenset(
    meta["bundle"] for meta in APPS.values() if meta.get("update_tvos_source")
)


def assert_catalog_allowed(data: dict, *, tvos: bool = False) -> None:
    """Refuse a catalog containing retired or unknown listings."""
    allowed = TVOS_SOURCE_BUNDLES if tvos else ACTIVE_BUNDLES
    for app in data.get("apps", []):
        bundle = app.get("bundleIdentifier")
        if bundle in RETIRED_BUNDLES:
            raise ValueError(f"retired listing {bundle} must not be in the catalog")
        if bundle not in allowed:
            raise ValueError(f"unknown listing {bundle} is not an active catalog app")

APP_IDS = tuple(sorted(APPS))
APP_CHOICE_RE = "^(?:%s)$" % "|".join(APP_IDS)
SOURCE_REPO = "jmargocubs/feather-apps"
SOURCE_URL = "https://jmargocubs.github.io/feather-apps/source.json"
TVOS_SOURCE_URL = "https://jmargocubs.github.io/feather-apps/tvos-source.json"


def bundle_for(app: str) -> str:
    return APPS[app]["bundle"]


def min_os_for(app: str) -> str:
    return APPS[app]["min_os"]


def release_repo_for(app: str) -> str:
    return APPS[app]["release_repo"]


def base_name_for(app: str) -> str:
    """Stable product name used inside docs and as the listing-name stem.

    This is not written into IPA Info.plist; installed app titles stay whatever
    the binary already ships.
    """
    return APPS[app]["source_name"]


def catalog_listing_name(app: str, build: str | int) -> str:
    """Repository listing title for an app and build number."""
    template = APPS[app].get("listing_template")
    if template:
        return template.format(build=str(build))
    return f"{base_name_for(app)}{LISTING_NAME_SEP}{build}"


def parse_catalog_listing_name(name: str) -> tuple[str, str] | None:
    text = str(name or "")
    match = _LISTING_NAME_RE.match(text)
    if match:
        return match.group("base"), match.group("build")
    for meta in APPS.values():
        template = meta.get("listing_template")
        if not template or "{build}" not in template:
            continue
        prefix, _, suffix = template.partition("{build}")
        if text.startswith(prefix) and text.endswith(suffix):
            end = len(text) - len(suffix) if suffix else len(text)
            build = text[len(prefix):end]
            if build:
                return meta["source_name"], build
    return None


def current_listing_name(app: str, versions: list[dict], fallback_build: str | int) -> str:
    """Listing title for the current head row (versions[0]) or fallback build."""
    if versions:
        head_build = versions[0].get("buildVersion", fallback_build)
        return catalog_listing_name(app, head_build)
    return catalog_listing_name(app, fallback_build)


def tag_for(app: str, version: str, build: str) -> str:
    return APPS[app]["tag_template"].format(version=version, build=build)


def download_url_for(app: str, version: str, build: str, asset: str) -> str:
    tag = tag_for(app, version, build)
    repo = release_repo_for(app)
    return f"https://github.com/{repo}/releases/download/{tag}/{asset}"


_MARKETING_VERSION_RE = re.compile(r"^\d+\.\d+(?:\.\d+)*$")
_BUILD_VERSION_RE = re.compile(r"^\d+$")


def assert_independent_version_fields(version: str, build: str | int) -> tuple[str, str]:
    """Validate marketing version and build as independent fields.

    Catalog ``version`` / IPA ``CFBundleShortVersionString`` may be any numeric
    dotted marketing string (for example ``1.0.0`` or ``0.3.0``). Catalog
    ``buildVersion`` / IPA ``CFBundleVersion`` must be decimal digits. The
    marketing patch component is never required to equal the build number.
    Listing titles carry the build via ``App Name — Build N``.
    """
    version_s = str(version).strip()
    build_s = str(build).strip()
    if not _MARKETING_VERSION_RE.fullmatch(version_s):
        raise ValueError(
            f"marketing version must be numeric major.minor[.patch…], got {version!r}"
        )
    if not _BUILD_VERSION_RE.fullmatch(build_s):
        raise ValueError(f"build must be numeric digits, got {build!r}")
    return version_s, build_s


# ---------------------------------------------------------------------------
# Shared release metadata (audit 2026-11-27). Local Mac publishing
# (publish_ipa.py) and every GitHub Actions publish path call publish_ipa.py,
# which takes all of these values from here, so tag, release title/notes, IPA
# asset name, download URL and catalog entry are identical whichever
# environment publishes.
# ---------------------------------------------------------------------------


def asset_name_for(app: str, version: str, build: str | int) -> str:
    """Canonical IPA asset name on the GitHub release (input file name is irrelevant)."""
    return APPS[app]["asset_template"].format(version=version, build=build)


def release_title_for(app: str, version: str, build: str | int) -> str:
    return f"{APPS[app]['display_name']} {version} (Build {build}) Beta"


def release_notes_for(
    app: str,
    version: str,
    build: str | int,
    *,
    size: int,
    sha256: str,
    source_commit: str | None = None,
    extra_notes: str | None = None,
) -> str:
    meta = APPS[app]
    lines = [
        f"Unsigned {meta['platform']} beta for compatible signing apps.",
        "",
        f"- Bundle: `{meta['bundle']}`",
        f"- Version: {version} ({build})",
        f"- Minimum OS: {meta['min_os']}",
        f"- Size: {size} bytes",
        f"- SHA-256: `{sha256}`",
        f"- Catalog listing title: `{catalog_listing_name(app, build)}`",
    ]
    if source_commit:
        lines.append(f"- Source: `{meta['source_repo']}@{source_commit}`")
    lines += [
        "",
        "Re-sign with your own certificate before install. No source code or "
        "signing material is included. The installed app name inside the IPA "
        "is unchanged.",
    ]
    if extra_notes and extra_notes.strip():
        lines += ["", "## Release notes", "", extra_notes.strip()]
    return "\n".join(lines)


def release_target_for(app: str, source_commit: str | None) -> str | None:
    """Tag target commit: only when the source lives in the release repository."""
    meta = APPS[app]
    if source_commit and meta["source_repo"] == meta["release_repo"]:
        return source_commit
    return None


def visible_version(version: str, build: str | int) -> str:
    """major.minor.<build> form (e.g. 1.0.0 + 105 -> 1.0.105)."""
    parts = str(version).split(".")
    return f"{parts[0]}.{parts[1] if len(parts) > 1 else 0}.{build}"


def assert_version_policy(app: str, version: str, build: str | int) -> None:
    """Per-app version rule, enforced identically by local and cloud publishing.

    All apps: numeric marketing version and numeric build (independent fields).
    Kyro X iOS / tvOS additionally require major.minor.<build> (version_aligned),
    which is what their build scripts and cloud builds stamp.
    """
    assert_independent_version_fields(str(version), str(build))
    if APPS[app].get("version_aligned") and str(version) != visible_version(version, build):
        raise ValueError(
            f"{app} requires marketing version major.minor.{build} "
            f"(got {version!r}; expected {visible_version(version, build)!r})"
        )


def main(argv: list[str]) -> int:
    if len(argv) == 1 or argv[1] in {"-h", "--help"}:
        print(
            "usage: apps.py ids|choice-re|json|bundle <app>|minos <app>|repo <app>|"
            "listing-name <app> <build>|tag|asset-name|check-version|release-title <app> <version> <build>|visible-version <version> <build>",
            file=sys.stderr,
        )
        return 2
    cmd = argv[1]
    if cmd == "ids":
        print(" ".join(APP_IDS))
        return 0
    if cmd == "choice-re":
        print(APP_CHOICE_RE)
        return 0
    if cmd == "visible-version" and len(argv) == 4:
        print(visible_version(argv[2], argv[3]))
        return 0
    if cmd in {"asset-name", "check-version", "release-title"} and len(argv) == 5:
        app, version, build = argv[2], argv[3], argv[4]
        if app not in APPS:
            print(f"unknown app: {app}", file=sys.stderr)
            return 1
        if cmd == "asset-name":
            print(asset_name_for(app, version, build))
        elif cmd == "release-title":
            print(release_title_for(app, version, build))
        else:
            try:
                assert_version_policy(app, version, build)
            except ValueError as exc:
                print(exc, file=sys.stderr)
                return 1
            print("version OK")
        return 0
    if cmd == "retired-bundles":
        print(" ".join(sorted(RETIRED_BUNDLES)))
        return 0
    if cmd == "json":
        print(json.dumps(APPS, indent=2, sort_keys=True))
        return 0
    if cmd in {"bundle", "minos", "repo"} and len(argv) == 3:
        app = argv[2]
        if app not in APPS:
            print(f"unknown app: {app}", file=sys.stderr)
            return 1
        if cmd == "bundle":
            print(bundle_for(app))
        elif cmd == "minos":
            print(min_os_for(app))
        else:
            print(release_repo_for(app))
        return 0
    if cmd == "listing-name" and len(argv) == 4:
        app, build = argv[2], argv[3]
        if app not in APPS:
            print(f"unknown app: {app}", file=sys.stderr)
            return 1
        print(catalog_listing_name(app, build))
        return 0
    if cmd == "tag" and len(argv) == 5:
        app, version, build = argv[2], argv[3], argv[4]
        if app not in APPS:
            print(f"unknown app: {app}", file=sys.stderr)
            return 1
        print(tag_for(app, version, build))
        return 0
    print(
        "usage: apps.py ids|choice-re|json|bundle <app>|minos <app>|repo <app>|"
        "listing-name <app> <build>|tag|asset-name|check-version|release-title <app> <version> <build>|visible-version <version> <build>",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
