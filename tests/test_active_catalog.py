#!/usr/bin/env python3
"""Catalog policy: only active apps may publish; iOS Labs is opt-in."""
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from apps import (  # noqa: E402
    ACTIVE_BUNDLES,
    APP_IDS,
    APPS,
    RETIRED_APPS,
    RETIRED_BUNDLES,
    catalog_listing_name,
)

ACTIVE = {
    "com.cubbiestream.kyro": "Kyro X Legacy Migration",
    "com.cubbiestream.kyro.tvos": "Kyro X tvOS",
    "com.cubbiestream.kyro.labs": "Kyro Labs",
    "com.cubbiestream.kyro.rooms": "Kyro X",
    "com.cubbiestream.kyro.tvos.rooms": "Kyro X Rooms TV",
    "com.cubbiestream.kyro.tvos.marquee": "Kyro X TV — Marquee",
    "app.flippy.reader": "Zepzi",
    "com.sunnymeadow.app.beta": "Sunny Meadow",
    "app.infraforge": "InfraForge",
    "app.auris.Auris": "Auris",
    "com.rechord.ios": "ReChord",
    "com.jmargocubs.bitchordpodcasts": "BitChord Podcasts",
    "com.cubbiestream.hayreel": "HayReel",
    "com.cubbiestream.hayreel.tvos": "HayReel TV",
}
# Optional listings may be absent until their first verified publish/sync.
OPTIONAL_CATALOG = {
    "com.cubbiestream.kyro.labs",
    "com.cubbiestream.kyro.rooms",
    "com.cubbiestream.kyro.tvos.rooms",
    "com.cubbiestream.kyro.tvos.marquee",
    "app.infraforge",
    "app.auris.Auris",
    "com.rechord.ios",
    "com.jmargocubs.bitchordpodcasts",
    "com.cubbiestream.hayreel",
    "com.cubbiestream.hayreel.tvos",
}


class ActiveCatalogTests(unittest.TestCase):
    def test_exactly_the_authorized_apps(self):
        self.assertEqual(
            set(APP_IDS),
            {
                "kyro",
                "kyro-tvos",
                "kyro-labs",
                "kyro-rooms",
                "kyro-rooms-tv",
                "kyro-marquee-tv",
                "zepzi",
                "sunnymeadow",
                "infraforge",
                "auris",
                "rechord",
                "bitchord-podcasts",
                "hayreel",
                "hayreel-tvos",
            },
        )
        self.assertEqual(set(ACTIVE_BUNDLES), set(ACTIVE))
        for meta in APPS.values():
            self.assertEqual(meta["source_name"], ACTIVE[meta["bundle"]])

    def test_retired_bundles_are_not_active(self):
        self.assertEqual(
            RETIRED_BUNDLES,
            {"com.cubbiestream.kyro.tvos.labs", "com.cubbiestream.kyrox"},
        )
        self.assertFalse(RETIRED_BUNDLES & ACTIVE_BUNDLES)
        self.assertFalse(set(RETIRED_APPS) & set(APPS))

    def test_committed_catalogs(self):
        src = json.loads((ROOT / "source.json").read_text())
        actual = {a["bundleIdentifier"] for a in src["apps"]}
        self.assertLessEqual(set(ACTIVE) - OPTIONAL_CATALOG, actual)
        self.assertLessEqual(actual, set(ACTIVE))
        by_bundle = {meta["bundle"]: app_id for app_id, meta in APPS.items()}
        for app in src["apps"]:
            app_id = by_bundle[app["bundleIdentifier"]]
            expected = catalog_listing_name(app_id, app["versions"][0]["buildVersion"])
            self.assertEqual(app["name"], expected)
        tv = json.loads((ROOT / "tvos-source.json").read_text())
        tv_bundles = [a["bundleIdentifier"] for a in tv["apps"]]
        self.assertIn("com.cubbiestream.kyro.tvos", tv_bundles)
        self.assertTrue(set(tv_bundles) <= ACTIVE_BUNDLES)

    def test_labs_publication_preserves_non_labs_entries(self):
        src = json.loads((ROOT / "source.json").read_text())
        stable = [a for a in src["apps"] if a["bundleIdentifier"] != APPS["kyro-labs"]["bundle"]]
        src["apps"] = stable
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "source.json"
            path.write_text(json.dumps(src))
            subprocess.run([sys.executable, str(ROOT / "scripts" / "update_source.py"), "--source",
                            str(path), "--allow-create", "--app", "kyro-labs", "--version", "1.0.167",
                            "--build", "167", "--size", "1", "--tag",
                            "kyro-labs-ios-v1.0.167-build167-rc1", "--asset",
                            "Kyro-Labs-iOS-v1.0.167-Build167-Unsigned.ipa"], check=True, capture_output=True)
            after = json.loads(path.read_text())
            self.assertEqual(stable, [a for a in after["apps"]
                                      if a["bundleIdentifier"] != APPS["kyro-labs"]["bundle"]])
            self.assertEqual(next(a for a in after["apps"] if a["bundleIdentifier"] == APPS["kyro-labs"]["bundle"])["name"],
                             "Kyro Labs — Build 167")

    def test_retired_listing_cannot_be_written_back(self):
        src = json.loads((ROOT / "source.json").read_text())
        src["apps"].append({"name": "Kyro X — Build 99", "bundleIdentifier": "com.cubbiestream.kyrox",
                            "versions": [{"version": "1.0", "buildVersion": "99",
                                          "downloadURL": "https://example.invalid/x.ipa", "size": 1}]})
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "source.json"
            path.write_text(json.dumps(src))
            v = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_source.py"), str(path)],
                               capture_output=True, text=True)
            self.assertNotEqual(v.returncode, 0)
            self.assertIn("retired listing", v.stdout + v.stderr)
            u = subprocess.run([sys.executable, str(ROOT / "scripts" / "update_source.py"), "--source",
                                str(path), "--refresh-listing-names"], capture_output=True, text=True)
            self.assertNotEqual(u.returncode, 0)
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "update_source.py"), "--source",
                                str(path), "--app", "kyrox", "--version", "1.0", "--build", "100",
                                "--size", "1", "--tag", "t", "--asset", "a.ipa"], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
