# Glossary

**Reversal curve**
: The magnetization M of a packing measured along one minor loop: starting
  from saturation, the field is lowered to a reversal field Hr, then raised
  again while M is recorded at measurement fields H ≥ Hr.
  _Avoid_: minor loop, FORC (for a single curve).

**FORC family**
: All reversal curves of one drawing, M(Hr, H), on a lattice of reversal
  fields and measurement fields. Cells with H < Hr are not measured.
  _Avoid_: FORC diagram (the name the original MATLAB code uses for this).

**FORC distribution**
: ρ(Hr, H) = −½ ∂²M/∂Hr∂H, computed from a FORC family. It reads as the
  density of switching events; its spread along Hc = (H − Hr)/2 is the
  spread of coercivities and its spread along Hu = (H + Hr)/2 is the spread
  of interaction fields.
  _Avoid_: FORC diagram.

**FORC diagram**
: The plot of a FORC distribution in the (Hc, Hu) plane. Only ever a figure,
  never a data object.

**Smoothing factor**
: The half-width, in lattice points, of the window used to fit the FORC
  family locally when computing the FORC distribution. Larger values give a
  smoother and blunter distribution.
  _Avoid_: SF (in prose).

**Packing**
: A container filled with magnetic particles, simulated as a whole.

**Drawing**
: One independent random packing for a given mass fraction. The data has ten
  drawings at 4 wt.%.
  _Avoid_: sample, run, realization.

**Mass fraction**
: The fraction, by mass, of the smaller particles in a packing.
