"""Slate Proton is its own package now (packages/slate-proton: GE-Proton
built by Slate, with Steam's bridge); slate-gaming brings it and no longer
ships the first Slate Proton, a launcher on slate-wine."""
import pathlib
import re

import pytest

BASE = pathlib.Path(__file__).resolve().parents[3]


def gaming_stanza():
    control = (BASE / "debian/control").read_text()
    return re.search(r"^Package: slate-gaming\n(.*?)(?=^Package: )", control, re.S | re.M).group(1)


def test_slate_gaming_brings_slate_proton():
    depends = re.search(r"^Depends:(.*?)(?=^\S)", gaming_stanza(), re.S | re.M).group(1)
    assert re.search(r"(^|[\s,])slate-proton\s*,", depends)


def test_slate_gaming_no_longer_ships_the_launcher():
    paths = (BASE / "debian/slate-release-paths").read_text()
    lines = [l for l in paths.splitlines() if l.startswith("slate-gaming ")]
    assert not [l for l in lines if "compatibilitytools.d/slate-proton" in l or "slate-proton-setup" in l]
    assert not (BASE / "release/proton/proton").exists()


def test_slate_proton_takes_over_the_launcher_s_files():
    # slate-base is built alone (the image copies one package per build dir):
    # the sibling package is only there in the full source tree, where
    # tests/test_proton_in_image.sh and this test run together.
    sibling = BASE.parent / "slate-proton/debian/control"
    if not sibling.exists():
        pytest.skip("packages/slate-proton is not beside slate-base in this build tree")
    control = sibling.read_text()
    assert "\nReplaces: slate-gaming\n" in control and "Breaks:" not in control
