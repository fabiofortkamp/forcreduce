# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026 Fábio P. Fortkamp

"""Fetch the FORC families of the v29 packing from the published dataset.

The dataset (doi:10.11583/DTU.32346333) ships the simulation outputs of the
packing ``packings-v29-piston`` as one plain, uncompressed tar of 56 GB. Its
members are stored contiguously, so each FORC family is one byte range of
the archive, fetched with an HTTP range request: only the ten files, about
400 KB, are ever downloaded.

Usage, from the repository root::

    python scripts/fetch_v29_data.py            # download into data/v29/
    python scripts/fetch_v29_data.py --locate   # regenerate RECORDED

Only the Python standard library is needed.
"""

import argparse
import hashlib
import io
import re
import tarfile
import urllib.request
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path

ARCHIVE_URL = 'https://ndownloader.figshare.com/files/70851186'
"""``packings-v29-piston.tar`` of the dataset; redirects to a signed URL."""
ARCHIVE_SIZE = 56_736_776_704
DRAWINGS = range(1, 11)
DEST = Path(__file__).parents[1] / 'data' / 'v29'

Fetch = Callable[[int, int], bytes]
"""Returns the bytes ``start:stop`` of the archive."""


class ChecksumError(Exception):
    """Downloaded bytes differ from the recorded checksum."""


@dataclass(frozen=True)
class Member:
    """Where a member's content sits in the archive."""

    offset: int
    size: int


class ArchiveReader(io.RawIOBase):
    """A seekable, read-only view of a remote archive.

    Each read that leaves the cached block fetches a new block of at least
    ``block`` bytes, so walking the tar headers costs one request per member
    rather than one per header.
    """

    def __init__(self, fetch: Fetch, size: int, block: int) -> None:
        self._fetch = fetch
        self._size = size
        self._block = block
        self._pos = 0
        self._cache_start = 0
        self._cache = b''

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def tell(self) -> int:
        return self._pos

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        origin = {io.SEEK_SET: 0, io.SEEK_CUR: self._pos, io.SEEK_END: self._size}
        self._pos = origin[whence] + offset
        return self._pos

    def readinto(self, buffer: memoryview) -> int:  # type: ignore[override]
        # Fill the whole buffer: tarfile reads a header in one call and takes
        # a short read for the end of the archive.
        view = memoryview(buffer).cast('B')
        filled = 0
        while filled < len(view) and self._pos < self._size:
            chunk = self._read_cached(len(view) - filled)
            view[filled : filled + len(chunk)] = chunk
            filled += len(chunk)
            self._pos += len(chunk)
        return filled

    def _read_cached(self, wanted: int) -> bytes:
        start = self._pos - self._cache_start
        if not 0 <= start < len(self._cache):
            stop = min(self._pos + max(wanted, self._block), self._size)
            self._cache = self._fetch(self._pos, stop)
            self._cache_start = self._pos
            start = 0
        return self._cache[start : start + wanted]


def locate(
    fetch: Fetch, size: int, names: Iterable[str], block: int = 64 * 1024
) -> dict[str, Member]:
    """Walk the tar headers until every member in ``names`` is found."""
    wanted = set(names)
    found: dict[str, Member] = {}
    reader = ArchiveReader(fetch, size, block)
    with tarfile.open(fileobj=reader, mode='r:') as tar:
        for info in tar:
            if info.name in wanted:
                found[info.name] = Member(info.offset_data, info.size)
                if len(found) == len(wanted):
                    break
    return found


def download(fetch: Fetch, member: Member, sha256: str) -> bytes:
    """Fetch one member's content and check it against its recorded checksum."""
    content = fetch(member.offset, member.offset + member.size)
    actual = hashlib.sha256(content).hexdigest()
    if actual != sha256:
        raise ChecksumError(f'expected sha256 {sha256}, got {actual}')
    return content


def member_name(drawing: int) -> str:
    """The archive member holding the FORC family of one 4 wt.% drawing."""
    return (
        f'packings-v29-piston/forc_4_{drawing}_cutoff_15.00_cutoff_direction_x_'
        'HcGainFactor_1.60_constants-v8.json.gz'
    )


