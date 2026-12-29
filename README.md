# Task 01: Specify logic

Simulated digital controller. All data is fictional practice data.

## Specification
Inputs: `reset`, `enable`, `input_a`, `input_b` (1 bit each). Output: `output`.

    output_next = (NOT reset) AND enable AND input_a AND input_b

## Clock and reset assumptions
The supplied files do not define a clock or reset behaviour, so these are design choices:

1. One clock, `clk`. The output is registered and updates on the rising edge only.
2. Reset is synchronous and active high. `reset=1` forces the output to 0 at the next rising edge.
3. Reset has priority over `enable` and both data inputs.
4. `enable=0` drives the output to 0 at the next edge. It does not hold the previous value.
5. Inputs are synchronous to `clk` and meet setup and hold times.
6. The output is unknown at power-up until the first rising edge. Apply `reset=1` for at least one edge first.

In the data, `expected_output` is read as the output after the next rising edge.

## Truth table (at each rising edge of clk)

| reset | enable | input_a | input_b | output_next |
|---|---|---|---|---|
| 1 | X | X | X | 0 |
| 0 | 0 | X | X | 0 |
| 0 | 1 | 0 | X | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |

X means either value. All 16 rows are in `output/truth-table.csv`.

## Input constraints
Each input must be present and be 0 or 1. Anything else is rejected, never filled in.

## Workflow (original to output)
1. `input/` holds unmodified copies of the supplied CSV files.
2. `scripts/run.py` reads `input/practice-data.csv`.
3. It writes `truth-table.csv`, `validation-results.csv` and `run-log.txt` to `output/`.

Reproduce from this folder with: `python3 scripts/run.py` (Python 3, no extra packages).

## Changes made
No input data was changed. The blank `input_a` (T02) and `input_a=2` (T03) cases are
synthetic variations of practice row T08 and exist only in the script.
`validation-results.csv` is the completed form of `validation-template.csv`.

## Limitations
- Validation uses a Python model of the Boolean function. No HDL was written or simulated.
- Clock edges, synchronous reset timing, power-up state, setup and hold are specified but not tested.
- The practice data has no time sequence, so it cannot confirm the clock or reset assumptions.
- The logic was inferred from the practice data, so agreement with that data is a consistency
  check, not independent proof of the intended behaviour.
