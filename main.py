"""Run-length decoder: reads the one file in MAKEFUN_INPUT_DIR
(default /input), decodes its letter/count pairs (a3b2c1 -> aaabbc),
writes the result plus one LF to MAKEFUN_OUTPUT_DIR (default /output).
Large inputs: byte loop over digits translated to values 0-9 in C,
short runs from a prebuilt table (split/map pipelines allocate per
pair and lose in a fresh interpreter). Short inputs write runs
directly. Raw os.read/os.write.
"""
from os import environ, listdir, open as fd_open, read, write

# Byte value -> one-byte bytes, for a-z.
SINGLE = (b"",) * 97 + (b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h",
                        b"i", b"j", b"k", b"l", b"m", b"n", b"o", b"p",
                        b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x",
                        b"y", b"z")


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    data = read(fd_open(in_dir + "/" + name, 0), 1048576)  # O_RDONLY
    fd = fd_open(out_dir + "/" + name[:-3] + ".out", 577, 0o644)  # WRONLY|CREAT|TRUNC
    single = SINGLE
    n = 0  # count of the current run, built digit by digit
    letter = data[0]  # valid input: first byte is the first letter
    if len(data) < 65:
        # Few pairs: write each run directly instead of buffering.
        for b in data[1:]:
            if b > 96:  # a letter starts the next run
                run = single[letter] * n
                done = write(fd, run)
                while done < len(run):
                    done += write(fd, memoryview(run)[done:])
                letter = b
                n = 0
            elif b > 47:  # a digit extends the count; LF matches neither
                n = n * 10 + b - 48
        run = single[letter] * n
        done = write(fd, run)
        while done < len(run):
            done += write(fd, memoryview(run)[done:])
        write(fd, b"\n")
        return
    out = bytearray()
    # Digits translated to values in C (LF stays 10 and is
    # skipped); runs[letter][n] is the run for counts up to 16.
    runs = [[]] * 97 + [[c * k for k in range(17)] for c in single[97:]]
    table = bytes.maketrans(
        b"0123456789", b"\x00\x01\x02\x03\x04\x05\x06\x07\x08\x09")
    for b in data.translate(table):
        if b > 96:
            if n < 17:
                out += runs[letter][n]
            else:
                out += single[letter] * n
            letter = b
            n = 0
        elif b < 10:
            n = n * 10 + b
    if n < 17:
        out += runs[letter][n]
    else:
        out += single[letter] * n
    out += b"\n"
    done = write(fd, out)
    while done < len(out):
        done += write(fd, memoryview(out)[done:])


main()
