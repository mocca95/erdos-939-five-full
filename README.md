# Erdős 939 · Primitive sums of three 5-full numbers

**Partial result for external review.** Tony Montero Canete, 23 December 2026.

Is the number of positive solutions of $a+b+c=d$ finite if $\gcd(a,b,c)=1$ and every prime dividing any one of the four integers divides that integer to order at least five? This is the outstanding $r=5$ case of [Erdős problem 939](https://www.erdosproblems.com/939). The question remains open here.

## Papers

1. [When does one primitive sum of three 5-full numbers generate infinitely many?](output/pdf/families.pdf) · [LaTeX](families.tex). Assuming Theorem A of [OpenAI's December preprint on Vojta](https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026), every solution outside a computable finite set lies in a rational or positive-rank elliptic family. For the number $N(B)$ of ordered solutions with $d\le B$, the proposed upper bound is $N(B)\ll_\varepsilon B^{2/15+\varepsilon}$. Theorem 1.3 separates bounded growth, subpolynomial growth at least of order $\sqrt{\log B}$, and growth with a positive power lower bound. We have no practical value for the threshold, and the proof does not identify which case occurs.
2. [An obstruction to elliptic families in degrees up to ten](output/pdf/elliptic.pdf) · [LaTeX](elliptic.tex). For a nonconstant map from a positive-rank elliptic curve over the rationals into the plane, assume that all positive contact orders with the four boundary lines are at least five and the image has a positive real specialization. We prove that the degree of the pulled-back line bundle is at least 11. The corresponding lower bound for a rational source is 15, proved in the first paper. Both degree bounds are independent of Vojta.
3. [Euclidean contact profiles in degree at most eight](output/pdf/profiles.pdf) · [LaTeX](profiles.tex). The two marked-line profiles with zero orbifold Euler characteristic admit just one rational model in this degree range, up to the equivalences in the paper. Its primitive specializations fail at 2. This calculation is also independent of Vojta.

The four boundary forms are $X,Y,Z,X+Y+Z$. The family criterion in Definition 1.1 requires a solution at one rational parameter, including all prime valuations. Degree restrictions on these families impose no bound on the height of an isolated solution. Joint coprimality is used throughout. The counting results also apply if the summands must be distinct.

## Reproduction

Use Python 3.10 or later with assertions enabled. From the repository root run

```sh
make check
```

This uses only the standard library. It checks the short partition census, the conic determinant, both published numerical examples, the degree-eight minors and the degree-ten resultant. The expected transcripts are [checks.txt](checks.txt), [contact8.txt](elliptic/contact8.txt) and [contact10.txt](elliptic/contact10.txt). The numerical examples test the definitions and do not support any inference of finiteness.

For the additional exact profile classification, use a Python environment with the packages in [requirements.txt](requirements.txt).

```sh
python3 -m pip install -r requirements.txt
make profiles
```

The [profile transcript](profiles.txt) records the matrix counts and the candidate roots. The proof uses exact resultants, factorizations and Gröbner bases computed in python-flint and SymPy. To rebuild the three PDFs from source with pdfLaTeX run `make -B paper`. No calculations require online services after installing the dependencies.

## Background and verification

[Manji-Jung](https://github.com/joaquimmj/erdos-939/blob/main/paper/erdos939.pdf) describes the contact profiles and earlier computations. The papers identify the parts used here. See [RESEARCH.md](RESEARCH.md) for the source audit, unsuccessful approaches, checks, and next step.

These are proposed proofs, prepared with OpenAI GPT-6 in Codex. Separate AI agents performed adversarial reviews of the arguments and calculations. The global results depend on a recent unrefereed input. No external referee report, human verification, or formal verification of these papers is claimed.
