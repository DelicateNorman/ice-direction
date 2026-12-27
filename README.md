# Measuring ice-flow direction and recovering thickness

[Question and analysis](proof.pdf) · [Source](proof.md) · [Interval bounds](bounds.py) · [Independent flow integration](transport.py) · [Development excerpts](development.jsonl)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers including supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with the search, analysis, programming, checks and writing.

Section 3 asks for the sharp constants at a critical relative accuracy of three surface observables in a fixed dimensionless steady shallow-ice model. The observables are elevation, speed and direction, with **pairwise** errors. The flux prescribed across the inlet is exact. We give order estimates and an explicit lower bound for review. We do not establish a limiting sharp constant. In particular (14) is a lower bound and the change of slope in that bound need not be a feature of the exact answer.

## Reproduce from this directory

Tested on Python 3.12.3 with assertions enabled:

~~~sh
python3 -m pip install python-flint==0.9.0 numpy==2.5.5 scipy==1.18.1 sympy==1.14.0
python3 -B bounds.py
OPENBLAS_NUM_THREADS=1 python3 -B transport.py
~~~

* The interval program uses Arb at 192 bits for m = 8, 32, 128 and 512. It tests the whole domain rather than sampling it. It encloses the physical root between two shifted values of the local maximum abscissa. Then it bounds both reconstructed fields and their spatial gradients. Section 16 reports upper bounds and intervals for the outlet thickness difference divided by the length parameter. The first attempt lost the sign at high frequencies because direct evaluation over an interval did not exploit the quadratic scale of cosh(z) − 1. The final program uses the half-argument identity. Tripling the ripple amplitude must fail the bracket.
* The second program follows streamlines and their Jacobians, then solves for thickness using the original flux law with slip recovered from speed. It checks both signs and compares the resulting scaled differences to the same range. The reported number 352 per frequency and sign is the number of samples (32 trajectories at 11 stations), not 352 independent initial conditions. The symbolic checks cover mass conservation, the straight-flow expansion and a reversed transverse flux. The transport integration is a numerical control, not an interval certificate or a computation of the desired optimum.

Rebuild the PDF with Pandoc, TeX Live, newtx and sourcesanspro:

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~

## Provenance

Section 18 identifies the source equations and distinguishes cases of prior work. On 27 December 2026 UTC we searched arXiv, OpenAlex, DataCite, Crossref, the public Physics Commons entries and GitHub issues. We did not find a prior answer to the proposed sharp crossover problem. The [development excerpts](development.jsonl) include original public model updates in Chinese, the section drafts and [13 timestamped checks](trace.jsonl), including the inconclusive interval test. These are selected records, not a full session. The final TeX places the tag for (5) outside the aligned environment. In the excerpts, d27icp0 and d27icp1 denote the McGeorge et al. preprints [2] and [1]; d27ice-0, d27icc-6 and d27icd-0 denote Ockenden et al., Cheng et al. and Schelpe–Gudmundsson respectively.

Text and data: CC BY 4.0. Code: Apache-2.0.
