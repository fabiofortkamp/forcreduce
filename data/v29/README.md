# FORC families of packing v29

The input data of ForcReduce: the FORC families of the ten 4 wt.% drawings
of packing `packings-v29-piston`, simulated with constants v8 and a
coercivity gain (`HcGainFactor`) of 1.60.

## Source

The files are copied byte for byte from the archive
`data/sims/packings-v29-piston.tar` (56 GB) of the dataset

> Fortkamp, F. P., Insinga, A. R., and Bjørk, R. *Dataset for Improving
> properties of packings of magnetic nanoparticles beyond their
> single-particle limits.* Technical University of Denmark, 2026.
> [doi:10.11583/DTU.32346333](https://doi.org/10.11583/DTU.32346333)

published with the paper

> Fortkamp, F. P., Insinga, A. R., Valentin, J. L., Christensen, M., and
> Bjørk, R. *Improving properties of packings of magnetic nanoparticles
> beyond their single-particle limits.* Journal of Magnetism and Magnetic
> Materials 659 (2026).
> [doi:10.1016/j.jmmm.2026.174670](https://doi.org/10.1016/j.jmmm.2026.174670)

The data is licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); cite the
dataset above when reusing it.

[`scripts/fetch_v29_data.py`](../../scripts/fetch_v29_data.py) downloads
the files again with HTTP range requests into the archive and checks each
against its recorded sha256. It needs only the Python standard library:

```sh
python scripts/fetch_v29_data.py
```

## File naming

```
forc_4_<DRAWING>_cutoff_15.00_cutoff_direction_x_HcGainFactor_1.60_constants-v8.json.gz
```

- `4`: the mass fraction of the smaller particles, in percent;
- `<DRAWING>`: the drawing, 1 to 10;
- `cutoff_15.00_cutoff_direction_x`: 15 % of the packing cut off along x
  before the simulation;
- `HcGainFactor_1.60`: the coercivity of the smaller particles multiplied
  by 1.60;
- `constants-v8`: the numerical and magnetic constants of the simulation.

## Contents

Each file is gzip-compressed JSON with three fields:

| Field | Contents |
|---|---|
| `parameters` | the simulation: packing, mass fraction, drawing, cutoff, gain, constants, lattice strides, reversal-field range, smoothing factor, and `failedReversalIndices` (empty in all ten files) |
| `diagram` | the FORC family: `Hr` (40 reversal fields, descending), `H` (80 measurement fields, ascending) and `M` (40 × 80); cells with H < Hr are not measured and hold `null` |
| `distribution` | the FORC distribution computed by the original MATLAB code on the same lattice: `Hr`, `H`, `rho` (40 × 80) and its `SmoothingFactor` (3) |

The `diagram` is what the original code calls a FORC diagram; in
ForcReduce it is a FORC family (see [`GLOSSARY.md`](../../GLOSSARY.md)).

## Units

| Quantity | Unit |
|---|---|
| reversal field `Hr`, measurement field `H` | A/m |
| magnetization `M` (volume average over the packing) | A/m |
| FORC distribution `rho` = −½ ∂²M/∂Hr∂H | m/A |

## What is left out

The archive also holds a FORC simulation with constants v10. It is left out: it
uses a different lattice of reversal and measurement fields, so it cannot
be averaged with the ten v8 drawings, and some of its reversal curves
failed. See [ADR 0001](../../docs/adr/0001-reduce-published-forc-data.md).
