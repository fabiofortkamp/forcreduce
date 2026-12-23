[![License: BSD 3-Clause](https://img.shields.io/badge/License-BSD%203--Clause-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

# ForcReduce

Reduce first-order reversal curve (FORC) data of magnetic nanoparticle
packings with [Scipp](https://scipp.github.io),
[Sciline](https://scipp.github.io/sciline) and
[Plopp](https://scipp.github.io/plopp).

The input is the simulated FORC data of ten random packings of strontium
hexaferrite particles, published with the paper *Improving properties of
packings of magnetic nanoparticles beyond their single-particle limits*
(Fortkamp et al., JMMM 2026). ForcReduce turns each packing's FORC family
into a FORC distribution, combines the ten packings into a mean distribution
with its standard error, and checks the result against the distributions
computed by the original MATLAB code.

Documentation: <https://fabiofortkamp.github.io/forcreduce>

## Status

Work in progress (December 2026 – January 2027).

## How this repository was made

- **Fábio P. Fortkamp** wrote the reduction code: the Sciline providers, the
  FORC distribution and the reduction over packings, and their tests.
- **Claude Code** (an AI coding agent) scaffolded the infrastructure under
  his direction: the project setup from
  [`scipp/copier_template`](https://github.com/scipp/copier_template), the
  data-fetch script, CI and the documentation build.

The words used for the domain are defined in [`GLOSSARY.md`](GLOSSARY.md);
design decisions are recorded in [`docs/adr/`](docs/adr/).

## Data

The data comes from the dataset
[doi:10.11583/DTU.32346333](https://doi.org/10.11583/DTU.32346333)
(Fortkamp, Insinga and Bjørk, Technical University of Denmark, 2026),
licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The ten FORC families used here are committed in [`data/v29/`](data/v29/),
whose README describes them; `python scripts/fetch_v29_data.py` downloads
them again from the dataset with HTTP range requests and checks their
checksums.

## Development

The project follows the Scipp project template: `tox` runs the tests
(`tox`), the docs (`tox -e docs`), static analysis (`tox -e static`) and
type checks (`tox -e mypy`). After changing dependencies in
`pyproject.toml`, run `tox -e deps` to update the pinned requirement files.
