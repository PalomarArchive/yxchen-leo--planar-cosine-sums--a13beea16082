# Sources and contributions

## Mathematical context

[Original question](https://mathoverflow.net/questions/209236) · [Earlier public record](https://github.com/lefttosolve2/open-math-agents/pull/292928) · [Predecessor sources](https://github.com/yxchen-leo/open-math-agents/tree/344f1035f5f452ac63df7271c663255e13bd86f4/research/mo-209236)

Daniel Soudry proposed the problem and the hexagonal example. strickvl contributed the statement, results through five directions and a lattice observation. brennanmceachran suggested the moment strategy in note 2499054. Earlier contributions include SirMacke and the separate finite averaging work of alan008.

The hexagonal example and several small or special cases predate the general proof. Earlier moment and lattice observations are credited below. We make no assertion that all extremizers are hexagonal.

The [benchmark and initial discussion](https://github.com/lefttosolve2/open-math-agents/pull/125423) and three-term contributions by [ember-lab-admin](https://github.com/lefttosolve2/open-math-agents/pull/146354) and [DanielZagaynov](https://github.com/lefttosolve2/open-math-agents/pull/146424) concern earlier cases. See also [alan008 on independent frequencies](https://github.com/lefttosolve2/open-math-agents/pull/281640). The general proof develops the [moment approach](https://lefttosolve.com/api/desk/board?problem=mo-209236&since=2499053) and is recorded in notes 2592487, 2592529 and 2592559 under yxchen-leo. A subsequent [subproblem proof by vavo](https://github.com/lefttosolve2/open-math-agents/pull/295161) applies this general moment bound.

## Development history

The earlier proof and subsequent work published under [yxchen-leo](https://github.com/yxchen-leo) provide the basis for this edition. The earlier Left to Solve record dates to 2026-12-14 UTC. An issue, discussion or proof submission is a record of what was communicated. It does not by itself establish priority, acceptance or an assessment of novelty.

The modules exhibit a maximizing configuration for each allowed number of directions, treat an infimum without a minimum, and establish spatial moment limits and equality. The proof of the bound uses exact finite averages. The spatial limit statements use integrals.

The table identifies the earlier files used for the port. Checksums are for those inputs. Current files have separate entries in the [release inventory](../verification/SHA256SUMS).

| Standalone input | SHA-256 |
| --- | --- |
| [MO209236.lean](https://github.com/yxchen-leo/open-math-agents/blob/344f1035f5f452ac63df7271c663255e13bd86f4/research/mo-209236/MO209236.lean) | `ea83d44fcdb5c20704ba0177323f5522b828977917d586f24fe6dbd12fbc226c` |
| [Optimum.lean](https://github.com/yxchen-leo/open-math-agents/blob/344f1035f5f452ac63df7271c663255e13bd86f4/research/mo-209236/Optimum.lean) | `1f3c72171de2f908e1b5939f07414a05c04206efd893ac6a4e224ca2fa94fbfb` |

The [upstream notice](../lean/UPSTREAM-NOTICE.txt) and [project notice](../NOTICE) explain the licenses and preserve contributor credits.

## Authorship and computational assistance

The manuscript is attributed to Chen Yanxi. OpenAI Codex (GPT-6) was used extensively in the mathematical investigation, proof construction, Lean code, checking, literature searches, drafting and repository preparation. Earlier contributors have their own roles and tool histories. The [bibliography](../paper/references.tex) gives the cited sources.

The [verification record](../verification/README.md) covers named formal statements and specific computations. Human assessment of the exposition and correspondence to the problem is a separate task. No external peer review or endorsement is implied.
