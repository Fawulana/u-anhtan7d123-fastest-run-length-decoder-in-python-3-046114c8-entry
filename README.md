# Fastest Run-Length Decoder in Python 3.13

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Fawulana/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8-entry/rank.svg)](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Fawulana/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8-entry/reward.svg)](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Decodes one run-length encoded line (letter/count pairs such as
`a3b2c1`) into the expanded string (`aaabbc`) as fast as possible.

`main.py` reads the single test file from `MAKEFUN_INPUT_DIR`
(default `/input`) and writes the decoded string plus one newline
to the matching `.out` file in `MAKEFUN_OUTPUT_DIR`
(default `/output`).

The decoder makes one pass over the input bytes inside a
function (fast locals, no `re` import), building each count digit
by digit and appending each run to a `bytearray`. For large
inputs the digits are first translated to their values 0-9 in C
(`bytes.translate`), so the digit branch needs no table lookup or
subtraction, and runs of up to 16 come from a prebuilt per-letter
table instead of allocating a fresh run for every pair. Short
inputs write each run directly to the output file, skipping the
output-buffer copy. Split/map pipelines (translate + split into
count pieces, `map(int)` or a run dict, then join) were faster in
a warm process but slower cold, in a fresh interpreter per run,
where allocating a piece and a run per pair faults in fresh
allocator pages; the byte loop frees each run as it appends it.
Standard library only, offline, deterministic.
