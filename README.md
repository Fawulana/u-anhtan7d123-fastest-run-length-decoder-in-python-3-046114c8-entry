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

The decoder makes one pass over the raw input bytes inside a
function (fast locals, no `re` import), building each count digit
by digit and appending each run to a `bytearray`. Short inputs
write each run directly to the output file. Standard library
only, offline, deterministic.
