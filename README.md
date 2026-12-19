# Which Bethe values can random covers select?

Partial solution to [Physics Commons PC-90201](https://github.com/OpenRSI-Foundation/physics-commons/issues/2129), the positive definite case of [Huang and Vontobel, Conjecture 28](https://arxiv.org/abs/2506.16250v3).

The random-cover growth rate must be represented by a belief propagation (BP) fixed point at which exactly half the real message directions have strictly positive Hessian eigenvalues. The Hessian here is that of the **log Bethe quotient on incoming message rays**. At degenerate points the other half can include zeros.

For two vertices joined by four qubit edges we give an explicit family with three distinct BP values throughout a field interval. Its three Hessians have 13, 14 and 12 positive eigenvalues out of 24. Only the third point can supply the limiting value, and it has the largest quotient. This remains true locally under small general complex Hermitian perturbations.

**What remains open.** Several different stationary values may pass the index test. We do not resolve which wins in general.

## Proof and comparison

1. [Index theorem](index.md). A vertex covariance and the Gram matrix of a pure bond give one inertia bound. Subharmonicity of the pressure in the complex tensor entries gives the other by a Schur complement.
2. [Prior input](input.md). Derivation of the convergence theorem of Zhang and Cui from [proposal #2129](https://github.com/OpenRSI-Foundation/physics-commons/issues/2129), with links to the pinned source arguments.
3. [Four-edge family](example.md). A two-excitation Dicke projector at each vertex and a field on one side give an explicit selection result for every field strictly between zero and one quarter.
4. [Comparison](comparison.md). The family lies outside the specified tests in [Qian #2232](https://github.com/OpenRSI-Foundation/physics-commons/issues/2232), [Qian #2268](https://github.com/OpenRSI-Foundation/physics-commons/issues/2268) and [Zhang and Cui #2394](https://github.com/OpenRSI-Foundation/physics-commons/issues/2394), with paired unitary basis changes allowed.

## Replay

No official checker is provided. The [symbolic check](check.py) uses Python 3.12 and SymPy 1.14.0. In a fresh virtual environment run

~~~sh
python -m pip install -r requirements.txt
python check.py > replay.txt
diff -u check_output.txt replay.txt
~~~

The script verifies the vertex formulas, the basis amplitudes and the polynomial sign variations over the whole interval. It also isolates the physical roots at two rational fields. Equivalent isolating intervals may differ between arithmetic backends. The displayed Bethe values are evaluations at rational interval midpoints, rounded for display. Direct product traces give the same exact midpoint evaluations. These are checks of the example. The limit and the index bound require the proof.

[Recorded output](check_output.txt) · [Work log](log.md)

## Contributor and terms

Jiewen Wang | Independent researcher | wjw12

Developed with OpenAI Codex (GPT-6 family) and parallel AI research and review agents. These were internal checks. Original text and data are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and code under [Apache-2.0](LICENSE). Linked sources retain their own terms.
