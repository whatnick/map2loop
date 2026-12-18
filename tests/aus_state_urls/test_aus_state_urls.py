"""Australian state presets: every URL names a served layer (live, opt-in).

The Loop3D GeoServer renamed its layers after v3.3.1 and every preset broke
silently. These tests hit the server, so they only run with
MAP2LOOP_LIVE_WFS=1 (CI without network keeps skipping them).
"""

import json
import os
import re
import urllib.request

import pytest

from map2loop.aus_state_urls import AustraliaStateUrls

LIVE = os.environ.get("MAP2LOOP_LIVE_WFS") == "1"
TABLES = ("aus_geology_urls", "aus_structure_urls", "aus_fault_urls", "aus_fold_urls", "aus_mindep_loopdata")
# Presets with no served replacement yet; expected to fail until the server provides them.
KNOWN_MISSING = {"QLD:qld_geol_asud", "VIC:mindeps_2018_28350"}


def _urls():
    for table in TABLES:
        for state, url in getattr(AustraliaStateUrls, table).items():
            if url:
                yield table, state, url


def _type_name(url):
    return re.search(r"typeName=([^&]+)", url).group(1)


def test_config_files_are_valid_json():
    for state, path in AustraliaStateUrls.aus_config_urls.items():
        if path:
            with open(path) as fh:
                json.load(fh)


@pytest.mark.skipif(not LIVE, reason="needs the Loop3D GeoServer; set MAP2LOOP_LIVE_WFS=1")
@pytest.mark.parametrize("table,state,url", list(_urls()), ids=lambda v: v if isinstance(v, str) and len(v) < 30 else None)
def test_preset_layer_is_served(table, state, url):
    name = _type_name(url)
    if name in KNOWN_MISSING:
        pytest.xfail(f"{name}: no served replacement yet")
    caps_url = re.sub(r"/geoserver/.*", "/geoserver/wfs?service=WFS&version=1.1.0&request=GetCapabilities", url)
    with urllib.request.urlopen(caps_url, timeout=60) as r:
        served = set(re.findall(r"<Name>([^<]+)</Name>", r.read().decode()))
    assert name in served, f"{table}[{state}]: {name} is not served"
