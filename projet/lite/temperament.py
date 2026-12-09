import math

REF = 275.58

EQUAL_TEMPERAMENT = [0] * 12

for i in range(12):
    EQUAL_TEMPERAMENT[i] = REF * math.pow(2, i / 12)

def cents_from_equal(freqs):
    ret = [0] * 12

    # 100 cents = 1 semitone
    for i in range(12):
        try:
            ret[i] = 1200 * math.log2(freqs[i] / EQUAL_TEMPERAMENT[i])
        except ValueError:
            ret[i] = math.nan

    return ret

def transpose_temperament(freqs, offset):
    cents = cents_from_equal(freqs)
    offset %= 12
    cents = cents[offset:12] + cents[0:offset]

    return [EQUAL_TEMPERAMENT[i] * math.pow(2, cents[i] / 1200) for i in range(12)]


class Interval:
    F_NAT = 0
    F_SEP = 1
    F_UND = 2
    F_OTH = 3

    def __init__(self, semi, ratio, weight, name, bold = False, familly = F_NAT):
        self.semi = semi
        self.ratio = ratio
        self.name = name
        self.bold = bold
        self.weight = weight
        self.familly = familly

JUST_INTONATION = [
    Interval(1,  16/15, 0, "half tone",             familly=Interval.F_NAT),
    Interval(1,  15/14, 1, "septimal half tone",    familly=Interval.F_SEP),
    Interval(1,  22/21, 1, "22 21",                 familly=Interval.F_UND),
    Interval(1,  45/44, 1, "45 44",                 familly=Interval.F_UND),
    Interval(2,  12/11, 1, "neutral tone",          familly=Interval.F_UND),
    Interval(2,  9/8,   1, "whole tone",            familly=Interval.F_NAT),
    Interval(2,  8/7,   1, "septimal whole tone",   familly=Interval.F_SEP),
    Interval(3,  7/6,   2, "septimal minor third",  familly=Interval.F_SEP),
    Interval(3,  6/5,   2, "minor third",           familly=Interval.F_NAT),
    Interval(3,  11/9,  0, "neutral third",         familly=Interval.F_UND),
    Interval(4,  5/4,   3, "major third",           familly=Interval.F_NAT, bold=True),
    Interval(5,  21/16, 3, "septimal fourth",       familly=Interval.F_SEP),
    Interval(5,  4/3,   3, "perfect fourth",        familly=Interval.F_NAT),
    Interval(6,  7/5,   0, "septimal triton",       familly=Interval.F_SEP),
    Interval(6,  45/32, 0, "diminished fifth",      familly=Interval.F_NAT),
    Interval(7,  10/7,  3, "septimal fifth",        familly=Interval.F_SEP),
    Interval(7,  3/2,   3, "perfect fifth",         familly=Interval.F_NAT, bold=True),
    Interval(7,  32/21, 0, "superfifth",            familly=Interval.F_SEP),
    Interval(8,  8/5,   3, "minor sixth",           familly=Interval.F_NAT),
    Interval(9,  5/3,   2, "major sixth",           familly=Interval.F_NAT),
    Interval(9,  12/7,  2, "septimal sixth",        familly=Interval.F_SEP),
    Interval(9,  7/4,   2, "H seventh as M sixth",  familly=Interval.F_SEP),
    Interval(10, 7/4,   2, "minor seventh (harm.)", familly=Interval.F_SEP),
    Interval(10, 16/9,  1, "minor seventh (pyth.)", familly=Interval.F_NAT),
    Interval(11, 15/8,  1, "major seventh",         familly=Interval.F_NAT),
]

NAMES = [
    "C",
    "C#",
    "D",
    "D#",
    "E",
    "F",
    "F#",
    "G",
    "G#",
    "A",
    "A#",
    "B",
]

def gen_color(r):
    GRADIENT_COLORS = [
        "00ff00",  # 0 - vert pur
        "44ff00",  # 1
        "88ff00",  # 2 - lime
        "ccff00",  # 3
        "ffff00",  # 4 - presque jaune
        "ffff00",  # 5 - jaune pur
        "ffdd00",  # 6
        "ffbb00",  # 7
        "ffaa00",  # 8
        "ff9900",  # 9
        "ff8800",  # 10
        "ff7700",  # 11
        "ff6600",  # 12
        "ff5500",  # 13
        "ff4400",  # 14
        "ff3300",  # 15
        "ff3300",  # 16
        "ff2200",  # 17
        "ff1100",  # 18
        "ff1100",  # 19
        "ff0000",  # 20 - rouge pur
    ]

    if math.isnan(r):
        return "00ffff"

    r = abs(r)
    try:
        return GRADIENT_COLORS[round(r / 2)]
    except IndexError:
        return GRADIENT_COLORS[-1]

