# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026 Fábio P. Fortkamp

"""The committed FORC families of packing v29 are complete and readable."""

import gzip
import hashlib
import json
from pathlib import Path
from types import ModuleType

import pytest

DATA = Path(__file__).parents[1] / 'data' / 'v29'
DRAWINGS = range(1, 11)


def data_file(script: ModuleType, drawing: int) -> Path:
    return DATA / Path(script.member_name(drawing)).name


def test_ten_drawings_are_recorded(fetch_v29_data: ModuleType) -> None:
    assert sorted(fetch_v29_data.RECORDED) == list(DRAWINGS)


@pytest.mark.parametrize('drawing', DRAWINGS)
def test_data_file_matches_its_recorded_checksum(
    fetch_v29_data: ModuleType, drawing: int
) -> None:
    _, sha256 = fetch_v29_data.RECORDED[drawing]
    content = data_file(fetch_v29_data, drawing).read_bytes()
    assert hashlib.sha256(content).hexdigest() == sha256


@pytest.mark.parametrize('drawing', DRAWINGS)
def test_data_file_parses_as_forc_family_of_its_drawing(
    fetch_v29_data: ModuleType, drawing: int
) -> None:
    raw = data_file(fetch_v29_data, drawing).read_bytes()
    content = json.loads(gzip.decompress(raw))
    assert content['parameters']['drawing'] == drawing
    assert content['parameters']['massFractionPercent'] == 4
    assert content['parameters']['constantsID'] == 'v8'
    assert content['parameters']['HcGainFactor'] == 1.6
    assert len(content['diagram']['M']) == 40
    assert len(content['diagram']['M'][0]) == 80
