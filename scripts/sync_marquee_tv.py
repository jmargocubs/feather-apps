"""Import verified Marquee TV prereleases without a cross-repository write token."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from apps import APPS, assert_catalog_allowed, catalog_listing_name

META = APPS["kyro-marquee-tv"]
BUNDLE = META["bundle"]
REPO = META["release_repo"]
TAG = re.compile(r"kyro-tvos-marquee-v([0-9]+\.[0-9]+\.[0-9]+)-build([1-9][0-9]*)")
PATHS = (Path("source.json"), Path("tvos-source.json"))
# Existing and future releases must retain the build-verified source lineage.
BASE = "ef0bb40ae502074b6e604eb1a13cb9887be96af8"


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True).strip()


def verify_release(release, match, directory):
    version, build = match.groups()
    tag = release["tag_name"]
    asset_name = META["asset_template"].format(version=version, build=build)
    asset, = [a for a in release["assets"] if a["name"] == asset_name]
    url = f"https://github.com/{REPO}/releases/download/{tag}/{asset_name}"
    sha = (asset.get("digest") or "").removeprefix("sha256:")
    if asset["browser_download_url"] != url or not re.fullmatch(r"[0-9a-f]{64}", sha):
        raise ValueError(f"Unexpected release URL or digest: {tag}")
    source = gh("api", f"repos/{REPO}/commits/{tag}", "--jq", ".sha")
    ancestry = gh("api", f"repos/{REPO}/compare/{BASE}...{source}", "--jq", ".status")
    if ancestry != "ahead":
        raise ValueError(f"Unexpected source lineage: {tag}")
    gh("release", "download", tag, "-R", REPO, "-p", asset_name, "-p", "BUILD-INFO.txt", "-D", directory)
    info = (Path(directory) / "BUILD-INFO.txt").read_text().splitlines()
    if f"Source: {source}" not in info or f"SHA-256: {sha}" not in info:
        raise ValueError(f"Source or checksum mismatch: {tag}")
    ipa = str(Path(directory) / asset_name)
    for script, args in (
        ("verify_file.py", ["--sha256", sha, "--size", str(asset["size"])]),
        ("validate_ipa.py", ["--bundle", BUNDLE, "--version", version, "--build", build, "--minos", "26.0"]),
        ("scan_ipa.py", []),
    ):
        subprocess.run([sys.executable, f"scripts/{script}", ipa, *args], check=True)
    return {"version": version, "buildVersion": build, "date": release["published_at"][:10],
            "downloadURL": url, "size": asset["size"], "minOSVersion": "26.0", "sha256": sha}


def update(data, version):
    matches = [app for app in data["apps"] if app["bundleIdentifier"] == BUNDLE]
    if len(matches) > 1:
        raise ValueError("Duplicate Marquee TV entries")
    if matches:
        app = matches[0]
    else:
        app = {"bundleIdentifier": BUNDLE, "developerName": "jmargocubs",
               "subtitle": META["subtitle"], "localizedDescription": META["localized_description"],
               "iconURL": META["icon_url"], "tintColor": META["tint_color"], "versions": []}
        data["apps"].append(app)
    rows = app["versions"]
    build = int(version["buildVersion"])
    if any(int(row["buildVersion"]) > build for row in rows):
        raise ValueError("Refusing to downgrade Marquee TV")
    same_build = [row for row in rows if int(row["buildVersion"]) == build]
    if same_build and same_build != [version]:
        raise ValueError("Refusing to overwrite a different Marquee TV build")
    if not same_build:
        rows.insert(0, version)
    app.update(name=catalog_listing_name("kyro-marquee-tv", build), size=version["size"])


def main():
    catalogs = [json.loads(path.read_text()) for path in PATHS]
    releases = json.loads(gh("api", f"repos/{REPO}/releases?per_page=100"))
    candidates = [(match, row) for row in releases
                  if row["prerelease"] and not row["draft"]
                  and (match := TAG.fullmatch(row["tag_name"]))]
    if not candidates:
        # Nothing is published until the first Marquee release exists.
        print("No Marquee TV prerelease yet")
        return
    match, release = max(candidates, key=lambda pair: int(pair[0][2]))
    if sum(other[2] == match[2] for other, _ in candidates) != 1:
        raise SystemExit("Ambiguous Marquee TV build number")
    build = match[2]
    if all(any(app["bundleIdentifier"] == BUNDLE and app["versions"]
               and app["versions"][0]["buildVersion"] == build
               and app["name"] == catalog_listing_name("kyro-marquee-tv", build)
               for app in data["apps"]) for data in catalogs):
        return
    with tempfile.TemporaryDirectory(prefix="marquee-tv-") as directory:
        version = verify_release(release, match, directory)
    for index, data in enumerate(catalogs):
        update(data, version)
        assert_catalog_allowed(data, tvos=index == 1)
    for path, data in zip(PATHS, catalogs):
        path.write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main()