# Where each member sits in the archive, and its sha256. Produced by
# `python scripts/fetch_v29_data.py --locate` on 2026-12-23: it walked the
# tar headers of the archive through range requests (about one request per
# member) until it had found all ten members, then downloaded each one to
# hash it. `offset` is the first byte of the member's content, after its tar
# and pax headers.
RECORDED: dict[int, tuple[Member, str]] = {
    1: (
        Member(47934661632, 40309),
        '689fd334c87beda24cde9484730eb136efec69b624a6331f9cd3664dc1f944a1',
    ),
    2: (
        Member(3814249472, 40399),
        'c1d22b3881dc1f0778a437eaeca6ea538915a7a8f430c43eae4c5e07809cda3c',
    ),
    3: (
        Member(18688401920, 40619),
        '53e9ce369be1b92558f377f086737ab235ae9ce6bf068b25baafe18ae384cd91',
    ),
    4: (
        Member(11643472896, 40146),
        'c7d3a7c4b04e047de9334a41d5c62e4f03bc91a3575a633065d6bfffcf627b31',
    ),
    5: (
        Member(25245561856, 40546),
        '0cb7721b5c1c157504eec94303de9546b7e9a89d219cbd938f3674f2532628f7',
    ),
    6: (
        Member(42184277504, 40420),
        '58de3f1477b536b184a130a4bc48c933867fc9d4d8f04d392cb137aba6381718',
    ),
    7: (
        Member(55482042368, 40664),
        '0593527974db60c2c32839610d6acdfb07aa9def42113db1bfc6fd2159966ec3',
    ),
    8: (
        Member(26026469888, 40419),
        '6a75082d11dc84eb750087929a7277434bcf6f7d241709f36ff9a0ee44dbec28',
    ),
    9: (
        Member(10958978560, 40595),
        '9fbc4dad7eadbe0d6ef4d3ad7dd2e8143ac91f51dc153c8015f60f4ba461e301',
    ),
    10: (
        Member(26749988352, 40644),
        '8da643f66a51415bd608bf76c938dd2dd618cb5006ac03ac62d63f86da697a64',
    ),
}


def http_fetch(url: str, size: int) -> Fetch:
    """A Fetch over HTTP range requests, checking the archive's total size."""

    def fetch(start: int, stop: int) -> bytes:
        request = urllib.request.Request(  # noqa: S310 (fixed https URL)
            url, headers={'Range': f'bytes={start}-{stop - 1}'}
        )
        with urllib.request.urlopen(request) as response:  # noqa: S310
            content_range = response.headers.get('Content-Range', '')
            match = re.fullmatch(r'bytes \d+-\d+/(\d+)', content_range)
            if response.status != 206 or match is None:
                raise OSError(f'server ignored the range request: {content_range!r}')
            if int(match[1]) != size:
                raise OSError(f'archive is {match[1]} bytes, expected {size}')
            content: bytes = response.read()
        if len(content) != stop - start:
            raise OSError(f'got {len(content)} bytes, expected {stop - start}')
        return content

    return fetch


def fetch_all(fetch: Fetch, dest: Path) -> None:
    """Download and verify every recorded FORC family into ``dest``."""
    dest.mkdir(parents=True, exist_ok=True)
    for drawing, (member, sha256) in RECORDED.items():
        path = dest / Path(member_name(drawing)).name
        path.write_bytes(download(fetch, member, sha256))
        print(f'{path.name}: {member.size} bytes, sha256 ok')


def print_recorded(fetch: Fetch) -> None:
    """Locate the ten members and print them in the form of RECORDED."""
    names = {member_name(d): d for d in DRAWINGS}
    found = locate(fetch, ARCHIVE_SIZE, names)
    print('RECORDED: dict[int, tuple[Member, str]] = {')
    for name, drawing in sorted(names.items(), key=lambda item: item[1]):
        member = found[name]
        content = fetch(member.offset, member.offset + member.size)
        sha256 = hashlib.sha256(content).hexdigest()
        entry = f'(Member({member.offset}, {member.size}), {sha256!r})'
        print(f'    {drawing}: {entry},')
    print('}')


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        '--locate',
        action='store_true',
        help='walk the archive to find the members and print RECORDED',
    )
    args = parser.parse_args()
    fetch = http_fetch(ARCHIVE_URL, ARCHIVE_SIZE)
    if args.locate:
        print_recorded(fetch)
    else:
        fetch_all(fetch, DEST)


if __name__ == '__main__':
    main()
