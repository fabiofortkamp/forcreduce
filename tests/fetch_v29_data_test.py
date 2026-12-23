# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026 Fábio P. Fortkamp

"""Tests of the data-fetch script, against an in-memory tar instead of the
published archive."""

import io
import tarfile
from types import ModuleType

import pytest

# Longer than the 100 characters a plain tar header holds, like the real
# member names, so the archive needs pax headers.
LONG_NAME = (
    'packings-v29-piston/forc_4_7_cutoff_15.00_cutoff_direction_x_'
    'HcGainFactor_1.60_constants-v8.json.gz'
)


def make_archive(members: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode='w', format=tarfile.PAX_FORMAT) as tar:
        for name, content in members.items():
            info = tarfile.TarInfo(name)
            info.size = len(content)
            tar.addfile(info, io.BytesIO(content))
    return buffer.getvalue()


class CountingFetch:
    """Serves byte ranges of an archive held in memory, counting requests."""

    def __init__(self, archive: bytes) -> None:
        self.archive = archive
        self.requests = 0

    def __call__(self, start: int, stop: int) -> bytes:
        self.requests += 1
        return self.archive[start:stop]


def test_locate_finds_offset_and_size_of_each_wanted_member(
    fetch_v29_data: ModuleType,
) -> None:
    wanted = b'{"forc": 7}'
    archive = make_archive(
        {
            'packings-v29-piston/other.json.gz': b'x' * 5000,
            LONG_NAME: wanted,
            'packings-v29-piston/after.json.gz': b'y' * 3000,
        }
    )
    fetch = CountingFetch(archive)

    found = fetch_v29_data.locate(fetch, len(archive), {LONG_NAME}, block=1024)

    member = found[LONG_NAME]
    assert archive[member.offset : member.offset + member.size] == wanted


def test_download_returns_member_content_when_checksum_matches(
    fetch_v29_data: ModuleType,
) -> None:
    content = b'{"forc": 7}'
    archive = make_archive({LONG_NAME: content})
    member = fetch_v29_data.locate(CountingFetch(archive), len(archive), {LONG_NAME})[
        LONG_NAME
    ]
    # sha256 of b'{"forc": 7}', computed once with `shasum -a 256`.
    checksum = '2af2bbae759137cbbc74999c8abe21f8e459d3f1de40ec847f4bf39968160899'

    fetch = CountingFetch(archive)
    assert fetch_v29_data.download(fetch, member, checksum) == content
    assert fetch.requests == 1


def test_download_refuses_content_whose_checksum_differs(
    fetch_v29_data: ModuleType,
) -> None:
    archive = make_archive({LONG_NAME: b'{"forc": 7}'})
    member = fetch_v29_data.locate(CountingFetch(archive), len(archive), {LONG_NAME})[
        LONG_NAME
    ]

    with pytest.raises(fetch_v29_data.ChecksumError):
        fetch_v29_data.download(CountingFetch(archive), member, '0' * 64)