def calculate_cents(freqs, note, interval):
    note2 = note + interval.semi

    note1_val = ((note // 12) + 1) * (freqs[note % 12])
    note2_val = ((note2 // 12) + 1) * (freqs[note2 % 12])

    if note1_val == 0 or note2_val == 0:
        return math.nan

    notes_cents = 1200 * math.log2(note2_val / note1_val)

    return notes_cents

def calculate_cents_gap(freqs, note, interval):
    return calculate_cents(freqs, note, interval) - 1200 * math.log2(interval.ratio)


def make_table(name, freqs):
    if len(freqs) != 12:
        raise ValueError("Frequency array must have 12 elements.")

    cents = cents_from_equal(freqs)

    table = f"{name.upper()}\n{'Note':<25}"

    for name in NAMES:
        table += f"{name:<8}"

    table += f"\n{'Frequency':<25}"

    for i in range(len(freqs)):
        table += f"{freqs[i]:<8.2f}"

    table += f"\n{'Cents from Equal':<25}"

    for i in range(len(freqs)):
        table += f"{cents[i]:<8.3f}"

    intervals = {
        "pure": 0,
        "quite_pure": 0,
        "cool": 0,
        "usable": 0,
    }

    for interval in JUST_INTONATION:
        bg = ""
        if interval.bold:
            bg = "\033[48;2;40;40;40m"
        elif interval.familly == Interval.F_SEP:
            bg = "\033[48;2;30;30;45m"
        elif interval.familly == Interval.F_UND:
            bg = "\033[48;2;0;45;45m"

        table += f"\n{bg}{interval.name:<25}"
        for j in range(12):
            r = calculate_cents_gap(freqs, j, interval)
            if abs(r) < 20:
                intervals["usable"] += 1
            if abs(r) < 2:
                intervals["pure"] += 1
            if abs(r) < 5:
                intervals["quite_pure"] += 1
            if abs(r) < 12:
                intervals["cool"] += 1
            color = gen_color(r)
            if abs(r) >= 10:
                r = f"{r:.1f}"
            else:
                r = f"{r:.3f}"
            if r == "-0.00":
                r = "0.00"
            table += f"{bg}\033[38;2;{int(color[0:2], 16)};{int(color[2:4], 16)};{int(color[4:6], 16)}m{r:<8}\033[0m"

    print(table)
    print(f"COOL INTERVALS: {intervals['pure']}/{intervals['quite_pure']}/{intervals['cool']}, USABLE INTERVALS: {intervals['usable']}")

def make_table_raw(name, freqs):
    if len(freqs) != 12:
        raise ValueError("Frequency array must have 12 elements.")

    cents = cents_from_equal(freqs)

    table = f"{name.upper()}\n{'Note':<29}"

    for name in NAMES:
        table += f"{name:<8}"

    table += f"\n{'Frequency':<29}"

    for i in range(len(freqs)):
        table += f"{freqs[i]:<8.2f}"

    table += f"\n{'Cents from Equal':<29}"

    for i in range(len(freqs)):
        table += f"{cents[i]:<8.3f}"

    for interval in JUST_INTONATION:
        if interval.familly != Interval.F_NAT:
            continue

        bg = ""
        if interval.bold:
            bg = "\033[48;2;40;40;40m"

        table += f"\n{bg}+{interval.semi:<2} {interval.name:<25}"
        for j in range(12):
            r = calculate_cents(freqs, j, interval)
            if r >= 10:
                r = f"{r:.1f}"
            else:
                r = f"{r:.2f}"
            table += f"{bg}{r:<8}\033[0m"

    print(table)
    print()

def quality_summary(freqs):
    if len(freqs) != 12:
        raise ValueError("Frequency array must have 12 elements.")

    summ = {}

    for e in JUST_INTONATION:
        for j in range(12):
            r = calculate_cents_gap(freqs, j, e)

            p = [
                10,
                8,
                6,
                4,
                3,
                2,
                2,
                1,
                1,
                1,
                1
            ]

            if math.isnan(r):
                r = 100

            r = abs(r)

            try:
                x = p[round(r/2)]
            except IndexError:
                x = 0

            x *= (e.weight / 2 + 0.25)

            if NAMES[j] in summ:
                summ[NAMES[j]] += x
            else:
                summ[NAMES[j]] = x 

    for k, e in summ.items():
        print(f"{k:<3}{e:<6}{'*' * round(e)}")

def loop_and_fill(arr, r, s, f, i):
    while arr[i] == 0:
        arr[i] = f
        f *= r
        i += s
        if i >= 12:
            i -= 12
            f /= 2

def mkt_septimal_just():
    freqs = [0] * 12

    loop_and_fill(freqs, 7/4, 10, REF, 0)
    loop_and_fill(freqs, 7/4, 10, REF * 3/2, 7)

    return freqs

def mkt_septimal_just2():
    freqs = [0] * 12

    loop_and_fill(freqs, 7/4, 10, REF, 0)
    loop_and_fill(freqs, 7/4, 10, REF * 6/5, 3)

    return freqs

def mkt_minor_third():
    freqs = [0] * 12

    loop_and_fill(freqs, 6/5, 3, REF, 0)
    loop_and_fill(freqs, 6/5, 3, REF * 3/2, 7)
    loop_and_fill(freqs, 6/5, 3, REF * 4/3, 5)
    loop_and_fill(freqs, 6/5, 3, freqs[4] * 3/2, 11)

    return freqs

def mkt_meantone_1_4_comma():
    freqs = [0] * 12

    loop_and_fill(freqs, math.sqrt(math.sqrt(5)), 7, REF * math.pow(2, 3 / 12), 3)

    return freqs

def reflective_fill(freqs, f, i, r = 7/4 - 1/512, dec_at = -50, interval = 10):
    while freqs[i] == 0:
        print(f"i: {i} ({NAMES[i]})")

        freqs[i] = f
        f *= r
        i += interval
        if i >= 12:
            i -= 12
            f /= 2

        if 1200 * math.log2(f / EQUAL_TEMPERAMENT[i]) < dec_at:
            print(f"decreasing i: {i} ({1200 * math.log2(f / EQUAL_TEMPERAMENT[i])})")
            i -= 1
            if i < 0:
                i += 12
                f *= 2

    print("stop")

def mkt_septimal_reflective():
    freqs = [0] * 12

    reflective_fill(freqs, REF, 0, dec_at = -70)
    reflective_fill(freqs, REF * 5/4, 4, dec_at = -70)

    freqs[6] = freqs[2] * 5/4

    return freqs

def mkt_septimal_reflective2():
    freqs = [0] * 12

    reflective_fill(freqs, REF, 0)
    reflective_fill(freqs, REF * 5/4, 4)

    freqs[8] = freqs[4] * 5/4       # E -> G#
    freqs[1] = freqs[9] * 5/4 / 2   # A -> C#
    freqs[6] = freqs[2] * 5/4       # D -> F#

    return freqs

def mkt_minor_third_reflective():
    freqs = [0] * 12

    # reflective_fill(freqs, REF, 0, r = 5/4, interval=4, dec_at=-40)
    # reflective_fill(freqs, REF * math.pow(2, 2 / 12), 2, r = 5/4, interval=4, dec_at=-40)

    reflective_fill(freqs, REF, 0, r = 6/5, interval=4, dec_at=-60)
    freqs[9] = freqs[0] * 5/3

    reflective_fill(freqs, freqs[9] * 4/6, 2, r = 6/5, interval=4, dec_at=-60)
    
    return freqs

# make_table("spetimal just intonation C-Eb", mkt_septimal_just2())
# make_table("minor third intonation C-G", mkt_minor_third())
make_table("equal temperament", EQUAL_TEMPERAMENT)
make_table("1/4 Comma meantone", mkt_meantone_1_4_comma())
# make_table("septimal reflective I", mkt_septimal_reflective())
# make_table("septimal reflective II", mkt_septimal_reflective2())
make_table_raw("septimal reflective II", mkt_septimal_reflective2())
# make_table("minor third reflective", mkt_minor_third_reflective())
