"""Fastest run-length decoder.

Reads the single input file in MAKEFUN_INPUT_DIR (default /input),
decodes its one line of letter/count pairs (e.g. a3b2c1 -> aaabbc),
and writes the decoded string plus one LF to the matching .out file
in MAKEFUN_OUTPUT_DIR (default /output).

Speed notes, from benchmarking the alternatives (re.findall, regex
split, str.translate + split with map(int) / a count dict, character
loops, list-of-runs + join, BytesIO):
- No re import: loading it costs more than decoding a whole test.
- One pass over the raw bytes inside a function, so every variable
  is a fast local; the same loop at module level pays a global
  lookup per byte and is roughly twice as slow.
- Runs are appended to a bytearray with +=, which beats collecting
  runs in a list and joining, and beats a preallocated buffer.
- A trailing sentinel letter flushes the last run inside the loop,
  so the letter branch needs no "is a run pending" check.
- Digit values come from a precomputed table indexed by byte.
- os.read/os.write on raw file descriptors avoid buffered-IO object
  setup; one read of 1 MiB always covers the input (at most 100,000
  pairs of at most 8 bytes each).
- Short inputs (few pairs, possibly one huge count) write each run
  straight to the file, skipping the output-buffer copy.
"""

from os import environ, listdir, open as fd_open, read, write


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    data = read(fd_open(in_dir + "/" + name, 0), 1048576)  # O_RDONLY
    # O_WRONLY | O_CREAT | O_TRUNC
    fd = fd_open(out_dir + "/" + name[:-3] + ".out", 577, 0o644)

    single = [bytes([i]) for i in range(256)]  # byte value -> 1-byte bytes
    digit = [i - 48 for i in range(256)]  # byte value -> digit value
    n = 0  # count of the current run, built digit by digit
    # The input is one valid line with at least one pair, so data[0]
    # is always the first run's letter.
    letter = data[0]

    if len(data) < 65:
        # Few pairs: write each run directly instead of buffering it.
        for b in data[1:] + b"a":  # sentinel letter flushes the last run
            if b > 96:  # a letter starts the next run
                run = single[letter] * n
                done = write(fd, run)
                while done < len(run):
                    done += write(fd, memoryview(run)[done:])
                letter = b
                n = 0
            elif b > 47:  # a digit extends the current count
                n = n * 10 + digit[b]
            # the trailing LF (10) matches neither branch and is skipped
        write(fd, b"\n")
        return

    out = bytearray()
    for b in data[1:] + b"a":  # sentinel letter flushes the last run
        if b > 96:  # a letter starts the next run
            out += single[letter] * n
            letter = b
            n = 0
        elif b > 47:  # a digit extends the current count
            n = n * 10 + digit[b]
        # the trailing LF (10) matches neither branch and is skipped
    out += b"\n"

    done = write(fd, out)
    while done < len(out):
        done += write(fd, memoryview(out)[done:])


main()
