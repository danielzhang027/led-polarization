# How much light escapes a deep-UV LED?

If a chip emits equal amounts of two polarizations, will equal amounts make it through the lens? For the thin bonded interface in this study, **only 17.6% of the light that escapes is transverse magnetic (TM)**. The other 82.4% is transverse electric (TE).

![Total extraction and the TM share plotted against the source mix for three lens interfaces. The thin bond extracts 5.605% overall when the source is split equally.](extraction.png)

## Reproduce the result

The calculation and tests use the Python 3.10+ standard library. From the repository root, run

```sh
python3 extraction.py --tm 0.5
python3 -m unittest -v
```

| Lens interface | TE efficiency | TM efficiency | Total extraction at 50/50 | TM share of output at 50/50 | Source TM needed for a 50/50 output |
| --- | ---: | ---: | ---: | ---: | ---: |
| Air gap | 3.96% | 0.49% | 2.225% | 11.0% | 89.0% |
| Thick resin | 7.20% | 1.35% | 4.275% | 15.8% | 84.2% |
| Thin bond | 9.24% | 1.97% | 5.605% | 17.6% | 82.4% |

For the thin bond, start with 100 units of light split evenly between TE and TM. Of the 50 TE units, 4.62 get through. Of the 50 TM units, 0.985 get through. So the total extraction is 5.605 units, and TM's share is `0.985 / 5.605 ≈ 17.6%`.

## Change the source mix

```sh
python3 extraction.py --tm 0.71
python3 extraction.py --sweep > sweep.csv
```

The first command sets the input to 71% TM. The second exports 101 source mixtures for each of the three interfaces. All numeric CSV fields are fractions from 0 to 1. The chart can be regenerated separately with `python3 plot.py` in an environment with Matplotlib 3.10.

## Model and scope

The two polarizations contribute independently. For a source TM fraction `p`, the total extracted fraction is `(1 - p) × TE + p × TM`. The TM share of that output is `p × TM / total`. Setting the TE and TM contributions equal gives the required source fraction `TE / (TE + TM)`.

This calculation holds each interface's efficiencies fixed. It covers the die–lens interface only. Cavity reflection and the full device would require additional information. The tests check known values, pure and symmetric sources, equal-output conditions, invalid inputs and the CSV sweep.

## Origin

The six efficiencies come from Figure 1 of [Kang et al., Chinese Journal of Luminescence 46, 553–564 (2025)](https://doi.org/10.37188/CJL.20240321).

I co-authored an abstract on light extraction in deep-UV LEDs that was accepted by the 2026 IEEE Photonics Benelux Symposium. We reanalyzed published simulations. This AI-assisted Python demo reproduces the interface calculation using the published values above.
