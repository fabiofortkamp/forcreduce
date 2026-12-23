# Reduce the published FORC data instead of re-simulating

ForcReduce takes its input from the FORC families published with the
METEOR I paper (dataset doi:10.11583/DTU.32346333), produced by the
original MATLAB dipole simulation, and does not ship a forward model of its
own. A new Stoner–Wohlfarth model in Python was the alternative: fully
self-contained, but without the dipole interactions it would produce only
the textbook FORC distribution, and adding them back would spend the
project's time on physics rather than on the reduction. The published data
also carries the MATLAB FORC distribution for every drawing, which gives
the reduction a reference to be tested against.

## Consequences

- The data is fetched by HTTP range requests from a 56 GB archive, so only
  the files needed (about 400 KB) are downloaded and committed.
- Only the 4 wt.% packings have FORC data (ten drawings); a pure-packing
  comparison is not possible with FORC.
- The run with constants v10 uses a different lattice and has failed
  reversals; it is left out.
