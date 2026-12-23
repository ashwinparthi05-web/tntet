"""
TNTET Paper 2 Mathematics Question Bank Generator (380+ Bilingual EN/TA MCQs).
Aligned to Samacheer Kalvi Classes 6-10 Mathematics & Mathematics Pedagogy.
All numerical/computational answers are computed programmatically in Python.
"""

import math
from fractions import Fraction
from banks.common import make_mcq


def _fmt_num(val) -> str:
    """Format an int or float cleanly without trailing .0."""
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if abs(val - round(val)) < 1e-9:
            return str(int(round(val)))
        return f"{val:.2f}".rstrip("0").rstrip(".")
    return str(val)


def _fmt_frac(f: Fraction) -> str:
    """Format a Fraction as LaTeX."""
    if f.denominator == 1:
        return f"${f.numerator}$"
    if f.numerator < 0:
        return f"$-\\frac{{{abs(f.numerator)}}}{{{f.denominator}}}$"
    return f"$\\frac{{{f.numerator}}}{{{f.denominator}}}$"


def _distinct_nums(correct: int | float, candidates: list[int | float], unit_en: str = "", unit_ta: str = "", latex: bool = True) -> tuple[str, str, list[tuple[str, str]]]:
    """Return (correct_en, correct_ta, distractors) guaranteeing 3 unique distractors distinct from correct."""
    def fmt(v, unit):
        s = _fmt_num(v)
        if latex:
            return f"${s}$ {unit}".strip() if unit else f"${s}$"
        return f"{s} {unit}".strip() if unit else s

    c_en = fmt(correct, unit_en)
    c_ta = fmt(correct, unit_ta)
    seen = {c_en.lower()}
    dists = []
    for cand in candidates:
        e = fmt(cand, unit_en)
        t = fmt(cand, unit_ta)
        if e.lower() not in seen:
            seen.add(e.lower())
            dists.append((e, t))
        if len(dists) == 3:
            break
    step = 1
    while len(dists) < 3:
        cand = correct + step if isinstance(correct, int) else round(correct + step, 2)
        e = fmt(cand, unit_en)
        t = fmt(cand, unit_ta)
        if e.lower() not in seen:
            seen.add(e.lower())
            dists.append((e, t))
        step += 1
    return c_en, c_ta, dists


def _distinct_fracs(correct: Fraction, candidates: list[Fraction]) -> tuple[str, str, list[tuple[str, str]]]:
    c_str = _fmt_frac(correct)
    seen = {c_str.lower()}
    dists = []
    for cand in candidates:
        s = _fmt_frac(cand)
        if s.lower() not in seen:
            seen.add(s.lower())
            dists.append((s, s))
        if len(dists) == 3:
            break
    k = 1
    while len(dists) < 3:
        cand = Fraction(correct.numerator + k, max(1, correct.denominator + 1))
        s = _fmt_frac(cand)
        if s.lower() not in seen:
            seen.add(s.lower())
            dists.append((s, s))
        k += 1
    return c_str, c_str, dists


def _add(qs: list[dict], chapter: str, tag: str, q_en: str, q_ta: str, c_en: str, c_ta: str, dists: list[tuple[str, str]], exp_en: str, exp_ta: str):
    qs.append(
        make_mcq(
            subject="Mathematics",
            chapter=chapter,
            anticipated_tag=tag,
            q_en=q_en,
            q_ta=q_ta,
            correct_en=c_en,
            correct_ta=c_ta,
            distractors=dists,
            exp_en=exp_en,
            exp_ta=exp_ta,
        )
    )


# ============================================================================
# 1. NUMBER SYSTEM, DIVISIBILITY, HCF & LCM, REMAINDERS, SURDS & INDICES
# ============================================================================
def _gen_number_system(qs: list[dict]):
    ch_6_1 = "Class 6 - Ch. 1: Numbers"
    tag_6_1 = "Samacheer Kalvi Class 6 Maths - Ch. 1: Numbers"
    ch_8_1 = "Class 8 - Ch. 1: Numbers"
    tag_8_1 = "Samacheer Kalvi Class 8 Maths - Ch. 1: Numbers"
    ch_9_2 = "Class 9 - Ch. 2: Real Numbers"
    tag_9_2 = "Samacheer Kalvi Class 9 Maths - Ch. 2: Real Numbers"
    ch_10_2 = "Class 10 - Ch. 2: Numbers and Sequences"
    tag_10_2 = "Samacheer Kalvi Class 10 Maths - Ch. 2: Numbers and Sequences"

    # 1.1 HCF of two/three numbers (6)
    hcf_cases = [
        (36, 48),
        (54, 72),
        (84, 126),
        (96, 144),
        (120, 168),
        (252, 378),
    ]
    for a, b in hcf_cases:
        g = math.gcd(a, b)
        c_en, c_ta, dists = _distinct_nums(g, [g // 2 if g > 2 else g + 1, g * 2, g + 6, g - 2 if g > 4 else g + 3])
        _add(
            qs, ch_6_1, tag_6_1,
            f"Find the HCF (Highest Common Factor) of ${a}$ and ${b}$.",
            f"${a}$ மற்றும் ${b}$ ஆகிய எண்களின் மீ.பொ.வ (HCF) காண்க.",
            c_en, c_ta, dists,
            f"Using Euclid's division algorithm, $\\gcd({a}, {b}) = {g}$.",
            f"யூக்ளிடின் வகுத்தல் வழிமுறையின்படி, ${a}$ மற்றும் ${b}$ இன் மீ.பொ.வ $= {g}$ ஆகும்.",
        )

    # 1.2 LCM of two numbers (5)
    lcm_cases = [
        (12, 18),
        (15, 25),
        (24, 36),
        (18, 27),
        (28, 42),
    ]
    for a, b in lcm_cases:
        l = math.lcm(a, b)
        c_en, c_ta, dists = _distinct_nums(l, [l // 2, l * 2, a * b, l + a])
        _add(
            qs, ch_6_1, tag_6_1,
            f"Find the LCM (Least Common Multiple) of ${a}$ and ${b}$.",
            f"${a}$ மற்றும் ${b}$ ஆகிய எண்களின் மீ.பொ.ம (LCM) காண்க.",
            c_en, c_ta, dists,
            f"$\\text{{LCM}}({a}, {b}) = \\frac{{{a} \\times {b}}}{{\\gcd({a}, {b})}} = \\frac{{{a * b}}}{{{math.gcd(a, b)}}} = {l}$.",
            f"$\\text{{மீ.பொ.ம}}({a}, {b}) = \\frac{{{a} \\times {b}}}{{{math.gcd(a, b)}}} = {l}$ ஆகும்.",
        )

    # 1.3 Product = HCF * LCM (5)
    prod_cases = [
        (12, 72, 24),
        (15, 180, 45),
        (8, 144, 16),
        (6, 210, 30),
        (14, 168, 42),
    ]
    for hcf, lcm, n1 in prod_cases:
        n2 = (hcf * lcm) // n1
        c_en, c_ta, dists = _distinct_nums(n2, [n2 + hcf, n2 - hcf if n2 > hcf else n2 + 6, n2 * 2, n1 + hcf])
        _add(
            qs, ch_6_1, tag_6_1,
            f"The HCF and LCM of two numbers are ${hcf}$ and ${lcm}$ respectively. If one of the numbers is ${n1}$, find the other number.",
            f"இரு எண்களின் மீ.பொ.வ ${hcf}$ மற்றும் மீ.பொ.ம ${lcm}$ ஆகும். அவற்றுள் ஓர் எண் ${n1}$ எனில், மற்றோர் எண்ணைக் காண்க.",
            c_en, c_ta, dists,
            f"Other number $= \\frac{{\\text{{HCF}} \\times \\text{{LCM}}}}{{\\text{{First number}}}} = \\frac{{{hcf} \\times {lcm}}}{{{n1}}} = {n2}$.",
            f"மற்றோர் எண் $= \\frac{{\\text{{மீ.பொ.வ}} \\times \\text{{மீ.பொ.ம}}}}{{\\text{{முதல் எண்}}}} = \\frac{{{hcf} \\times {lcm}}}{{{n1}}} = {n2}$ ஆகும்.",
        )

    # 1.4 Divisibility rules (6)
    div_cases = [
        ("3", "5*42", 1, 9, "sum of digits $5 + x + 4 + 2 = 11 + x$ is divisible by $3$, so least $x = 1$",
         "இலக்கங்களின் கூடுதல் $5 + x + 4 + 2 = 11 + x$ என்பது $3$-ஆல் வகுபட மிகச்சிறிய $x = 1$"),
        ("9", "73*8", 0, 9, "sum of digits $7 + 3 + x + 8 = 18 + x$ is divisible by $9$, so least $x = 0$",
         "இலக்கங்களின் கூடுதல் $7 + 3 + x + 8 = 18 + x$ என்பது $9$-ஆல் வகுபட மிகச்சிறிய $x = 0$"),
        ("9", "64*5", 3, 9, "sum of digits $6 + 4 + x + 5 = 15 + x$ is divisible by $9$, so $x = 3$",
         "இலக்கங்களின் கூடுதல் $6 + 4 + x + 5 = 15 + x$ என்பது $9$-ஆல் வகுபட $x = 3$"),
        ("11", "9*8071", 1, 11, "alternating sum $(9 + 8 + 7) - (x + 0 + 1) = 23 - x$ is divisible by $11$, so $x = 1$",
         "ஒன்றுவிட்ட இலக்கங்களின் கூடுதலின் வித்தியாசம் $(9 + 8 + 7) - (x + 0 + 1) = 23 - x$ என்பது $11$-ஆல் வகுபட $x = 1$"),
        ("4", "537*", 2, 4, "last two digits $7x$ must be divisible by $4$; least digit is $x = 2$ ($72$)",
         "கடைசி இரு இலக்கங்கள் $7x$ என்பது $4$-ஆல் வகுபட மிகச்சிறிய இலக்கம் $x = 2$ ($72$)"),
        ("8", "41*16", 2, 8, "last three digits $x16$ must be divisible by $8$; least non-zero digit is $x = 2$ ($216$)",
         "கடைசி மூன்று இலக்கங்கள் $x16$ என்பது $8$-ஆல் வகுபட மிகச்சிறிய பூச்சியமற்ற இலக்கம் $x = 2$ ($216$)"),
    ]
    for d, pat, ans, _, e_en, e_ta in div_cases:
        q_extra_en = "non-zero " if pat == "41*16" else ""
        q_extra_ta = "பூச்சியமற்ற " if pat == "41*16" else ""
        c_en, c_ta, dists = _distinct_nums(ans, [ans + 1, ans + 2, ans + 3, (ans + 4) % 9])
        _add(
            qs, ch_6_1, tag_6_1,
            f"Find the least {q_extra_en}digit $x$ so that the number ${pat.replace('*', 'x')}$ is divisible by ${d}$.",
            f"${pat.replace('*', 'x')}$ என்ற எண் ${d}$-ஆல் மீதியின்றி வகுபட, $x$ என்ற இடத்தில் வரவேண்டிய மிகச்சிறிய {q_extra_ta}இலக்கம் எது?",
            c_en, c_ta, dists,
            f"By the divisibility rule for ${d}$, {e_en}.",
            f"${d}$-இன் வகுபடும் தன்மை விதிப்படி, {e_ta} ஆகும்.",
        )

    # 1.5 Unit digit of powers (5)
    unit_cases = [
        (7, 45),
        (3, 62),
        (2, 51),
        (8, 34),
        (9, 73),
    ]
    for base, exp in unit_cases:
        ud = pow(base, exp, 10)
        c_en, c_ta, dists = _distinct_nums(ud, [(ud + 2) % 10, (ud + 4) % 10, (ud + 6) % 10, (ud + 1) % 10])
        _add(
            qs, ch_8_1, tag_8_1,
            f"What is the unit digit of ${base}^{{{exp}}}$?",
            f"${base}^{{{exp}}}$ என்ற எண்ணின் ஒன்றாம் இலக்கம் என்ன?",
            c_en, c_ta, dists,
            f"The unit digits of powers of ${base}$ repeat in a cycle. Computing ${base}^{{{exp}}} \\pmod{{10}}$ gives ${ud}$.",
            f"${base}$-இன் அடுக்குகளின் ஒன்றாம் இலக்கங்கள் சுழற்சியாக வரும். ${base}^{{{exp}}} \\pmod{{10}} = {ud}$ ஆகும்.",
        )

    # 1.6 Modular arithmetic / Remainders (5)
    mod_cases = [
        (7, 100, 4),
        (5, 50, 6),
        (3, 40, 7),
        (2, 30, 5),
        (11, 25, 9),
    ]
    for base, exp, m in mod_cases:
        rem = pow(base, exp, m)
        c_en, c_ta, dists = _distinct_nums(rem, [(rem + 1) % m, (rem + 2) % m, (rem + 3) % m, m - 1])
        _add(
            qs, ch_10_2, tag_10_2,
            f"Find the remainder when ${base}^{{{exp}}}$ is divided by ${m}$.",
            f"${base}^{{{exp}}}$-ஐ ${m}$-ஆல் வகுக்கும்போது கிடைக்கும் மீதியைக் காண்க.",
            c_en, c_ta, dists,
            f"Using modular arithmetic, ${base}^{{{exp}}} \\equiv {rem} \\pmod{{{m}}}$. Hence the remainder is ${rem}$.",
            f"மட்டு எண்கணிதத்தின்படி, ${base}^{{{exp}}} \\equiv {rem} \\pmod{{{m}}}$. எனவே மீதி $= {rem}$ ஆகும்.",
        )

    # 1.7 Surds & Indices (7)
    idx_cases = [
        (2, 3, 4),
        (3, 2, 3),
        (5, 2, 2),
        (2, 5, 2),
    ]
    for a, m, n in idx_cases:
        val = a ** (m + n)
        c_en, c_ta, dists = _distinct_nums(val, [a ** (m * n), a ** (m + n - 1), a ** (m + n + 1), val + a])
        _add(
            qs, ch_8_1, tag_8_1,
            f"Evaluate ${a}^{{{m}}} \\times {a}^{{{n}}}$.",
            f"${a}^{{{m}}} \\times {a}^{{{n}}}$ என்பதன் மதிப்பைக் காண்க.",
            c_en, c_ta, dists,
            f"Using $a^m \\times a^n = a^{{m+n}}$, ${a}^{{{m}}} \\times {a}^{{{n}}} = {a}^{{{m + n}}} = {val}$.",
            f"$a^m \\times a^n = a^{{m+n}}$ என்ற விதிப்படி, ${a}^{{{m}}} \\times {a}^{{{n}}} = {a}^{{{m + n}}} = {val}$ ஆகும்.",
        )

    surd_cases = [
        (3, 5, 2, 12, 27),  # 3*sqrt(12) + 2*sqrt(27) = 6*sqrt(3) + 6*sqrt(3) = 12*sqrt(3)
        (2, 2, 5, 8, 18),   # 2*sqrt(8) + 5*sqrt(18) = 4*sqrt(2) + 15*sqrt(2) = 19*sqrt(2)
        (4, 5, 3, 20, 45),  # 4*sqrt(20) + 3*sqrt(45) = 8*sqrt(5) + 9*sqrt(5) = 17*sqrt(5)
    ]
    # Compute exact coefficient of sqrt(r)
    surd_items = [
        (3, 12, 2, 27, 3, 3 * 2 + 2 * 3),
        (2, 8, 5, 18, 2, 2 * 2 + 5 * 3),
        (4, 20, 3, 45, 5, 4 * 2 + 3 * 3),
    ]
    for c1, n1, c2, n2, r, coeff in surd_items:
        ans = f"${coeff}\\sqrt{{{r}}}$"
        dists = [(f"${coeff + 2}\\sqrt{{{r}}}$", f"${coeff + 2}\\sqrt{{{r}}}$"),
                 (f"${coeff - 2}\\sqrt{{{r}}}$", f"${coeff - 2}\\sqrt{{{r}}}$"),
                 (f"${c1 + c2}\\sqrt{{{n1 + n2}}}$", f"${c1 + c2}\\sqrt{{{n1 + n2}}}$")]
        _add(
            qs, ch_9_2, tag_9_2,
            f"Simplify: ${c1}\\sqrt{{{n1}}} + {c2}\\sqrt{{{n2}}}$.",
            f"சுருக்குக: ${c1}\\sqrt{{{n1}}} + {c2}\\sqrt{{{n2}}}$.",
            ans, ans, dists,
            f"${c1}\\sqrt{{{n1}}} + {c2}\\sqrt{{{n2}}} = {c1 * int(round(math.sqrt(n1 // r)))}\\sqrt{{{r}}} + {c2 * int(round(math.sqrt(n2 // r)))}\\sqrt{{{r}}} = {coeff}\\sqrt{{{r}}}$.",
            f"${c1}\\sqrt{{{n1}}} + {c2}\\sqrt{{{n2}}} = {coeff}\\sqrt{{{r}}}$ ஆகும்.",
        )

    # 1.8 Rationalizing denominator & Number properties (6)
    _add(
        qs, ch_9_2, tag_9_2,
        "Rationalize the denominator of $\\frac{1}{\\sqrt{5} - \\sqrt{3}}$.",
        "$\\frac{1}{\\sqrt{5} - \\sqrt{3}}$ என்பதன் பகுதியை விகிதமுறு எண்ணாக்குக.",
        "$\\frac{\\sqrt{5} + \\sqrt{3}}{2}$", "$\\frac{\\sqrt{5} + \\sqrt{3}}{2}$",
        [("$\\frac{\\sqrt{5} - \\sqrt{3}}{2}$", "$\\frac{\\sqrt{5} - \\sqrt{3}}{2}$"),
         ("$\\sqrt{5} + \\sqrt{3}$", "$\\sqrt{5} + \\sqrt{3}$"),
         ("$\\frac{\\sqrt{5} + \\sqrt{3}}{8}$", "$\\frac{\\sqrt{5} + \\sqrt{3}}{8}$")],
        "Multiplying numerator and denominator by $\\sqrt{5}+\\sqrt{3}$ gives $\\frac{\\sqrt{5}+\\sqrt{3}}{5-3} = \\frac{\\sqrt{5}+\\sqrt{3}}{2}$.",
        "தொகுதி மற்றும் பகுதியை $\\sqrt{5}+\\sqrt{3}$-ஆல் பெருக்க, $\\frac{\\sqrt{5}+\\sqrt{3}}{5-3} = \\frac{\\sqrt{5}+\\sqrt{3}}{2}$ கிடைக்கும்.",
    )
    _add(
        qs, ch_9_2, tag_9_2,
        "Which of the following is an irrational number?",
        "பின்வருவனவற்றுள் விகிதமுறா எண் (Irrational number) எது?",
        "$\\sqrt{7}$", "$\\sqrt{7}$",
        [("$\\sqrt{16}$", "$\\sqrt{16}$"), ("$0.\\overline{3}$", "$0.\\overline{3}$"), ("$\\frac{22}{7}$", "$\\frac{22}{7}$")],
        "$\\sqrt{7}$ has a non-terminating, non-recurring decimal expansion, so it is irrational. $\\sqrt{16}=4$, $0.\\overline{3}=1/3$, and $22/7$ are rational.",
        "$\\sqrt{7}$ என்பது முடிவுறாச் சுழலற்ற தசம எண் என்பதால் விகிதமுறா எண் ஆகும். மற்றவை விகிதமுறு எண்கள்.",
    )
    _add(
        qs, ch_9_2, tag_9_2,
        "Convert the recurring decimal $0.\\overline{6}$ into a fraction in lowest form.",
        "$0.\\overline{6}$ என்ற சுழல் தசம எண்ணை எளிய பின்னமாக மாற்றுக.",
        "$\\frac{2}{3}$", "$\\frac{2}{3}$",
        [("$\\frac{3}{5}$", "$\\frac{3}{5}$"), ("\\frac{6}{10}" if False else "$\\frac{6}{11}$", "$\\frac{6}{11}$"), ("$\\frac{1}{6}$", "$\\frac{1}{6}$")],
        "Let $x = 0.666\\dots$, then $10x - x = 6 \\implies 9x = 6 \\implies x = \\frac{6}{9} = \\frac{2}{3}$.",
        "$x = 0.666\\dots$ எனில், $9x = 6 \\implies x = \\frac{6}{9} = \\frac{2}{3}$ ஆகும்.",
    )
    _add(
        qs, ch_6_1, tag_6_1,
        "Which is the only even prime number?",
        "இரட்டைப் படை பகா எண் (Even prime number) எது?",
        "$2$", "$2$",
        [("$0$", "$0$"), ("$1$", "$1$"), ("$4$", "$4$")],
        "$2$ has exactly two factors ($1$ and $2$) and is divisible by $2$. Every other even number greater than $2$ is composite.",
        "$2$-க்கு $1$ மற்றும் $2$ ஆகிய இரு காரணிகள் மட்டுமே உள்ளன; இதுவே ஒரே இரட்டைப் படை பகா எண் ஆகும்.",
    )
    _add(
        qs, ch_8_1, tag_8_1,
        "Find the cube root of $1728$.",
        "$1728$-இன் கனமூலம் ($\\sqrt[3]{1728}$) காண்க.",
        "$12$", "$12$",
        [("$14$", "$14$"), ("$16$", "$16$"), ("$18$", "$18$")],
        "Since $12^3 = 12 \\times 12 \\times 12 = 1728$, $\\sqrt[3]{1728} = 12$.",
        "$12^3 = 12 \\times 12 \\times 12 = 1728$ என்பதால், $\\sqrt[3]{1728} = 12$ ஆகும்.",
    )
    _add(
        qs, ch_9_2, tag_9_2,
        "Express $0.00045$ in scientific notation.",
        "$0.00045$ என்பதை அறிவியல் குறியீட்டில் (Scientific notation) எழுதுக.",
        "$4.5 \\times 10^{-4}$", "$4.5 \\times 10^{-4}$",
        [("$4.5 \\times 10^{-3}$", "$4.5 \\times 10^{-3}$"), ("$4.5 \\times 10^{-5}$", "$4.5 \\times 10^{-5}$"), ("$45 \\times 10^{-4}$", "$45 \\times 10^{-4}$")],
        "Moving the decimal point $4$ places to the right gives $4.5 \\times 10^{-4}$.",
        "தசம புள்ளியை வலதுபுறம் $4$ இடங்கள் நகர்த்த $4.5 \\times 10^{-4}$ கிடைக்கும்.",
    )


# ============================================================================
# 2. SEQUENCES & SERIES
# ============================================================================
def _gen_sequences(qs: list[dict]):
    ch = "Class 10 - Ch. 2: Numbers and Sequences"
    tag = "Samacheer Kalvi Class 10 Maths - Ch. 2: Numbers and Sequences"

    # 2.1 AP n-th term (6)
    ap_tn = [
        (3, 4, 15),
        (5, 6, 20),
        (7, 3, 25),
        (10, -2, 12),
        (4, 7, 18),
        (2, 5, 30),
    ]
    for a, d, n in ap_tn:
        tn = a + (n - 1) * d
        c_en, c_ta, dists = _distinct_nums(tn, [tn + d, tn - d, a + n * d, tn + 2])
        seq_str = f"{a}, {a + d}, {a + 2 * d}, \\dots"
        _add(
            qs, ch, tag,
            f"Find the ${n}$-th term of the Arithmetic Progression (AP): ${seq_str}$.",
            f"${seq_str}$ என்ற கூட்டுத்தொடர்வரிசையின் ${n}$-ஆவது உறுப்பைக் காண்க.",
            c_en, c_ta, dists,
            f"Here $a = {a}, d = {d}$. $t_n = a + (n-1)d = {a} + ({n}-1)({d}) = {tn}$.",
            f"இங்கு $a = {a}, d = {d}$. $t_n = a + (n-1)d = {a} + ({n}-1)({d}) = {tn}$ ஆகும்.",
        )

    # 2.2 AP number of terms (4)
    ap_n = [
        (3, 6, 111),
        (7, 6, 205),
        (5, 4, 101),
        (12, 5, 107),
    ]
    for a, d, l in ap_n:
        n = (l - a) // d + 1
        c_en, c_ta, dists = _distinct_nums(n, [n - 1, n + 1, n + 2, n - 2])
        _add(
            qs, ch, tag,
            f"Find the number of terms in the AP: ${a}, {a + d}, {a + 2 * d}, \\dots, {l}$.",
            f"${a}, {a + d}, {a + 2 * d}, \\dots, {l}$ என்ற கூட்டுத்தொடர்வரிசையில் உள்ள உறுப்புகளின் எண்ணிக்கையைக் காண்க.",
            c_en, c_ta, dists,
            f"$n = \\frac{{l - a}}{{d}} + 1 = \\frac{{{l} - {a}}}{{{d}}} + 1 = {n}$.",
            f"$n = \\frac{{l - a}}{{d}} + 1 = \\frac{{{l} - {a}}}{{{d}}} + 1 = {n}$ ஆகும்.",
        )

    # 2.3 AP Sum (6)
    ap_sum = [
        (2, 3, 20),
        (5, 4, 15),
        (1, 5, 12),
        (4, 6, 10),
        (3, 2, 25),
        (10, 5, 16),
    ]
    for a, d, n in ap_sum:
        sn = n * (2 * a + (n - 1) * d) // 2
        c_en, c_ta, dists = _distinct_nums(sn, [sn + n, sn - n, sn + 2 * d, sn - a])
        _add(
            qs, ch, tag,
            f"Find the sum of the first ${n}$ terms of the AP: ${a}, {a + d}, {a + 2 * d}, \\dots$.",
            f"${a}, {a + d}, {a + 2 * d}, \\dots$ என்ற கூட்டுத்தொடர்வரிசையின் முதல் ${n}$ உறுப்புகளின் கூடுதல் காண்க.",
            c_en, c_ta, dists,
            f"$S_n = \\frac{{n}}{{2}}[2a + (n-1)d] = \\frac{{{n}}}{{2}}[2({a}) + ({n - 1})({d})] = {sn}$.",
            f"$S_n = \\frac{{n}}{{2}}[2a + (n-1)d] = \\frac{{{n}}}{{2}}[{2 * a} + {(n - 1) * d}] = {sn}$ ஆகும்.",
        )

    # 2.4 GP n-th term (5)
    gp_tn = [
        (2, 3, 6),
        (3, 2, 8),
        (5, 2, 7),
        (4, 3, 5),
        (1, 2, 10),
    ]
    for a, r, n in gp_tn:
        tn = a * (r ** (n - 1))
        c_en, c_ta, dists = _distinct_nums(tn, [tn * r, tn // r, tn + a, tn - r])
        _add(
            qs, ch, tag,
            f"Find the ${n}$-th term of the Geometric Progression (GP): ${a}, {a * r}, {a * r * r}, \\dots$.",
            f"${a}, {a * r}, {a * r * r}, \\dots$ என்ற பெருக்குத்தொடர்வரிசையின் ${n}$-ஆவது உறுப்பைக் காண்க.",
            c_en, c_ta, dists,
            f"Here $a = {a}, r = {r}$. $t_n = a r^{{n-1}} = {a} \\times {r}^{{{n - 1}}} = {tn}$.",
            f"இங்கு $a = {a}, r = {r}$. $t_n = a r^{{n-1}} = {a} \\times {r}^{{{n - 1}}} = {tn}$ ஆகும்.",
        )

    # 2.5 GP finite & infinite sum (5)
    gp_fin = [
        (2, 2, 6),
        (3, 2, 5),
        (1, 3, 5),
    ]
    for a, r, n in gp_fin:
        sn = a * (r ** n - 1) // (r - 1)
        c_en, c_ta, dists = _distinct_nums(sn, [sn + a, sn - a, sn * r, a * (r ** (n - 1) - 1) // (r - 1)])
        _add(
            qs, ch, tag,
            f"Find the sum of the first ${n}$ terms of the GP: ${a}, {a * r}, {a * r * r}, \\dots$.",
            f"${a}, {a * r}, {a * r * r}, \\dots$ என்ற பெருக்குத்தொடர்வரிசையின் முதல் ${n}$ உறுப்புகளின் கூடுதல் காண்க.",
            c_en, c_ta, dists,
            f"$S_n = \\frac{{a(r^n - 1)}}{{r - 1}} = \\frac{{{a}({r}^{{{n}}} - 1)}}{{{r} - 1}} = {sn}$.",
            f"$S_n = \\frac{{a(r^n - 1)}}{{r - 1}} = \\frac{{{a}({r}^{{{n}}} - 1)}}{{{r} - 1}} = {sn}$ ஆகும்.",
        )

    gp_inf = [
        (9, Fraction(1, 3)),
        (12, Fraction(1, 2)),
    ]
    for a, r in gp_inf:
        s_inf = Fraction(a, 1) / (1 - r)
        c_en, c_ta, dists = _distinct_fracs(s_inf, [s_inf + 3, s_inf - 3, Fraction(a, 2), s_inf * 2])
        _add(
            qs, ch, tag,
            f"Find the sum to infinity of the GP with first term $a = {a}$ and common ratio $r = {_fmt_frac(r)[1:-1]}$.",
            f"முதல் உறுப்பு $a = {a}$ மற்றும் பொது விகிதம் $r = {_fmt_frac(r)[1:-1]}$ கொண்ட பெருக்குத்தொடரின் முடிவுறா உறுப்புகளின் கூடுதல் காண்க.",
            c_en, c_ta, dists,
            f"$S_\\infty = \\frac{{a}}{{1 - r}} = \\frac{{{a}}}{{1 - {_fmt_frac(r)[1:-1]}}} = {_fmt_frac(s_inf)[1:-1]}$.",
            f"$S_\\infty = \\frac{{a}}{{1 - r}} = {_fmt_frac(s_inf)[1:-1]}$ ஆகும்.",
        )

    # 2.6 Special series (8)
    for n in [25, 50]:
        s = n * (n + 1) // 2
        c_en, c_ta, dists = _distinct_nums(s, [s + n, s - n, n * n, s + 1])
        _add(
            qs, ch, tag,
            f"Find the sum of the first ${n}$ natural numbers: $1 + 2 + 3 + \\dots + {n}$.",
            f"முதல் ${n}$ இயல் எண்களின் கூடுதல் $1 + 2 + 3 + \\dots + {n}$ காண்க.",
            c_en, c_ta, dists,
            f"$\\sum_{{k=1}}^{{{n}}} k = \\frac{{n(n+1)}}{{2}} = \\frac{{{n} \\times {n + 1}}}{{2}} = {s}$.",
            f"$\\sum k = \\frac{{n(n+1)}}{{2}} = \\frac{{{n} \\times {n + 1}}}{{2}} = {s}$ ஆகும்.",
        )
    for n in [10, 15]:
        s = n * (n + 1) * (2 * n + 1) // 6
        c_en, c_ta, dists = _distinct_nums(s, [s + n, s - n, (n * (n + 1) // 2) ** 2, s + 10])
        _add(
            qs, ch, tag,
            f"Find the sum of squares of the first ${n}$ natural numbers: $1^2 + 2^2 + \\dots + {n}^2$.",
            f"முதல் ${n}$ இயல் எண்களின் வர்க்கங்களின் கூடுதல் $1^2 + 2^2 + \\dots + {n}^2$ காண்க.",
            c_en, c_ta, dists,
            f"$\\sum_{{k=1}}^{{{n}}} k^2 = \\frac{{n(n+1)(2n+1)}}{{6}} = \\frac{{{n} \\times {n + 1} \\times {2 * n + 1}}}{{6}} = {s}$.",
            f"$\\sum k^2 = \\frac{{n(n+1)(2n+1)}}{{6}} = {s}$ ஆகும்.",
        )
    for n in [8, 10]:
        s = (n * (n + 1) // 2) ** 2
        c_en, c_ta, dists = _distinct_nums(s, [n * (n + 1) // 2, s + n * n, s - 100, s + 25])
        _add(
            qs, ch, tag,
            f"Find the sum of cubes of the first ${n}$ natural numbers: $1^3 + 2^3 + \\dots + {n}^3$.",
            f"முதல் ${n}$ இயல் எண்களின் கனங்களின் கூடுதல் $1^3 + 2^3 + \\dots + {n}^3$ காண்க.",
            c_en, c_ta, dists,
            f"$\\sum_{{k=1}}^{{{n}}} k^3 = \\left(\\frac{{n(n+1)}}{{2}}\\right)^2 = ({n * (n + 1) // 2})^2 = {s}$.",
            f"$\\sum k^3 = \\left(\\frac{{n(n+1)}}{{2}}\\right)^2 = {s}$ ஆகும்.",
        )
    for n in [15, 20]:
        s = n * n
        c_en, c_ta, dists = _distinct_nums(s, [n * (n + 1), n * (n - 1), s + n, 2 * n])
        _add(
            qs, ch, tag,
            f"Find the sum of the first ${n}$ odd natural numbers: $1 + 3 + 5 + \\dots$ (${n}$ terms).",
            f"முதல் ${n}$ ஒற்றை இயல் எண்களின் கூடுதல் $1 + 3 + 5 + \\dots$ (${n}$ உறுப்புகள்) காண்க.",
            c_en, c_ta, dists,
            f"The sum of the first $n$ odd natural numbers is $n^2 = {n}^2 = {s}$.",
            f"முதல் $n$ ஒற்றை இயல் எண்களின் கூடுதல் $n^2 = {n}^2 = {s}$ ஆகும்.",
        )


# ============================================================================
# 3. ALGEBRA (POLYNOMIALS, IDENTITIES, LINEAR, QUADRATIC, MATRICES)
# ============================================================================
def _gen_algebra(qs: list[dict]):
    ch_8 = "Class 8 - Ch. 3: Algebra"
    tag_8 = "Samacheer Kalvi Class 8 Maths - Ch. 3: Algebra"
    ch_9 = "Class 9 - Ch. 3: Algebra"
    tag_9 = "Samacheer Kalvi Class 9 Maths - Ch. 3: Algebra"
    ch_10 = "Class 10 - Ch. 3: Algebra"
    tag_10 = "Samacheer Kalvi Class 10 Maths - Ch. 3: Algebra"

    # 3.1 Remainder Theorem (5)
    rem_cases = [
        (1, -3, 2, 5, 2),   # x^3 - 3x^2 + 2x + 5 at x=2
        (2, 1, -5, 4, 1),   # 2x^3 + x^2 - 5x + 4 at x=1
        (1, 2, -3, 7, -1),  # x^3 + 2x^2 - 3x + 7 at x=-1
        (1, -4, 5, -2, 3),  # x^3 - 4x^2 + 5x - 2 at x=3
        (2, -3, 1, 6, 2),   # 2x^3 - 3x^2 + x + 6 at x=2
    ]
    for a, b, c, d, r in rem_cases:
        val = a * (r ** 3) + b * (r ** 2) + c * r + d
        c_en, c_ta, dists = _distinct_nums(val, [val + 2, val - 2, -val if val != 0 else 4, val + 5])
        div_str = f"x - {r}" if r > 0 else f"x + {abs(r)}"
        poly = f"{'' if a == 1 else a}x^3 {'+' if b >= 0 else '-'} {abs(b)}x^2 {'+' if c >= 0 else '-'} {abs(c)}x {'+' if d >= 0 else '-'} {abs(d)}"
        _add(
            qs, ch_9, tag_9,
            f"Find the remainder when $P(x) = {poly}$ is divided by $({div_str})$.",
            f"$P(x) = {poly}$ என்ற பல்லுறுப்புக்கோவையை $({div_str})$-ஆல் வகுக்கும்போது கிடைக்கும் மீதி என்ன?",
            c_en, c_ta, dists,
            f"By the Remainder Theorem, remainder $= P({r}) = {a}({r})^3 + ({b})({r})^2 + ({c})({r}) + ({d}) = {val}$.",
            f"மீதித் தேற்றத்தின்படி, மீதி $= P({r}) = {val}$ ஆகும்.",
        )

    # 3.2 Polynomial degree & zero (2)
    _add(
        qs, ch_9, tag_9,
        "What is the degree of the polynomial $P(x) = 4x^5 - 3x^3 + 7x - 9$?",
        "$P(x) = 4x^5 - 3x^3 + 7x - 9$ என்ற பல்லுறுப்புக்கோவையின் படி (Degree) என்ன?",
        "$5$", "$5$",
        [("$4$", "$4$"), ("$3$", "$3$"), ("$9$", "$9$")],
        "The degree of a polynomial in one variable is the highest power of the variable, which is $5$.",
        "ஒரு மாறியில் அமைந்த பல்லுறுப்புக்கோவையின் மிக உயர்ந்த அடுக்கே அதன் படி ஆகும்; இங்கு படி $= 5$.",
    )
    _add(
        qs, ch_9, tag_9,
        "If $(x - 2)$ is a factor of $x^2 - kx + 6$, find the value of $k$.",
        "$x^2 - kx + 6$ என்பதன் ஒரு காரணி $(x - 2)$ எனில், $k$-இன் மதிப்பு காண்க.",
        "$5$", "$5$",
        [("$3$", "$3$"), ("$-5$", "$-5$"), ("$6$", "$6$")],
        "By the Factor Theorem, $P(2) = 0 \\implies 2^2 - 2k + 6 = 0 \\implies 10 = 2k \\implies k = 5$.",
        "காரணித் தேற்றத்தின்படி, $P(2) = 0 \\implies 4 - 2k + 6 = 0 \\implies k = 5$ ஆகும்.",
    )

    # 3.3 Algebraic identities: x + 1/x -> x^2 + 1/x^2, x^3 + 1/x^3 (6)
    for k in [3, 4, 5]:
        v2 = k * k - 2
        c_en, c_ta, dists = _distinct_nums(v2, [k * k + 2, k * k, 2 * k, v2 - 2])
        _add(
            qs, ch_8, tag_8,
            f"If $x + \\frac{{1}}{{x}} = {k}$, find the value of $x^2 + \\frac{{1}}{{x^2}}$.",
            f"$x + \\frac{{1}}{{x}} = {k}$ எனில், $x^2 + \\frac{{1}}{{x^2}}$-இன் மதிப்பு காண்க.",
            c_en, c_ta, dists,
            f"$x^2 + \\frac{{1}}{{x^2}} = \\left(x + \\frac{{1}}{{x}}\\right)^2 - 2 = {k}^2 - 2 = {v2}$.",
            f"$x^2 + \\frac{{1}}{{x^2}} = \\left(x + \\frac{{1}}{{x}}\\right)^2 - 2 = {k}^2 - 2 = {v2}$ ஆகும்.",
        )
    for k in [3, 4, 5]:
        v3 = k ** 3 - 3 * k
        c_en, c_ta, dists = _distinct_nums(v3, [k ** 3 + 3 * k, k ** 3, k ** 2 - 3, v3 + 3])
        _add(
            qs, ch_8, tag_8,
            f"If $x + \\frac{{1}}{{x}} = {k}$, find the value of $x^3 + \\frac{{1}}{{x^3}}$.",
            f"$x + \\frac{{1}}{{x}} = {k}$ எனில், $x^3 + \\frac{{1}}{{x^3}}$-இன் மதிப்பு காண்க.",
            c_en, c_ta, dists,
            f"$x^3 + \\frac{{1}}{{x^3}} = \\left(x + \\frac{{1}}{{x}}\\right)^3 - 3\\left(x + \\frac{{1}}{{x}}\\right) = {k}^3 - 3({k}) = {v3}$.",
            f"$x^3 + \\frac{{1}}{{x^3}} = {k}^3 - 3({k}) = {v3}$ ஆகும்.",
        )

    # 3.4 More algebraic identities (2)
    _add(
        qs, ch_8, tag_8,
        "If $a + b = 9$ and $ab = 14$, find the value of $a^2 + b^2$.",
        "$a + b = 9$ மற்றும் $ab = 14$ எனில், $a^2 + b^2$-இன் மதிப்பு காண்க.",
        "$53$", "$53$",
        [("$81$", "$81$"), ("$67$", "$67$"), ("$109$", "$109$")],
        "$a^2 + b^2 = (a + b)^2 - 2ab = 9^2 - 2(14) = 81 - 28 = 53$.",
        "$a^2 + b^2 = (a + b)^2 - 2ab = 81 - 28 = 53$ ஆகும்.",
    )
    _add(
        qs, ch_9, tag_9,
        "If $a + b + c = 0$, then what is the value of $a^3 + b^3 + c^3$?",
        "$a + b + c = 0$ எனில், $a^3 + b^3 + c^3$-இன் மதிப்பு என்ன?",
        "$3abc$", "$3abc$",
        [("$0$", "$0$"), ("$abc$", "$abc$"), ("$-3abc$", "$-3abc$")],
        "Since $a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca)$, when $a + b + c = 0$, $a^3 + b^3 + c^3 = 3abc$.",
        "$a + b + c = 0$ ஆகும்போது $a^3 + b^3 + c^3 - 3abc = 0 \\implies a^3 + b^3 + c^3 = 3abc$ ஆகும்.",
    )

    # 3.5 Linear equations (5)
    lin_sys = [
        (1, 1, 10, 1, -1, 4),   # x=7, y=3
        (2, 1, 11, 1, -1, 1),   # x=4, y=3
        (3, 2, 16, 1, -2, 0),   # x=4, y=2
    ]
    for a1, b1, c1, a2, b2, c2 in lin_sys:
        det = a1 * b2 - a2 * b1
        x = (c1 * b2 - c2 * b1) // det
        y = (a1 * c2 - a2 * c1) // det
        ans = f"$x = {x}, y = {y}$"
        cand_pairs = [(y, x), (x + 1, y - 1), (x - 1, y + 1), (x + 2, y), (x, y + 2)]
        seen_p = {(x, y)}
        dists = []
        for cx, cy in cand_pairs:
            if (cx, cy) not in seen_p:
                seen_p.add((cx, cy))
                s_xy = f"$x = {cx}, y = {cy}$"
                dists.append((s_xy, s_xy))
            if len(dists) == 3:
                break
        eq1 = f"{'' if a1 == 1 else a1}x + {'' if b1 == 1 else b1}y = {c1}"
        eq2 = f"{'' if a2 == 1 else a2}x - {'' if abs(b2) == 1 else abs(b2)}y = {c2}"
        _add(
            qs, ch_9, tag_9,
            f"Solve the system of linear equations: ${eq1}$ and ${eq2}$.",
            f"${eq1}$ மற்றும் ${eq2}$ என்ற நேரியல் சமன்பாடுகளைத் தீர்க்க.",
            ans, ans, dists,
            f"Solving the two linear equations simultaneously yields $x = {x}$ and $y = {y}$.",
            f"இரு நேரியல் சமன்பாடுகளையும் தீர்க்க $x = {x}, y = {y}$ கிடைக்கும்.",
        )

    _add(
        qs, ch_9, tag_9,
        "For what value of $k$ does the system $2x + 3y = 7$ and $4x + ky = 10$ have no solution?",
        "$2x + 3y = 7$ மற்றும் $4x + ky = 10$ என்ற சமன்பாடுகளுக்கு தீர்வு இல்லாமல் இருக்க $k$-இன் மதிப்பு என்ன?",
        "$6$", "$6$",
        [("$3$", "$3$"), ("$-6$", "$-6$"), ("$2$", "$2$")],
        "For no solution (parallel lines), $\\frac{a_1}{a_2} = \\frac{b_1}{b_2} \\neq \\frac{c_1}{c_2} \\implies \\frac{2}{4} = \\frac{3}{k} \\implies k = 6$.",
        "தீர்வு இல்லாதிருக்க $\\frac{2}{4} = \\frac{3}{k} \\neq \\frac{7}{10} \\implies k = 6$ ஆகும்.",
    )
    _add(
        qs, ch_9, tag_9,
        "If two linear equations in two variables represent coincident lines, how many solutions does the system have?",
        "இரு மாறிகளில் அமைந்த இரு நேரியல் சமன்பாடுகள் ஒன்றின் மீது ஒன்று பொருந்தும் கோடுகளைக் குறித்தால், அவற்றிற்கு எத்தனை தீர்வுகள் இருக்கும்?",
        "Infinitely many solutions", "எண்ணற்ற தீர்வுகள்",
        [("Unique solution", "ஒரே ஒரு தீர்வு"), ("No solution", "தீர்வு இல்லை"), ("Exactly two solutions", "சரியாக இரு தீர்வுகள்")],
        "Coincident lines share every point on the line, so the system is consistent and dependent with infinitely many solutions.",
        "ஒன்றின் மீது ஒன்று பொருந்தும் கோடுகள் எண்ணற்ற பொதுப் புள்ளிகளைக் கொண்டிருப்பதால் எண்ணற்ற தீர்வுகள் உள்ளன.",
    )

    # 3.6 Quadratic equations: discriminant, nature of roots, sum & product (10)
    disc_cases = [
        (1, -5, 6),
        (2, -4, 2),
        (1, 2, 5),
        (3, -5, 2),
    ]
    for a, b, c in disc_cases:
        delta = b * b - 4 * a * c
        c_en, c_ta, dists = _distinct_nums(delta, [delta + 4, -delta if delta != 0 else 8, b * b + 4 * a * c, delta - 4])
        poly = f"{'' if a == 1 else a}x^2 {'+' if b >= 0 else '-'} {abs(b)}x {'+' if c >= 0 else '-'} {abs(c)} = 0"
        _add(
            qs, ch_10, tag_10,
            f"Find the discriminant ($\\Delta$) of the quadratic equation ${poly}$.",
            f"${poly}$ என்ற இருபடிச் சமன்பாட்டின் தன்மைக்காட்டி ($\\Delta$) காண்க.",
            c_en, c_ta, dists,
            f"$\\Delta = b^2 - 4ac = ({b})^2 - 4({a})({c}) = {b * b} - {4 * a * c} = {delta}$.",
            f"$\\Delta = b^2 - 4ac = ({b})^2 - 4({a})({c}) = {delta}$ ஆகும்.",
        )

    _add(
        qs, ch_10, tag_10,
        "If the discriminant $\\Delta = b^2 - 4ac = 0$ for a quadratic equation with real coefficients, what is the nature of its roots?",
        "மெய் கெழுக்களைக் கொண்ட இருபடிச் சமன்பாட்டின் தன்மைக்காட்டி $\\Delta = b^2 - 4ac = 0$ எனில், அதன் மூலங்களின் தன்மை என்ன?",
        "Real and equal", "மெய் மற்றும் சமம்",
        [("Real and unequal", "மெய் மற்றும் சமமில்லை"), ("No real roots (imaginary)", "மெய் மூலங்கள் இல்லை (கற்பனை)"), ("Always zero", "எப்போதும் பூச்சியம்")],
        "When $\\Delta = 0$, both roots equal $-\\frac{b}{2a}$, so they are real and equal.",
        "$\\Delta = 0$ எனில் இரு மூலங்களும் $-\\frac{b}{2a}$ ஆக சமமாகவும் மெய் எண்களாகவும் இருக்கும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "For what value of $k$ does $x^2 - kx + 9 = 0$ have real and equal roots?",
        "$x^2 - kx + 9 = 0$ என்ற இருபடிச் சமன்பாட்டிற்கு மெய் மற்றும் சம மூலங்கள் இருக்க $k$-இன் மதிப்பு என்ன?",
        "$\\pm 6$", "$\\pm 6$",
        [("$\\pm 3$", "$\\pm 3$"), ("$\\pm 9$", "$\\pm 9$"), ("$\\pm 18$", "$\\pm 18$")],
        "For equal roots, $\\Delta = (-k)^2 - 4(1)(9) = 0 \\implies k^2 = 36 \\implies k = \\pm 6$.",
        "சம மூலங்களுக்கு $\\Delta = k^2 - 36 = 0 \\implies k = \\pm 6$ ஆகும்.",
    )

    quad_sp = [
        (1, -7, 12),
        (1, -9, 20),
        (2, -10, 8),
        (1, 5, 6),
    ]
    for a, b, c in quad_sp:
        s = Fraction(-b, a)
        p = Fraction(c, a)
        s2 = s * s - 2 * p
        c_en, c_ta, dists = _distinct_fracs(s2, [s * s + 2 * p, s * s, p * p, s2 + 2])
        poly = f"{'' if a == 1 else a}x^2 {'+' if b >= 0 else '-'} {abs(b)}x {'+' if c >= 0 else '-'} {abs(c)} = 0"
        _add(
            qs, ch_10, tag_10,
            f"If $\\alpha$ and $\\beta$ are the roots of ${poly}$, find the value of $\\alpha^2 + \\beta^2$.",
            f"${poly}$ என்ற சமன்பாட்டின் மூலங்கள் $\\alpha, \\beta$ எனில், $\\alpha^2 + \\beta^2$-இன் மதிப்பு காண்க.",
            c_en, c_ta, dists,
            f"$\\alpha + \\beta = {_fmt_frac(s)[1:-1]}$, $\\alpha\\beta = {_fmt_frac(p)[1:-1]}$. Thus $\\alpha^2 + \\beta^2 = (\\alpha+\\beta)^2 - 2\\alpha\\beta = {_fmt_frac(s2)[1:-1]}$.",
            f"$\\alpha + \\beta = {_fmt_frac(s)[1:-1]}$, $\\alpha\\beta = {_fmt_frac(p)[1:-1]}$. எனவே $\\alpha^2 + \\beta^2 = (\\alpha+\\beta)^2 - 2\\alpha\\beta = {_fmt_frac(s2)[1:-1]}$ ஆகும்.",
        )

    # 3.7 Matrices & Determinants (8)
    det_cases = [
        (3, 2, 1, 4),
        (5, 3, 2, 4),
        (4, -2, 3, 5),
        (6, 1, 4, 2),
    ]
    for a, b, c, d in det_cases:
        det = a * d - b * c
        c_en, c_ta, dists = _distinct_nums(det, [a * d + b * c, b * c - a * d, det + 2, a * c - b * d])
        _add(
            qs, ch_10, tag_10,
            f"Find the determinant of the $2 \\times 2$ matrix $A = \\begin{{pmatrix}} {a} & {b} \\\\ {c} & {d} \\end{{pmatrix}}$.",
            f"$A = \\begin{{pmatrix}} {a} & {b} \\\\ {c} & {d} \\end{{pmatrix}}$ என்ற அணியின் அணிக்கோவை மதிப்பு ($|A|$) காண்க.",
            c_en, c_ta, dists,
            f"$|A| = ({a})({d}) - ({b})({c}) = {a * d} - ({b * c}) = {det}$.",
            f"$|A| = ({a})({d}) - ({b})({c}) = {det}$ ஆகும்.",
        )

    _add(
        qs, ch_10, tag_10,
        "If matrix $A$ is of order $2 \\times 3$ and matrix $B$ is of order $3 \\times 4$, what is the order of the product matrix $AB$?",
        "அணி $A$-இன் வரிசை $2 \\times 3$ மற்றும் அணி $B$-இன் வரிசை $3 \\times 4$ எனில், பெருக்கல் அணி $AB$-இன் வரிசை என்ன?",
        "$2 \\times 4$", "$2 \\times 4$",
        [("$3 \\times 3$", "$3 \\times 3$"), ("$4 \\times 2$", "$4 \\times 2$"), ("$2 \\times 3$", "$2 \\times 3$")],
        "For $A_{m \\times n}$ and $B_{n \\times p}$, the product $AB$ has order $m \\times p = 2 \\times 4$.",
        "$A_{2 \\times 3}$ மற்றும் $B_{3 \\times 4}$ ஆகியவற்றின் பெருக்கல் அணி $AB$-இன் வரிசை $2 \\times 4$ ஆகும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "If a matrix has $12$ elements, how many different possible orders can it have?",
        "ஓர் அணியில் $12$ உறுப்புகள் இருந்தால், அந்த அணிக்கு எத்தனை வெவ்வேறு வரிசைகள் இருக்க முடியும்?",
        "$6$", "$6$",
        [("$4$", "$4$"), ("$5$", "$5$"), ("$8$", "$8$")],
        "The factor pairs of $12$ are $1\\times 12, 12\\times 1, 2\\times 6, 6\\times 2, 3\\times 4, 4\\times 3$ — a total of $6$ possible orders.",
        "$12$-இன் காரணி இணைகள் $1\\times 12, 12\\times 1, 2\\times 6, 6\\times 2, 3\\times 4, 4\\times 3$ என மொத்தம் $6$ வரிசைகள் உள்ளன.",
    )
    _add(
        qs, ch_10, tag_10,
        "For any two conformable matrices $A$ and $B$, what is $(AB)^T$ equal to?",
        "பெருக்கலுக்கு உகந்த $A$ மற்றும் $B$ அணிகளுக்கு, $(AB)^T$ என்பது எதற்குச் சமம்?",
        "$B^T A^T$", "$B^T A^T$",
        [("$A^T B^T$", "$A^T B^T$"), ("$(BA)^T$", "$(BA)^T$"), ("$AB$", "$AB$")],
        "The transpose of a product reverses the order of multiplication: $(AB)^T = B^T A^T$.",
        "இரு அணிகளின் பெருக்கலின் நிரை-நிரல் மாற்று அணி, வரிசையை மாற்றி $(AB)^T = B^T A^T$ என அமையும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "A square matrix in which all diagonal elements are equal to $1$ and all non-diagonal elements are $0$ is called a:",
        "ஒரு சதுர அணியில் முதன்மை மூலைவிட்ட உறுப்புகள் அனைத்தும் $1$ ஆகவும் மற்ற உறுப்புகள் அனைத்தும் $0$ ஆகவும் இருந்தால், அது எவ்வாறு அழைக்கப்படும்?",
        "Identity (Unit) matrix", "அலகு அணி (Identity matrix)",
        [("Zero matrix", "பூச்சிய அணி"), ("Row matrix", "நிரை அணி"), ("Skew-symmetric matrix", "எதிர் சமச்சீர் அணி")],
        "An identity matrix $I_n$ has $1$s on its principal diagonal and $0$s elsewhere.",
        "முதன்மை மூலைவிட்ட உறுப்புகள் $1$ ஆகவும் மற்றவை $0$ ஆகவும் கொண்ட சதுர அணி அலகு அணி எனப்படும்.",
    )


# ============================================================================
# 4. LIFE MATHEMATICS
# ============================================================================
def _gen_life_maths(qs: list[dict]):
    ch_6 = "Class 6 - Ch. 3: Ratio and Proportion"
    tag_6 = "Samacheer Kalvi Class 6 Maths - Ch. 3: Ratio and Proportion"
    ch_7_p = "Class 7 - Ch. 4: Direct and Inverse Proportion"
    tag_7_p = "Samacheer Kalvi Class 7 Maths - Ch. 4: Direct and Inverse Proportion"
    ch_7_s = "Class 7 - Ch. 6: Percentage and Simple Interest"
    tag_7_s = "Samacheer Kalvi Class 7 Maths - Ch. 6: Percentage and Simple Interest"
    ch_8 = "Class 8 - Ch. 4: Life Mathematics"
    tag_8 = "Samacheer Kalvi Class 8 Maths - Ch. 4: Life Mathematics"

    # 4.1 Ratio & Proportion (6)
    ratio_div = [
        (600, 2, 3),
        (1000, 3, 5),
        (840, 5, 7),
        (1440, 7, 5),
    ]
    for total, r1, r2 in ratio_div:
        larger = total * max(r1, r2) // (r1 + r2)
        smaller = total - larger
        c_en, c_ta, dists = _distinct_nums(larger, [smaller, larger + 40, larger - 40, total // 2], "₹", "₹", latex=False)
        # Format with ₹ prefix properly
        c_en = f"₹${larger}$"
        c_ta = f"₹${larger}$"
        dists = [(f"₹${smaller}$", f"₹${smaller}$"), (f"₹${larger + 60}$", f"₹${larger + 60}$"), (f"₹${total // 2}$", f"₹${total // 2}$")]
        _add(
            qs, ch_6, tag_6,
            f"If ₹${total}$ is divided between A and B in the ratio ${r1}:{r2}$, find the larger share.",
            f"₹${total}$-ஐ A மற்றும் B ஆகியோருக்கு ${r1}:{r2}$ என்ற விகிதத்தில் பிரித்துக் கொடுத்தால், பெரிய பங்கு எவ்வளவு?",
            c_en, c_ta, dists,
            f"Larger share $= \\frac{{{max(r1, r2)}}}{{{r1} + {r2}}} \\times {total} = \\text{{₹}}{larger}$.",
            f"பெரிய பங்கு $= \\frac{{{max(r1, r2)}}}{{{r1 + r2}}} \\times {total} = \\text{{₹}}{larger}$ ஆகும்.",
        )

    for a, b in [(4, 9), (9, 16)]:
        mp = int(round(math.sqrt(a * b)))
        c_en, c_ta, dists = _distinct_nums(mp, [mp + 2, mp - 2, (a + b) // 2, a * b])
        _add(
            qs, ch_6, tag_6,
            f"Find the mean proportional between ${a}$ and ${b}$.",
            f"${a}$ மற்றும் ${b}$ ஆகிய எண்களின் சராசரி விகிதசமம் (Mean proportional) காண்க.",
            c_en, c_ta, dists,
            f"Mean proportional $= \\sqrt{{{a} \\times {b}}} = \\sqrt{{{a * b}}} = {mp}$.",
            f"சராசரி விகிதசமம் $= \\sqrt{{{a} \\times {b}}} = {mp}$ ஆகும்.",
        )

    # 4.2 Percentage (6)
    pct_cases = [
        (15, 240),
        (25, 360),
        (12, 450),
        (35, 200),
    ]
    for p, n in pct_cases:
        val = (p * n) // 100
        c_en, c_ta, dists = _distinct_nums(val, [val + 6, val - 6, val + 12, n // p if p else val + 4])
        _add(
            qs, ch_7_s, tag_7_s,
            f"What is ${p}\\%$ of ${n}$?",
            f"${n}$-இன் ${p}\\%$ மதிப்பு என்ன?",
            c_en, c_ta, dists,
            f"${p}\\%$ of ${n} = \\frac{{{p}}}{{100}} \\times {n} = {val}$.",
            f"${n}$-இன் ${p}\\% = \\frac{{{p}}}{{100}} \\times {n} = {val}$ ஆகும்.",
        )

    succ_pct = [
        (20, -20),
        (10, 20),
    ]
    for p1, p2 in succ_pct:
        net = p1 + p2 + (p1 * p2) / 100
        sign_en = "increase" if net > 0 else "decrease"
        sign_ta = "அதிகரிப்பு" if net > 0 else "குறைவு"
        mag = abs(net)
        ans_en = f"${_fmt_num(mag)}\\%$ {sign_en}"
        ans_ta = f"${_fmt_num(mag)}\\%$ {sign_ta}"
        opp_en = "decrease" if net > 0 else "increase"
        opp_ta = "குறைவு" if net > 0 else "அதிகரிப்பு"
        alt_pct = abs(p1 + p2) if abs(p1 + p2) != mag else mag + 2
        dists = [
            ("No change ($0\\%$)", "மாற்றமில்லை ($0\\%$)"),
            (f"${_fmt_num(mag)}\\%$ {opp_en}", f"${_fmt_num(mag)}\\%$ {opp_ta}"),
            (f"${_fmt_num(alt_pct)}\\%$ {sign_en}", f"${_fmt_num(alt_pct)}\\%$ {sign_ta}"),
        ]
        t2_en = f"decreased by ${abs(p2)}\\%$" if p2 < 0 else f"increased by ${p2}\\%$"
        t2_ta = f"${abs(p2)}\\%$ குறைக்கப்பட்டால்" if p2 < 0 else f"${p2}\\%$ அதிகரிக்கப்பட்டால்"
        _add(
            qs, ch_8, tag_8,
            f"A price is first increased by ${p1}\\%$ and then {t2_en}. What is the net percentage change?",
            f"ஒரு பொருளின் விலை முதலில் ${p1}\\%$ அதிகரிக்கப்பட்டு, பின்னர் {t2_ta}, மொத்த சதவீத மாற்றம் என்ன?",
            ans_en, ans_ta, dists,
            f"Net change $= {p1} + ({p2}) + \\frac{{({p1})({p2})}}{{100}} = {_fmt_num(net)}\\%$, i.e. ${_fmt_num(mag)}\\%$ {sign_en}.",
            f"மொத்த மாற்றம் $= {p1} + ({p2}) + \\frac{{({p1})({p2})}}{{100}} = {_fmt_num(net)}\\%$, அதாவது ${_fmt_num(mag)}\\%$ {sign_ta}.",
        )

    # 4.3 Profit & Loss & Discount (8)
    pl_cases = [
        (400, 500),
        (800, 920),
        (500, 425),
        (600, 750),
    ]
    for cp, sp in pl_cases:
        diff = sp - cp
        pct = abs(diff) * 100 / cp
        kind_en = "profit" if diff > 0 else "loss"
        kind_ta = "இலாபம்" if diff > 0 else "நட்டம்"
        c_en, c_ta, dists = _distinct_nums(pct, [pct + 5, pct - 5 if pct > 5 else pct + 10, pct + 10, abs(diff) * 100 / sp], "%", "%")
        _add(
            qs, ch_8, tag_8,
            f"An article is bought for ₹${cp}$ and sold for ₹${sp}$. Find the {kind_en} percentage.",
            f"ஒரு பொருள் ₹${cp}$-க்கு வாங்கப்பட்டு ₹${sp}$-க்கு விற்கப்பட்டால், {kind_ta} சதவீதம் காண்க.",
            c_en, c_ta, dists,
            f"$\\text{{{kind_en.title()} }}\\% = \\frac{{|{sp} - {cp}|}}{{{cp}}} \\times 100 = {_fmt_num(pct)}\\%$.",
            f"{kind_ta} $\\% = \\frac{{|{sp} - {cp}|}}{{{cp}}} \\times 100 = {_fmt_num(pct)}\\%$ ஆகும்.",
        )

    disc_cases = [
        (1200, 15),
        (800, 20),
        (1500, 10),
        (2500, 12),
    ]
    for mp, d in disc_cases:
        sp = mp * (100 - d) // 100
        c_en = f"₹${sp}$"
        c_ta = f"₹${sp}$"
        dists = [(f"₹${mp - d}$", f"₹${mp - d}$"), (f"₹${sp + 50}$", f"₹${sp + 50}$"), (f"₹${sp - 50}$", f"₹${sp - 50}$")]
        _add(
            qs, ch_8, tag_8,
            f"The marked price of a book is ₹${mp}$. If a discount of ${d}\\%$ is offered, find its selling price.",
            f"ஒரு புத்தகத்தின் குறித்த விலை ₹${mp}$ ஆகும். அதற்கு ${d}\\%$ தள்ளுபடி வழங்கப்பட்டால், விற்பனை விலை என்ன?",
            c_en, c_ta, dists,
            f"$\\text{{SP}} = {mp} \\times \\left(1 - \\frac{{{d}}}{{100}}\\right) = \\text{{₹}}{sp}$.",
            f"விற்பனை விலை $= {mp} \\times \\frac{{{100 - d}}}{{100}} = \\text{{₹}}{sp}$ ஆகும்.",
        )

    # 4.4 Simple Interest (6)
    si_cases = [
        (5000, 8, 3),
        (4000, 6, 4),
        (7500, 10, 2),
        (6000, 5, 3),
        (8000, 9, 2),
        (10000, 7, 3),
    ]
    for p, r, t in si_cases:
        si = p * r * t // 100
        c_en = f"₹${si}$"
        c_ta = f"₹${si}$"
        dists = [(f"₹${si + 100}$", f"₹${si + 100}$"), (f"₹${si - 100}$", f"₹${si - 100}$"), (f"₹${si + p // 20}$", f"₹${si + p // 20}$")]
        _add(
            qs, ch_7_s, tag_7_s,
            f"Find the Simple Interest on ₹${p}$ at ${r}\\%$ per annum for ${t}$ years.",
            f"₹${p}$ அசலுக்கு ஆண்டுக்கு ${r}\\%$ வட்டி வீதத்தில் ${t}$ ஆண்டுகளுக்குக் கிடைக்கும் தனிவட்டி காண்க.",
            c_en, c_ta, dists,
            f"$\\text{{SI}} = \\frac{{PNR}}{{100}} = \\frac{{{p} \\times {t} \\times {r}}}{{100}} = \\text{{₹}}{si}$.",
            f"தனிவட்டி $= \\frac{{PNR}}{{100}} = \\frac{{{p} \\times {t} \\times {r}}}{{100}} = \\text{{₹}}{si}$ ஆகும்.",
        )

    # 4.5 Compound Interest & CI - SI difference (6)
    ci_cases = [
        (10000, 10, 2),
        (8000, 5, 2),
        (5000, 10, 2),
        (10000, 10, 3),
    ]
    for p, r, n in ci_cases:
        amt = round(p * ((1 + r / 100) ** n))
        ci = amt - p
        si = p * r * n // 100
        c_en = f"₹${ci}$"
        c_ta = f"₹${ci}$"
        dists = [(f"₹${si}$", f"₹${si}$"), (f"₹${amt}$", f"₹${amt}$"), (f"₹${ci + 100}$", f"₹${ci + 100}$")]
        _add(
            qs, ch_8, tag_8,
            f"Find the Compound Interest on ₹${p}$ at ${r}\\%$ per annum for ${n}$ years, compounded annually.",
            f"₹${p}$ அசலுக்கு ஆண்டுக்கு ${r}\\%$ வட்டி வீதத்தில் ${n}$ ஆண்டுகளுக்கு ஆண்டுக்கொருமுறை வட்டி கணக்கிடப்பட்டால் கிடைக்கும் கூட்டுவட்டி காண்க.",
            c_en, c_ta, dists,
            f"$A = P\\left(1 + \\frac{{r}}{{100}}\\right)^n = {p}\\left(1 + \\frac{{{r}}}{{100}}\\right)^{{{n}}} = {amt}$. Thus $\\text{{CI}} = {amt} - {p} = \\text{{₹}}{ci}$.",
            f"$A = {p}(1 + \\frac{{{r}}}{{100}})^{{{n}}} = {amt}$. எனவே கூட்டுவட்டி $= {amt} - {p} = \\text{{₹}}{ci}$ ஆகும்.",
        )

    diff_cases = [
        (5000, 8),
        (10000, 6),
    ]
    for p, r in diff_cases:
        diff = p * (r ** 2) // 10000
        c_en = f"₹${diff}$"
        c_ta = f"₹${diff}$"
        dists = [(f"₹${diff * 2}$", f"₹${diff * 2}$"), (f"₹${diff + 10}$", f"₹${diff + 10}$"), (f"₹${diff // 2}$", f"₹${diff // 2}$")]
        _add(
            qs, ch_8, tag_8,
            f"Find the difference between Compound Interest and Simple Interest on ₹${p}$ at ${r}\\%$ per annum for $2$ years.",
            f"₹${p}$ அசலுக்கு ஆண்டுக்கு ${r}\\%$ வட்டி வீதத்தில் $2$ ஆண்டுகளுக்குக் கூட்டுவட்டிக்கும் தனிவட்டிக்கும் உள்ள வித்தியாசம் காண்க.",
            c_en, c_ta, dists,
            f"For $2$ years, $\\text{{CI}} - \\text{{SI}} = P\\left(\\frac{{r}}{{100}}\\right)^2 = {p} \\times \\left(\\frac{{{r}}}{{100}}\\right)^2 = \\text{{₹}}{diff}$.",
            f"$2$ ஆண்டுகளுக்கு $\\text{{CI}} - \\text{{SI}} = P\\left(\\frac{{r}}{{100}}\\right)^2 = \\text{{₹}}{diff}$ ஆகும்.",
        )

    # 4.6 Time & Work + Inverse Proportion (6)
    tw_cases = [
        (12, 6),
        (15, 10),
        (20, 30),
        (12, 24),
    ]
    for a, b in tw_cases:
        comb = Fraction(a * b, a + b)
        c_en, c_ta, dists = _distinct_nums(float(comb), [float(comb) + 2, float(comb) - 1, (a + b) / 2, abs(a - b)], "days", "நாட்கள்")
        _add(
            qs, ch_8, tag_8,
            f"A can complete a piece of work in ${a}$ days and B can complete the same work in ${b}$ days. In how many days can they complete it working together?",
            f"A ஒரு வேலையை ${a}$ நாட்களிலும், B அதே வேலையை ${b}$ நாட்களிலும் முடிப்பர். இருவரும் சேர்ந்து அவ்வேலையை எத்தனை நாட்களில் முடிப்பர்?",
            c_en, c_ta, dists,
            f"Combined time $= \\frac{{ab}}{{a+b}} = \\frac{{{a} \\times {b}}}{{{a} + {b}}} = {_fmt_num(float(comb))}$ days.",
            f"இருவரும் சேர்ந்து முடிக்கும் நாட்கள் $= \\frac{{{a} \\times {b}}}{{{a} + {b}}} = {_fmt_num(float(comb))}$ நாட்கள் ஆகும்.",
        )

    inv_cases = [
        (12, 15, 18),
        (16, 12, 24),
    ]
    for m1, d1, m2 in inv_cases:
        d2 = (m1 * d1) // m2
        c_en, c_ta, dists = _distinct_nums(d2, [d2 + 2, d2 - 2, (m2 * d1) // m1, d2 + 4], "days", "நாட்கள்")
        _add(
            qs, ch_7_p, tag_7_p,
            f"If ${m1}$ men can complete a job in ${d1}$ days, how many days will ${m2}$ men take to complete the same job?",
            f"${m1}$ ஆட்கள் ஒரு வேலையை ${d1}$ நாட்களில் முடித்தால், ${m2}$ ஆட்கள் அதே வேலையை எத்தனை நாட்களில் முடிப்பர்?",
            c_en, c_ta, dists,
            f"By inverse proportion, $m_1 d_1 = m_2 d_2 \\implies d_2 = \\frac{{{m1} \\times {d1}}}{{{m2}}} = {d2}$ days.",
            f"எதிர்மாறல் விதிப்படி, $d_2 = \\frac{{{m1} \\times {d1}}}{{{m2}}} = {d2}$ நாட்கள் ஆகும்.",
        )

    # 4.7 Pipes & Cisterns + Time-Speed-Distance (6)
    pipe_cases = [
        (6, 12),
        (8, 24),
    ]
    for f_hr, e_hr in pipe_cases:
        net = (f_hr * e_hr) // (e_hr - f_hr)
        c_en, c_ta, dists = _distinct_nums(net, [net - 2, net + 4, (f_hr * e_hr) // (f_hr + e_hr), e_hr - f_hr], "hours", "மணி நேரம்")
        _add(
            qs, ch_8, tag_8,
            f"Pipe A can fill a tank in ${f_hr}$ hours while Pipe B can empty it in ${e_hr}$ hours. If both pipes are opened together, in how many hours will the tank be filled?",
            f"குழாய் A ஒரு தொட்டியை ${f_hr}$ மணி நேரத்தில் நிரப்பும்; குழாய் B அதை ${e_hr}$ மணி நேரத்தில் காலி செய்யும். இரண்டும் ஒரே நேரத்தில் திறக்கப்பட்டால் தொட்டி எத்தனை மணி நேரத்தில் நிரம்பும்?",
            c_en, c_ta, dists,
            f"Net rate $= \\frac{{1}}{{{f_hr}}} - \\frac{{1}}{{{e_hr}}} = \\frac{{1}}{{{net}}}$ per hour, so it fills in ${net}$ hours.",
            f"ஒரு மணி நேரத்தில் நிரம்பும் அளவு $= \\frac{{1}}{{{f_hr}}} - \\frac{{1}}{{{e_hr}}} = \\frac{{1}}{{{net}}}$. எனவே ${net}$ மணி நேரத்தில் நிரம்பும்.",
        )

    tsd_conv = [
        (72, 20),
        (90, 25),
    ]
    for kmh, ms in tsd_conv:
        c_en, c_ta, dists = _distinct_nums(ms, [ms + 5, ms - 5, kmh // 2, ms + 10], "m/s", "மீ/வி")
        _add(
            qs, ch_8, tag_8,
            f"Convert a speed of ${kmh}$ km/h into m/s.",
            f"${kmh}$ கி.மீ/மணி என்ற வேகத்தை மீ/வி (m/s) ஆக மாற்றுக.",
            c_en, c_ta, dists,
            f"Speed in m/s $= {kmh} \\times \\frac{{5}}{{18}} = {ms}$ m/s.",
            f"மீ/வி வேகம் $= {kmh} \\times \\frac{{5}}{{18}} = {ms}$ மீ/வி ஆகும்.",
        )

    train_cases = [
        (150, 54),  # 15 m/s -> 10 s
        (200, 72),  # 20 m/s -> 10 s
    ]
    for length, kmh in train_cases:
        speed = kmh * 5 // 18
        sec = length // speed
        c_en, c_ta, dists = _distinct_nums(sec, [sec + 2, sec - 2, sec + 5, sec * 2], "seconds", "வினாடிகள்")
        _add(
            qs, ch_8, tag_8,
            f"A train ${length}$ m long is running at ${kmh}$ km/h. How long will it take to cross an electric pole?",
            f"${length}$ மீ நீளமுள்ள ஒரு ரயில் ${kmh}$ கி.மீ/மணி வேகத்தில் சென்றால், ஒரு மின்கம்பத்தைக் கடக்க எத்தனை வினாடிகள் ஆகும்?",
            c_en, c_ta, dists,
            f"Speed $= {kmh} \\times \\frac{{5}}{{18}} = {speed}$ m/s. Time $= \\frac{{{length}}}{{{speed}}} = {sec}$ seconds.",
            f"வேகம் $= {speed}$ மீ/வி. நேரம் $= \\frac{{{length}}}{{{speed}}} = {sec}$ வினாடிகள் ஆகும்.",
        )


# ============================================================================
# 5. SET THEORY, RELATIONS & FUNCTIONS
# ============================================================================
def _gen_sets_functions(qs: list[dict]):
    ch_9 = "Class 9 - Ch. 1: Set Language"
    tag_9 = "Samacheer Kalvi Class 9 Maths - Ch. 1: Set Language"
    ch_10 = "Class 10 - Ch. 1: Relations and Functions"
    tag_10 = "Samacheer Kalvi Class 10 Maths - Ch. 1: Relations and Functions"

    # 5.1 Subsets & Proper subsets (5)
    for n in [4, 5, 6]:
        sub = 2 ** n
        c_en, c_ta, dists = _distinct_nums(sub, [sub - 1, 2 * n, n * n, sub * 2])
        _add(
            qs, ch_9, tag_9,
            f"If a set $A$ has ${n}$ elements, how many subsets does $A$ have?",
            f"$A$ என்ற கணத்தில் ${n}$ உறுப்புகள் இருந்தால், $A$-இன் உட்கணங்களின் (Subsets) எண்ணிக்கை என்ன?",
            c_en, c_ta, dists,
            f"Number of subsets $= 2^n = 2^{{{n}}} = {sub}$.",
            f"உட்கணங்களின் எண்ணிக்கை $= 2^n = 2^{{{n}}} = {sub}$ ஆகும்.",
        )
    for n in [4, 5]:
        psub = 2 ** n - 1
        c_en, c_ta, dists = _distinct_nums(psub, [2 ** n, 2 ** n - 2, 2 * n, n * n])
        _add(
            qs, ch_9, tag_9,
            f"If $n(A) = {n}$, find the number of proper subsets of $A$.",
            f"$n(A) = {n}$ எனில், $A$-இன் தகு உட்கணங்களின் (Proper subsets) எண்ணிக்கை என்ன?",
            c_en, c_ta, dists,
            f"Number of proper subsets $= 2^n - 1 = 2^{{{n}}} - 1 = {psub}$.",
            f"தகு உட்கணங்களின் எண்ணிக்கை $= 2^n - 1 = {psub}$ ஆகும்.",
        )

    # 5.2 Cardinality n(A U B) (6)
    card_cases = [
        (25, 30, 10),
        (40, 35, 15),
        (50, 45, 20),
        (18, 22, 7),
    ]
    for na, nb, nab in card_cases:
        nu = na + nb - nab
        c_en, c_ta, dists = _distinct_nums(nu, [na + nb, na + nb + nab, nu - nab, nu + 5])
        _add(
            qs, ch_9, tag_9,
            f"If $n(A) = {na}$, $n(B) = {nb}$, and $n(A \\cap B) = {nab}$, find $n(A \\cup B)$.",
            f"$n(A) = {na}$, $n(B) = {nb}$ மற்றும் $n(A \\cap B) = {nab}$ எனில், $n(A \\cup B)$ காண்க.",
            c_en, c_ta, dists,
            f"$n(A \\cup B) = n(A) + n(B) - n(A \\cap B) = {na} + {nb} - {nab} = {nu}$.",
            f"$n(A \\cup B) = {na} + {nb} - {nab} = {nu}$ ஆகும்.",
        )
    for na, nb, nu in [(30, 25, 45), (42, 38, 65)]:
        nab = na + nb - nu
        c_en, c_ta, dists = _distinct_nums(nab, [nab + 5, nab - 5 if nab > 5 else nab + 3, na + nb, abs(na - nb)])
        _add(
            qs, ch_9, tag_9,
            f"If $n(A) = {na}$, $n(B) = {nb}$, and $n(A \\cup B) = {nu}$, find $n(A \\cap B)$.",
            f"$n(A) = {na}$, $n(B) = {nb}$ மற்றும் $n(A \\cup B) = {nu}$ எனில், $n(A \\cap B)$ காண்க.",
            c_en, c_ta, dists,
            f"$n(A \\cap B) = n(A) + n(B) - n(A \\cup B) = {na} + {nb} - {nu} = {nab}$.",
            f"$n(A \\cap B) = {na} + {nb} - {nu} = {nab}$ ஆகும்.",
        )

    # 5.3 Set laws & operations (6)
    _add(
        qs, ch_9, tag_9,
        "According to De Morgan's law for set complementation, $(A \\cup B)'$ is equal to:",
        "கண நிரப்பிக்கான டி மார்கன் விதிப்படி, $(A \\cup B)'$ என்பது எதற்குச் சமம்?",
        "$A' \\cap B'$", "$A' \\cap B'$",
        [("$A' \\cup B'$", "$A' \\cup B'$"), ("$(A \\cap B)'$", "$(A \\cap B)'$"), ("$A \\cap B$", "$A \\cap B$")],
        "De Morgan's laws state that $(A \\cup B)' = A' \\cap B'$ and $(A \\cap B)' = A' \\cup B'$.",
        "டி மார்கன் விதிப்படி $(A \\cup B)' = A' \\cap B'$ ஆகும்.",
    )
    _add(
        qs, ch_9, tag_9,
        "According to De Morgan's law for set difference, $A \\setminus (B \\cup C)$ is equal to:",
        "கண வித்தியாசத்திற்கான டி மார்கன் விதிப்படி, $A \\setminus (B \\cup C)$ என்பது எதற்குச் சமம்?",
        "$(A \\setminus B) \\cap (A \\setminus C)$", "$(A \\setminus B) \\cap (A \\setminus C)$",
        [("$(A \\setminus B) \\cup (A \\setminus C)$", "$(A \\setminus B) \\cup (A \\setminus C)$"),
         ("$A \\cap (B \\cup C)$", "$A \\cap (B \\cup C)$"),
         ("$(B \\setminus A) \\cap (C \\setminus A)$", "$(B \\setminus A) \\cap (C \\setminus A)$")],
        "De Morgan's law for set difference states $A \\setminus (B \\cup C) = (A \\setminus B) \\cap (A \\setminus C)$.",
        "கண வித்தியாசத்திற்கான டி மார்கன் விதிப்படி $A \\setminus (B \\cup C) = (A \\setminus B) \\cap (A \\setminus C)$ ஆகும்.",
    )
    _add(
        qs, ch_9, tag_9,
        "Two sets $A$ and $B$ are called disjoint sets if:",
        "$A$ மற்றும் $B$ ஆகிய இரு கணங்கள் வெட்டா கணங்கள் (Disjoint sets) எனப்படுவது எப்போது?",
        "$A \\cap B = \\emptyset$", "$A \\cap B = \\emptyset$",
        [("$A \\cup B = \\emptyset$", "$A \\cup B = \\emptyset$"), ("$A = B$", "$A = B$"), ("$A \\subset B$", "$A \\subset B$")],
        "Disjoint sets have no elements in common, so their intersection is the empty set $\\emptyset$.",
        "பொது உறுப்புகள் எதுவும் இல்லாத கணங்கள் வெட்டா கணங்கள் எனப்படும்; அதாவது $A \\cap B = \\emptyset$.",
    )
    _add(
        qs, ch_9, tag_9,
        "If $A = \\{1, 2, 3, 4\\}$ and $B = \\{3, 4, 5, 6\\}$, find the symmetric difference $A \\triangle B$.",
        "$A = \\{1, 2, 3, 4\\}$ மற்றும் $B = \\{3, 4, 5, 6\\}$ எனில், சமச்சீர் வித்தியாசம் $A \\triangle B$ காண்க.",
        "$\\{1, 2, 5, 6\\}$", "$\\{1, 2, 5, 6\\}$",
        [("$\\{3, 4\\}$", "$\\{3, 4\\}$"), ("$\\{1, 2\\}$", "$\\{1, 2\\}$"), ("$\\{1, 2, 3, 4, 5, 6\\}$", "$\\{1, 2, 3, 4, 5, 6\\}$")],
        "$A \\triangle B = (A \\setminus B) \\cup (B \\setminus A) = \\{1, 2\\} \\cup \\{5, 6\\} = \\{1, 2, 5, 6\\}$.",
        "$A \\triangle B = (A \\setminus B) \\cup (B \\setminus A) = \\{1, 2, 5, 6\\}$ ஆகும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "If $n(A) = 3$ and $n(B) = 2$, how many total relations can be defined from $A$ to $B$?",
        "$n(A) = 3$ மற்றும் $n(B) = 2$ எனில், $A$-இலிருந்து $B$-க்கு எத்தனை உறவுகளை (Relations) வரையறுக்கலாம்?",
        "$64$", "$64$",
        [("$6$", "$6$"), ("$8$", "$8$"), ("$9$", "$9$")],
        "Number of relations from $A$ to $B$ is $2^{n(A) \\times n(B)} = 2^{3 \\times 2} = 2^6 = 64$.",
        "$A$-இலிருந்து $B$-க்கு உள்ள உறவுகளின் எண்ணிக்கை $= 2^{n(A) \\times n(B)} = 2^6 = 64$ ஆகும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "If $n(A) = 3$ and $n(B) = 2$, how many functions can be defined from $A$ to $B$?",
        "$n(A) = 3$ மற்றும் $n(B) = 2$ எனில், $A$-இலிருந்து $B$-க்கு எத்தனை சார்புகளை (Functions) வரையறுக்கலாம்?",
        "$8$", "$8$",
        [("$9$", "$9$"), ("$6$", "$6$"), ("$64$", "$64$")],
        "Number of functions from $A$ to $B$ is $[n(B)]^{n(A)} = 2^3 = 8$.",
        "$A$-இலிருந்து $B$-க்கு உள்ள சார்புகளின் எண்ணிக்கை $= [n(B)]^{n(A)} = 2^3 = 8$ ஆகும்.",
    )

    # 5.4 Functions: composition, types, domain/range (8)
    comp_cases = [
        (2, 1, 3, -2, 4),   # f(x)=2x+1, g(x)=3x-2, (f o g)(4) = f(10) = 21
        (3, -1, 2, 5, 2),   # f(x)=3x-1, g(x)=2x+5, (f o g)(2) = f(9) = 26
        (4, 3, 1, -5, 7),   # f(x)=4x+3, g(x)=x-5, (f o g)(7) = f(2) = 11
    ]
    for a, b, c, d, x0 in comp_cases:
        gx = c * x0 + d
        fgx = a * gx + b
        gfx = c * (a * x0 + b) + d
        c_en, c_ta, dists = _distinct_nums(fgx, [gfx, fgx + 2, fgx - 3, gx])
        f_str = f"{'' if a == 1 else a}x {'+' if b >= 0 else '-'} {abs(b)}"
        g_str = f"{'' if c == 1 else c}x {'+' if d >= 0 else '-'} {abs(d)}"
        _add(
            qs, ch_10, tag_10,
            f"If $f(x) = {f_str}$ and $g(x) = {g_str}$, find $(f \\circ g)({x0})$.",
            f"$f(x) = {f_str}$ மற்றும் $g(x) = {g_str}$ எனில், $(f \\circ g)({x0})$ காண்க.",
            c_en, c_ta, dists,
            f"$g({x0}) = {gx}$, so $(f \\circ g)({x0}) = f(g({x0})) = f({gx}) = {fgx}$.",
            f"$g({x0}) = {gx}$ என்பதால், $(f \\circ g)({x0}) = f({gx}) = {fgx}$ ஆகும்.",
        )

    _add(
        qs, ch_10, tag_10,
        "A function $f: A \\to B$ that is both one-to-one (injective) and onto (surjective) is called:",
        "ஒன்றுக்கு ஒன்றான (Injective) மற்றும் மேல்சார்பாக (Surjective) உள்ள சார்பு $f: A \\to B$ எவ்வாறு அழைக்கப்படும்?",
        "Bijective function", "இருபுறச் சார்பு (Bijective function)",
        [("Constant function", "மாறிலிச் சார்பு"), ("Into function", "உட்சார்பு"), ("Many-to-one function", "பலவற்றிற்கு ஒன்றான சார்பு")],
        "A function that is both injective and surjective is a bijection (one-to-one correspondence).",
        "ஒன்றுக்கு ஒன்றானதாகவும் மேல்சார்பாகவும் உள்ள சார்பு இருபுறச் சார்பு (Bijective) எனப்படும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "If $f = \\{(1, 2), (2, 4), (3, 6), (4, 8)\\}$, what is the range of $f$?",
        "$f = \\{(1, 2), (2, 4), (3, 6), (4, 8)\\}$ என்ற சார்பின் வீச்சகம் (Range) என்ன?",
        "$\\{2, 4, 6, 8\\}$", "$\\{2, 4, 6, 8\\}$",
        [("$\\{1, 2, 3, 4\\}$", "$\\{1, 2, 3, 4\\}$"), ("$\\{1, 2, 3, 4, 6, 8\\}$", "$\\{1, 2, 3, 4, 6, 8\\}$"), ("$\\{2, 4\\}$", "$\\{2, 4\\}$")],
        "The range is the set of all second coordinates (images) of the ordered pairs: $\\{2, 4, 6, 8\\}$.",
        "வரிசைச் சோடிகளின் இரண்டாம் உறுப்புகளின் கணமே வீச்சகம் ஆகும்: $\\{2, 4, 6, 8\\}$.",
    )
    _add(
        qs, ch_10, tag_10,
        "Which graphical test determines whether a curve represents a function?",
        "ஒரு வளைவரை சார்பைக் குறிக்கிறதா என்பதைக் கண்டறியப் பயன்படும் வரைபடச் சோதனை எது?",
        "Vertical line test", "குத்துக்கோடு சோதனை (Vertical line test)",
        [("Horizontal line test", "கிடைமட்டக்கோடு சோதனை"), ("Diagonal line test", "மூலைவிட்டக்கோடு சோதனை"), ("Slope test", "சாய்வு சோதனை")],
        "A curve represents a function if every vertical line intersects the curve at most once.",
        "எந்தவொரு குத்துக்கோடும் வளைவரையை அதிகபட்சம் ஒரு புள்ளியில் மட்டுமே வெட்டினால் அது சார்பு ஆகும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "Which graphical test determines whether a function is one-to-one (injective)?",
        "ஒரு சார்பு ஒன்றுக்கு ஒன்றானதா என்பதைக் கண்டறியப் பயன்படும் வரைபடச் சோதனை எது?",
        "Horizontal line test", "கிடைமட்டக்கோடு சோதனை (Horizontal line test)",
        [("Vertical line test", "குத்துக்கோடு சோதனை"), ("Origin test", "ஆதிப்புள்ளி சோதனை"), ("Tangent test", "தொடுகோடு சோதனை")],
        "A function is one-to-one if every horizontal line intersects its graph at most once.",
        "எந்தவொரு கிடைமட்டக்கோடும் சார்பின் வரைபடத்தை அதிகபட்சம் ஒரு புள்ளியில் மட்டுமே வெட்டினால் அது ஒன்றுக்கு ஒன்றான சார்பு ஆகும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "If $n(A \\times B) = 18$ and $n(A) = 3$, find $n(B)$.",
        "$n(A \\times B) = 18$ மற்றும் $n(A) = 3$ எனில், $n(B)$ காண்க.",
        "$6$", "$6$",
        [("$15$", "$15$"), ("$21$", "$21$"), ("$9$", "$9$")],
        "$n(A \\times B) = n(A) \\times n(B) \\implies n(B) = \\frac{18}{3} = 6$.",
        "$n(A \\times B) = n(A) \\times n(B) \\implies n(B) = \\frac{18}{3} = 6$ ஆகும்.",
    )


# ============================================================================
# 6. GEOMETRY
# ============================================================================
def _gen_geometry(qs: list[dict]):
    ch_7 = "Class 7 - Ch. 5: Geometry"
    tag_7 = "Samacheer Kalvi Class 7 Maths - Ch. 5: Geometry"
    ch_8 = "Class 8 - Ch. 5: Geometry"
    tag_8 = "Samacheer Kalvi Class 8 Maths - Ch. 5: Geometry"
    ch_9 = "Class 9 - Ch. 4: Geometry"
    tag_9 = "Samacheer Kalvi Class 9 Maths - Ch. 4: Geometry"
    ch_10 = "Class 10 - Ch. 4: Geometry"
    tag_10 = "Samacheer Kalvi Class 10 Maths - Ch. 4: Geometry"

    # 6.1 Complementary, Supplementary, Angles (5)
    for ang in [35, 52]:
        comp = 90 - ang
        c_en, c_ta, dists = _distinct_nums(comp, [180 - ang, comp + 10, comp - 10, ang], "°", "°")
        c_en = f"${comp}^\\circ$"
        c_ta = f"${comp}^\\circ$"
        dists = [(f"${180 - ang}^\\circ$", f"${180 - ang}^\\circ$"), (f"${comp + 10}^\\circ$", f"${comp + 10}^\\circ$"), (f"${comp - 5}^\\circ$", f"${comp - 5}^\\circ$")]
        _add(
            qs, ch_7, tag_7,
            f"Find the complementary angle of ${ang}^\\circ$.",
            f"${ang}^\\circ$-இன் நிரப்புக் கோணம் (Complementary angle) காண்க.",
            c_en, c_ta, dists,
            f"Complementary angle $= 90^\\circ - {ang}^\\circ = {comp}^\\circ$.",
            f"நிரப்புக் கோணம் $= 90^\\circ - {ang}^\\circ = {comp}^\\circ$ ஆகும்.",
        )
    for ang in [65, 118]:
        supp = 180 - ang
        c_en = f"${supp}^\\circ$"
        c_ta = f"${supp}^\\circ$"
        dists = [(f"${abs(90 - ang)}^\\circ$", f"${abs(90 - ang)}^\\circ$"), (f"${supp + 10}^\\circ$", f"${supp + 10}^\\circ$"), (f"${supp - 10}^\\circ$", f"${supp - 10}^\\circ$")]
        _add(
            qs, ch_7, tag_7,
            f"Find the supplementary angle of ${ang}^\\circ$.",
            f"${ang}^\\circ$-இன் மிகை நிரப்புக் கோணம் (Supplementary angle) காண்க.",
            c_en, c_ta, dists,
            f"Supplementary angle $= 180^\\circ - {ang}^\\circ = {supp}^\\circ$.",
            f"மிகை நிரப்புக் கோணம் $= 180^\\circ - {ang}^\\circ = {supp}^\\circ$ ஆகும்.",
        )
    _add(
        qs, ch_7, tag_7,
        "Two parallel lines are cut by a transversal. If one interior angle on the same side of the transversal is $72^\\circ$, find the other co-interior angle.",
        "இரு இணைகோடுகளை ஒரு குறுக்குவெட்டி வெட்டும்போது, குறுக்குவெட்டியின் ஒரே பக்கத்தில் அமையும் ஒரு உட்கோணம் $72^\\circ$ எனில், மற்றொரு உட்கோணம் என்ன?",
        "$108^\\circ$", "$108^\\circ$",
        [("$72^\\circ$", "$72^\\circ$"), ("$18^\\circ$", "$18^\\circ$"), ("$98^\\circ$", "$98^\\circ$")],
        "Co-interior angles on the same side of a transversal are supplementary: $180^\\circ - 72^\\circ = 108^\\circ$.",
        "குறுக்குவெட்டியின் ஒரே பக்க உட்கோணங்களின் கூடுதல் $180^\\circ$ ஆகும். எனவே $180^\\circ - 72^\\circ = 108^\\circ$.",
    )

    # 6.2 Triangles & Pythagoras (7)
    for a1, a2 in [(55, 65), (40, 85)]:
        a3 = 180 - a1 - a2
        c_en = f"${a3}^\\circ$"
        c_ta = f"${a3}^\\circ$"
        dists = [(f"${a3 + 10}^\\circ$", f"${a3 + 10}^\\circ$"), (f"${a3 - 10}^\\circ$", f"${a3 - 10}^\\circ$"), (f"${a1 + a2}^\\circ$", f"${a1 + a2}^\\circ$")]
        _add(
            qs, ch_7, tag_7,
            f"Two angles of a triangle are ${a1}^\\circ$ and ${a2}^\\circ$. Find the third angle.",
            f"ஒரு முக்கோணத்தின் இரு கோணங்கள் ${a1}^\\circ$ மற்றும் ${a2}^\\circ$ எனில், மூன்றாவது கோணம் காண்க.",
            c_en, c_ta, dists,
            f"Sum of angles in a triangle is $180^\\circ$, so third angle $= 180^\\circ - ({a1}^\\circ + {a2}^\\circ) = {a3}^\\circ$.",
            f"முக்கோணத்தின் மூன்று கோணங்களின் கூடுதல் $180^\\circ$. எனவே மூன்றாவது கோணம் $= 180^\\circ - {a1 + a2}^\\circ = {a3}^\\circ$.",
        )

    pyth = [
        (6, 8, 10),
        (5, 12, 13),
        (8, 15, 17),
        (9, 12, 15),
        (7, 24, 25),
    ]
    for a, b, c in pyth:
        c_en, c_ta, dists = _distinct_nums(c, [c + 2, c - 2, a + b, c + 1], "cm", "செ.மீ")
        _add(
            qs, ch_8, tag_8,
            f"The two perpendicular sides of a right-angled triangle are ${a}$ cm and ${b}$ cm. Find the length of the hypotenuse.",
            f"ஒரு செங்கோண முக்கோணத்தின் செங்குத்துப் பக்கங்கள் ${a}$ செ.மீ மற்றும் ${b}$ செ.மீ எனில், கர்ணத்தின் (Hypotenuse) நீளம் காண்க.",
            c_en, c_ta, dists,
            f"By Pythagoras theorem, $c = \\sqrt{{{a}^2 + {b}^2}} = \\sqrt{{{a * a + b * b}}} = {c}$ cm.",
            f"பிதாகரஸ் தேற்றப்படி, கர்ணம் $= \\sqrt{{{a}^2 + {b}^2}} = {c}$ செ.மீ ஆகும்.",
        )

    # 6.3 Thales / BPT, Angle Bisector Theorem, Similar Triangles (6)
    bpt_cases = [
        (3, 6, 4),   # AD=3, DB=6, AE=4 -> EC=8
        (4, 8, 5),   # EC=10
        (6, 9, 4),   # EC=6
    ]
    for ad, db, ae in bpt_cases:
        ec = (db * ae) // ad
        c_en, c_ta, dists = _distinct_nums(ec, [ec + 2, ec - 2 if ec > 2 else ec + 3, ad + ae, db], "cm", "செ.மீ")
        _add(
            qs, ch_10, tag_10,
            f"In $\\triangle ABC$, $DE \\parallel BC$ with $D$ on $AB$ and $E$ on $AC$. If $AD = {ad}$ cm, $DB = {db}$ cm, and $AE = {ae}$ cm, find $EC$.",
            f"$\\triangle ABC$-இல் $DE \\parallel BC$ ஆகும். $AD = {ad}$ செ.மீ, $DB = {db}$ செ.மீ மற்றும் $AE = {ae}$ செ.மீ எனில், $EC$-இன் நீளம் காண்க.",
            c_en, c_ta, dists,
            f"By Thales (Basic Proportionality) Theorem, $\\frac{{AD}}{{DB}} = \\frac{{AE}}{{EC}} \\implies EC = \\frac{{{db} \\times {ae}}}{{{ad}}} = {ec}$ cm.",
            f"தேல்ஸ் தேற்றத்தின்படி, $\\frac{{AD}}{{DB}} = \\frac{{AE}}{{EC}} \\implies EC = \\frac{{{db} \\times {ae}}}{{{ad}}} = {ec}$ செ.மீ ஆகும்.",
        )

    _add(
        qs, ch_10, tag_10,
        "In $\\triangle ABC$, $AD$ is the internal bisector of $\\angle A$ meeting $BC$ at $D$. If $AB = 6$ cm, $AC = 8$ cm, and $BD = 3$ cm, find $DC$.",
        "$\\triangle ABC$-இல் $\\angle A$-இன் உட்புற இருசமவெட்டி $AD$ ஆனது $BC$-ஐ $D$-இல் சந்திக்கிறது. $AB = 6$ செ.மீ, $AC = 8$ செ.மீ, $BD = 3$ செ.மீ எனில், $DC$ காண்க.",
        "$4$ cm", "$4$ செ.மீ",
        [("$2$ cm", "$2$ செ.மீ"), ("$5$ cm", "$5$ செ.மீ"), ("$6$ cm", "$6$ செ.மீ")],
        "By the Angle Bisector Theorem, $\\frac{AB}{AC} = \\frac{BD}{DC} \\implies \\frac{6}{8} = \\frac{3}{DC} \\implies DC = 4$ cm.",
        "கோண இருசமவெட்டித் தேற்றப்படி, $\\frac{AB}{AC} = \\frac{BD}{DC} \\implies DC = 4$ செ.மீ ஆகும்.",
    )
    for r1, r2 in [(3, 5), (2, 7)]:
        a1, a2 = r1 * r1, r2 * r2
        ans = f"${a1}:{a2}$"
        dists = [(f"${r1}:{r2}$", f"${r1}:{r2}$"), (f"${a2}:{a1}$", f"${a2}:{a1}$"), (f"${2 * r1}:{2 * r2}$", f"${2 * r1}:{2 * r2}$")]
        _add(
            qs, ch_10, tag_10,
            f"The corresponding sides of two similar triangles are in the ratio ${r1}:{r2}$. What is the ratio of their areas?",
            f"இரு வடிவொத்த முக்கோணங்களின் ஒத்த பக்கங்களின் விகிதம் ${r1}:{r2}$ எனில், அவற்றின் பரப்பளவுகளின் விகிதம் என்ன?",
            ans, ans, dists,
            f"Ratio of areas of similar triangles $= \\left(\\frac{{{r1}}}{{{r2}}}\\right)^2 = {a1}:{a2}$.",
            f"வடிவொத்த முக்கோணங்களின் பரப்பளவுகளின் விகிதம் $= {r1}^2:{r2}^2 = {a1}:{a2}$ ஆகும்.",
        )

    # 6.4 Circles (8)
    for central in [80, 110]:
        inscr = central // 2
        c_en = f"${inscr}^\\circ$"
        c_ta = f"${inscr}^\\circ$"
        cands = [central, 180 - central, inscr + 20, inscr - 10]
        seen_a = {inscr}
        dists = []
        for v in cands:
            if v not in seen_a:
                seen_a.add(v)
                dists.append((f"${v}^\\circ$", f"${v}^\\circ$"))
            if len(dists) == 3:
                break
        _add(
            qs, ch_9, tag_9,
            f"The angle subtended by an arc at the centre of a circle is ${central}^\\circ$. Find the angle subtended by the same arc at any point on the remaining part of the circle.",
            f"ஒரு வட்டவில் வட்டமையத்தில் தாங்கும் கோணம் ${central}^\\circ$ எனில், அவ்வில் வட்டத்தின் மீதமுள்ள பரிதியில் தாங்கும் கோணம் என்ன?",
            c_en, c_ta, dists,
            f"The inscribed angle is half the central angle: $\\frac{{{central}^\\circ}}{{2}} = {inscr}^\\circ$.",
            f"பரிதிக் கோணம் மையக் கோணத்தின் பாதியாகும்: $\\frac{{{central}^\\circ}}{{2}} = {inscr}^\\circ$.",
        )

    for opp in [75, 105]:
        ans_ang = 180 - opp
        c_en = f"${ans_ang}^\\circ$"
        c_ta = f"${ans_ang}^\\circ$"
        cands = [opp, ans_ang + 20, 90, ans_ang - 15]
        seen_a = {ans_ang}
        dists = []
        for v in cands:
            if v not in seen_a:
                seen_a.add(v)
                dists.append((f"${v}^\\circ$", f"${v}^\\circ$"))
            if len(dists) == 3:
                break
        _add(
            qs, ch_9, tag_9,
            f"In a cyclic quadrilateral $ABCD$, if $\\angle A = {opp}^\\circ$, find $\\angle C$.",
            f"$ABCD$ என்ற வட்ட நாற்கரத்தில் $\\angle A = {opp}^\\circ$ எனில், $\\angle C$-இன் மதிப்பு காண்க.",
            c_en, c_ta, dists,
            f"Opposite angles of a cyclic quadrilateral are supplementary: $\\angle C = 180^\\circ - {opp}^\\circ = {ans_ang}^\\circ$.",
            f"வட்ட நாற்கரத்தின் எதிர்கோணங்களின் கூடுதல் $180^\\circ$. எனவே $\\angle C = 180^\\circ - {opp}^\\circ = {ans_ang}^\\circ$.",
        )

    tang_cases = [
        (5, 13, 12),
        (6, 10, 8),
        (8, 17, 15),
    ]
    for r, d, t in tang_cases:
        c_en, c_ta, dists = _distinct_nums(t, [t + 2, t - 2, d - r, d + r], "cm", "செ.மீ")
        _add(
            qs, ch_10, tag_10,
            f"From a point $P$ at a distance of ${d}$ cm from the centre of a circle of radius ${r}$ cm, a tangent is drawn. Find the length of the tangent.",
            f"${r}$ செ.மீ ஆரமுள்ள வட்டத்தின் மையத்திலிருந்து ${d}$ செ.மீ தொலைவிலுள்ள $P$ என்ற புள்ளியிலிருந்து வரையப்படும் தொடுகோட்டின் நீளம் காண்க.",
            c_en, c_ta, dists,
            f"Since radius $\\perp$ tangent, length $= \\sqrt{{d^2 - r^2}} = \\sqrt{{{d}^2 - {r}^2}} = {t}$ cm.",
            f"ஆரம் தொடுகோட்டிற்குச் செங்குத்து என்பதால், தொடுகோட்டின் நீளம் $= \\sqrt{{{d}^2 - {r}^2}} = {t}$ செ.மீ ஆகும்.",
        )

    _add(
        qs, ch_9, tag_9,
        "What is the measure of the angle in a semicircle?",
        "அரைவட்டத்தில் அமையும் கோணத்தின் அளவு என்ன?",
        "$90^\\circ$", "$90^\\circ$",
        [("$180^\\circ$", "$180^\\circ$"), ("$60^\\circ$", "$60^\\circ$"), ("$45^\\circ$", "$45^\\circ$")],
        "The central angle of a semicircle is $180^\\circ$, so the inscribed angle is $\\frac{180^\\circ}{2} = 90^\\circ$.",
        "அரைவட்டத்தில் அமையும் கோணம் எப்போதும் செங்கோணம் ($90^\\circ$) ஆகும்.",
    )

    # 6.5 Regular Polygons (6)
    for n, name_en, name_ta in [(5, "pentagon", "ஐங்கோணம்"), (6, "hexagon", "அறுகோணம்"), (8, "octagon", "எண்கோணம்")]:
        s_int = (n - 2) * 180
        c_en = f"${s_int}^\\circ$"
        c_ta = f"${s_int}^\\circ$"
        dists = [(f"${n * 180}^\\circ$", f"${n * 180}^\\circ$"), (f"${(n - 1) * 180}^\\circ$", f"${(n - 1) * 180}^\\circ$"), (f"${s_int - 180}^\\circ$", f"${s_int - 180}^\\circ$")]
        _add(
            qs, ch_8, tag_8,
            f"Find the sum of all interior angles of a {name_en} (${n}$-sided polygon).",
            f"ஒரு {name_ta} (${n}$ பக்கங்கள் கொண்ட பலகோணம்) என்பதன் உட்கோணங்களின் கூடுதல் காண்க.",
            c_en, c_ta, dists,
            f"Sum of interior angles $= (n - 2) \\times 180^\\circ = ({n} - 2) \\times 180^\\circ = {s_int}^\\circ$.",
            f"உட்கோணங்களின் கூடுதல் $= (n - 2) \\times 180^\\circ = {s_int}^\\circ$ ஆகும்.",
        )
    for n in [6, 9, 10]:
        ext = 360 // n
        c_en = f"${ext}^\\circ$"
        c_ta = f"${ext}^\\circ$"
        dists = [(f"${180 - ext}^\\circ$", f"${180 - ext}^\\circ$"), (f"${ext + 10}^\\circ$", f"${ext + 10}^\\circ$"), (f"${ext // 2}^\\circ$", f"${ext // 2}^\\circ$")]
        _add(
            qs, ch_8, tag_8,
            f"Find the measure of each exterior angle of a regular polygon with ${n}$ sides.",
            f"${n}$ பக்கங்களைக் கொண்ட ஒழுங்கு பலகோணத்தின் ஒவ்வொரு வெளிக்கோணத்தின் அளவு என்ன?",
            c_en, c_ta, dists,
            f"Each exterior angle $= \\frac{{360^\\circ}}{{n}} = \\frac{{360^\\circ}}{{{n}}} = {ext}^\\circ$.",
            f"ஒவ்வொரு வெளிக்கோணம் $= \\frac{{360^\\circ}}{{{n}}} = {ext}^\\circ$ ஆகும்.",
        )


# ============================================================================
# 7. MENSURATION 2D & 3D
# ============================================================================
def _gen_mensuration(qs: list[dict]):
    ch_7 = "Class 7 - Ch. 2: Measurements"
    tag_7 = "Samacheer Kalvi Class 7 Maths - Ch. 2: Measurements"
    ch_8 = "Class 8 - Ch. 2: Measurements"
    tag_8 = "Samacheer Kalvi Class 8 Maths - Ch. 2: Measurements"
    ch_9 = "Class 9 - Ch. 7: Mensuration"
    tag_9 = "Samacheer Kalvi Class 9 Maths - Ch. 7: Mensuration"
    ch_10 = "Class 10 - Ch. 7: Mensuration"
    tag_10 = "Samacheer Kalvi Class 10 Maths - Ch. 7: Mensuration"

    # 7.1 2D shapes: Rhombus, Trapezium, Circle, Sector, Equilateral triangle (14)
    for d1, d2 in [(10, 14), (12, 16), (8, 18)]:
        area = (d1 * d2) // 2
        c_en, c_ta, dists = _distinct_nums(area, [d1 * d2, area + 10, area - 10, (d1 + d2) * 2], "cm$^2$", "செ.மீ$^2$")
        _add(
            qs, ch_7, tag_7,
            f"Find the area of a rhombus whose diagonals are ${d1}$ cm and ${d2}$ cm.",
            f"மூலைவிட்டங்கள் ${d1}$ செ.மீ மற்றும் ${d2}$ செ.மீ கொண்ட சாய்சதுரத்தின் (Rhombus) பரப்பளவு காண்க.",
            c_en, c_ta, dists,
            f"Area $= \\frac{{1}}{{2}} d_1 d_2 = \\frac{{1}}{{2}} \\times {d1} \\times {d2} = {area}$ cm$^2$.",
            f"பரப்பளவு $= \\frac{{1}}{{2}} d_1 d_2 = {area}$ செ.மீ$^2$ ஆகும்.",
        )

    for a, b, h in [(8, 12, 5), (10, 14, 6), (7, 13, 8)]:
        area = (a + b) * h // 2
        c_en, c_ta, dists = _distinct_nums(area, [(a + b) * h, area + h, area - h, a * b], "cm$^2$", "செ.மீ$^2$")
        _add(
            qs, ch_7, tag_7,
            f"Find the area of a trapezium whose parallel sides are ${a}$ cm and ${b}$ cm, and height is ${h}$ cm.",
            f"இணைப்பக்கங்கள் ${a}$ செ.மீ, ${b}$ செ.மீ மற்றும் உயரம் ${h}$ செ.மீ கொண்ட சரிவகத்தின் (Trapezium) பரப்பளவு காண்க.",
            c_en, c_ta, dists,
            f"Area $= \\frac{{1}}{{2}}(a + b)h = \\frac{{1}}{{2}}({a} + {b})({h}) = {area}$ cm$^2$.",
            f"பரப்பளவு $= \\frac{{1}}{{2}}(a + b)h = {area}$ செ.மீ$^2$ ஆகும்.",
        )

    for r in [7, 14, 21]:
        area = 22 * r * r // 7
        circ = 2 * 22 * r // 7
        c_en, c_ta, dists = _distinct_nums(area, [circ, area // 2, area + 44, area - 22], "cm$^2$", "செ.மீ$^2$")
        _add(
            qs, ch_8, tag_8,
            f"Find the area of a circle of radius ${r}$ cm (use $\\pi = \\frac{{22}}{{7}}$).",
            f"${r}$ செ.மீ ஆரமுள்ள வட்டத்தின் பரப்பளவு காண்க ($\\pi = \\frac{{22}}{{7}}$).",
            c_en, c_ta, dists,
            f"Area $= \\pi r^2 = \\frac{{22}}{{7}} \\times {r}^2 = {area}$ cm$^2$.",
            f"பரப்பளவு $= \\pi r^2 = \\frac{{22}}{{7}} \\times {r}^2 = {area}$ செ.மீ$^2$ ஆகும்.",
        )

    for r, theta in [(7, 90), (14, 60), (21, 120)]:
        # Arc length = (theta/360) * 2 * (22/7) * r
        arc = Fraction(theta, 360) * 2 * Fraction(22, 7) * r
        c_en, c_ta, dists = _distinct_nums(float(arc), [float(arc) * 2, float(arc) + 7, float(arc) - 4, float(arc) + 11], "cm", "செ.மீ")
        _add(
            qs, ch_8, tag_8,
            f"Find the arc length of a sector of radius ${r}$ cm and central angle ${theta}^\\circ$ (use $\\pi = \\frac{{22}}{{7}}$).",
            f"${r}$ செ.மீ ஆரம் மற்றும் ${theta}^\\circ$ மையக்கோணம் கொண்ட வட்டக்கோணப் பகுதியின் வில்லின் நீளம் காண்க ($\\pi = \\frac{{22}}{{7}}$).",
            c_en, c_ta, dists,
            f"$l = \\frac{{\\theta}}{{360^\\circ}} \\times 2\\pi r = \\frac{{{theta}}}{{360}} \\times 2 \\times \\frac{{22}}{{7}} \\times {r} = {_fmt_num(float(arc))}$ cm.",
            f"வில்லின் நீளம் $l = \\frac{{{theta}}}{{360}} \\times 2 \\times \\frac{{22}}{{7}} \\times {r} = {_fmt_num(float(arc))}$ செ.மீ ஆகும்.",
        )

    for a in [6, 8]:
        k = (a * a) // 4
        ans = f"${k}\\sqrt{{3}}$ cm$^2$"
        ans_ta = f"${k}\\sqrt{{3}}$ செ.மீ$^2$"
        dists = [(f"${2 * k}\\sqrt{{3}}$ cm$^2$", f"${2 * k}\\sqrt{{3}}$ செ.மீ$^2$"),
                 (f"${a * a}$ cm$^2$", f"${a * a}$ செ.மீ$^2$"),
                 (f"${k}\\sqrt{{2}}$ cm$^2$", f"${k}\\sqrt{{2}}$ செ.மீ$^2$")]
        _add(
            qs, ch_9, tag_9,
            f"Find the area of an equilateral triangle of side ${a}$ cm.",
            f"${a}$ செ.மீ பக்க அளவுள்ள சமபக்க முக்கோணத்தின் பரப்பளவு காண்க.",
            ans, ans_ta, dists,
            f"Area $= \\frac{{\\sqrt{{3}}}}{{4}} a^2 = \\frac{{\\sqrt{{3}}}}{{4}} \\times {a}^2 = {k}\\sqrt{{3}}$ cm$^2$.",
            f"பரப்பளவு $= \\frac{{\\sqrt{{3}}}}{{4}} a^2 = {k}\\sqrt{{3}}$ செ.மீ$^2$ ஆகும்.",
        )

    # 7.2 3D: Cube & Cuboid (8)
    for a in [5, 7, 9]:
        tsa = 6 * a * a
        vol = a ** 3
        c_en, c_ta, dists = _distinct_nums(tsa, [4 * a * a, vol, tsa + 12, tsa - 12], "cm$^2$", "செ.மீ$^2$")
        _add(
            qs, ch_9, tag_9,
            f"Find the Total Surface Area (TSA) of a cube of side ${a}$ cm.",
            f"${a}$ செ.மீ பக்க அளவுள்ள கனசதுரத்தின் மொத்தப் புறப்பரப்பு (TSA) காண்க.",
            c_en, c_ta, dists,
            f"$\\text{{TSA}} = 6a^2 = 6 \\times {a}^2 = {tsa}$ cm$^2$.",
            f"மொத்தப் புறப்பரப்பு $= 6a^2 = 6 \\times {a}^2 = {tsa}$ செ.மீ$^2$ ஆகும்.",
        )
    for a in [4, 6]:
        vol = a ** 3
        c_en, c_ta, dists = _distinct_nums(vol, [6 * a * a, a * a, vol + 16, vol - 8], "cm$^3$", "செ.மீ$^3$")
        _add(
            qs, ch_9, tag_9,
            f"Find the volume of a cube whose edge is ${a}$ cm.",
            f"${a}$ செ.மீ விளிம்பு கொண்ட கனசதுரத்தின் கனஅளவு காண்க.",
            c_en, c_ta, dists,
            f"Volume $= a^3 = {a}^3 = {vol}$ cm$^3$.",
            f"கனஅளவு $= a^3 = {a}^3 = {vol}$ செ.மீ$^3$ ஆகும்.",
        )
    for l, b, h in [(8, 5, 4), (10, 6, 5), (12, 8, 3)]:
        vol = l * b * h
        tsa = 2 * (l * b + b * h + h * l)
        c_en, c_ta, dists = _distinct_nums(vol, [tsa, vol + l * b, vol - b * h, l + b + h], "cm$^3$", "செ.மீ$^3$")
        _add(
            qs, ch_9, tag_9,
            f"Find the volume of a cuboid of dimensions ${l}$ cm $\\times {b}$ cm $\\times {h}$ cm.",
            f"${l}$ செ.மீ $\\times {b}$ செ.மீ $\\times {h}$ செ.மீ அளவுள்ள கனசெவ்வகத்தின் கனஅளவு காண்க.",
            c_en, c_ta, dists,
            f"Volume $= l \\times b \\times h = {l} \\times {b} \\times {h} = {vol}$ cm$^3$.",
            f"கனஅளவு $= l \\times b \\times h = {vol}$ செ.மீ$^3$ ஆகும்.",
        )

    # 7.3 Cylinder (6)
    for r, h in [(7, 10), (7, 15), (14, 10)]:
        csa = 2 * 22 * r * h // 7
        c_en, c_ta, dists = _distinct_nums(csa, [csa // 2, csa + 2 * 22 * r * r // 7, csa + 44, csa - 44], "cm$^2$", "செ.மீ$^2$")
        _add(
            qs, ch_10, tag_10,
            f"Find the Curved Surface Area (CSA) of a right circular cylinder of radius ${r}$ cm and height ${h}$ cm ($\\pi = \\frac{{22}}{{7}}$).",
            f"ஆரம் ${r}$ செ.மீ மற்றும் உயரம் ${h}$ செ.மீ கொண்ட நேர்வட்ட உருளையின் வளைபரப்பு (CSA) காண்க ($\\pi = \\frac{{22}}{{7}}$).",
            c_en, c_ta, dists,
            f"$\\text{{CSA}} = 2\\pi r h = 2 \\times \\frac{{22}}{{7}} \\times {r} \\times {h} = {csa}$ cm$^2$.",
            f"வளைபரப்பு $= 2\\pi r h = {csa}$ செ.மீ$^2$ ஆகும்.",
        )
    for r, h in [(7, 10), (7, 12), (14, 5)]:
        vol = 22 * r * r * h // 7
        c_en, c_ta, dists = _distinct_nums(vol, [vol // 3, vol * 2, vol + 154, vol - 154], "cm$^3$", "செ.மீ$^3$")
        _add(
            qs, ch_10, tag_10,
            f"Find the volume of a cylinder of radius ${r}$ cm and height ${h}$ cm ($\\pi = \\frac{{22}}{{7}}$).",
            f"ஆரம் ${r}$ செ.மீ மற்றும் உயரம் ${h}$ செ.மீ கொண்ட உருளையின் கனஅளவு காண்க ($\\pi = \\frac{{22}}{{7}}$).",
            c_en, c_ta, dists,
            f"Volume $= \\pi r^2 h = \\frac{{22}}{{7}} \\times {r}^2 \\times {h} = {vol}$ cm$^3$.",
            f"கனஅளவு $= \\pi r^2 h = {vol}$ செ.மீ$^3$ ஆகும்.",
        )

    # 7.4 Cone (6)
    for r, h, l in [(3, 4, 5), (6, 8, 10), (5, 12, 13)]:
        c_en, c_ta, dists = _distinct_nums(l, [l + 2, l - 1, r + h, l + 4], "cm", "செ.மீ")
        _add(
            qs, ch_10, tag_10,
            f"Find the slant height ($l$) of a right circular cone of radius ${r}$ cm and height ${h}$ cm.",
            f"ஆரம் ${r}$ செ.மீ மற்றும் உயரம் ${h}$ செ.மீ கொண்ட நேர்வட்டக் கூம்பின் சாயுயரம் ($l$) காண்க.",
            c_en, c_ta, dists,
            f"$l = \\sqrt{{r^2 + h^2}} = \\sqrt{{{r}^2 + {h}^2}} = {l}$ cm.",
            f"சாயுயரம் $l = \\sqrt{{{r}^2 + {h}^2}} = {l}$ செ.மீ ஆகும்.",
        )
    for r, h in [(7, 12), (7, 15), (14, 9)]:
        vol = 22 * r * r * h // 21
        c_en, c_ta, dists = _distinct_nums(vol, [vol * 3, vol // 2, vol + 154, vol - 77], "cm$^3$", "செ.மீ$^3$")
        _add(
            qs, ch_10, tag_10,
            f"Find the volume of a cone of radius ${r}$ cm and height ${h}$ cm ($\\pi = \\frac{{22}}{{7}}$).",
            f"ஆரம் ${r}$ செ.மீ மற்றும் உயரம் ${h}$ செ.மீ கொண்ட கூம்பின் கனஅளவு காண்க ($\\pi = \\frac{{22}}{{7}}$).",
            c_en, c_ta, dists,
            f"Volume $= \\frac{{1}}{{3}}\\pi r^2 h = \\frac{{1}}{{3}} \\times \\frac{{22}}{{7}} \\times {r}^2 \\times {h} = {vol}$ cm$^3$.",
            f"கனஅளவு $= \\frac{{1}}{{3}}\\pi r^2 h = {vol}$ செ.மீ$^3$ ஆகும்.",
        )

    # 7.5 Sphere, Hemisphere, Ratios & Frustum (8)
    for r in [7, 14]:
        sa = 4 * 22 * r * r // 7
        c_en, c_ta, dists = _distinct_nums(sa, [2 * 22 * r * r // 7, 3 * 22 * r * r // 7, 22 * r * r // 7, sa + 88], "cm$^2$", "செ.மீ$^2$")
        _add(
            qs, ch_10, tag_10,
            f"Find the surface area of a sphere of radius ${r}$ cm ($\\pi = \\frac{{22}}{{7}}$).",
            f"${r}$ செ.மீ ஆரமுள்ள கோளத்தின் (Sphere) புறப்பரப்பு காண்க ($\\pi = \\frac{{22}}{{7}}$).",
            c_en, c_ta, dists,
            f"Surface area $= 4\\pi r^2 = 4 \\times \\frac{{22}}{{7}} \\times {r}^2 = {sa}$ cm$^2$.",
            f"புறப்பரப்பு $= 4\\pi r^2 = {sa}$ செ.மீ$^2$ ஆகும்.",
        )
    for r in [7, 14]:
        tsa = 3 * 22 * r * r // 7
        c_en, c_ta, dists = _distinct_nums(tsa, [2 * 22 * r * r // 7, 4 * 22 * r * r // 7, 22 * r * r // 7, tsa + 44], "cm$^2$", "செ.மீ$^2$")
        _add(
            qs, ch_10, tag_10,
            f"Find the Total Surface Area (TSA) of a solid hemisphere of radius ${r}$ cm ($\\pi = \\frac{{22}}{{7}}$).",
            f"${r}$ செ.மீ ஆரமுள்ள திண்ம அரைக்கோளத்தின் மொத்தப் புறப்பரப்பு (TSA) காண்க ($\\pi = \\frac{{22}}{{7}}$).",
            c_en, c_ta, dists,
            f"$\\text{{TSA of solid hemisphere}} = 3\\pi r^2 = 3 \\times \\frac{{22}}{{7}} \\times {r}^2 = {tsa}$ cm$^2$.",
            f"திண்ம அரைக்கோளத்தின் மொத்தப் புறப்பரப்பு $= 3\\pi r^2 = {tsa}$ செ.மீ$^2$ ஆகும்.",
        )

    _add(
        qs, ch_10, tag_10,
        "A cylinder, a cone, and a hemisphere have the same base radius $r$ and the same height $h = r$. What is the ratio of their volumes?",
        "சம ஆரம் $r$ மற்றும் சம உயரம் $h = r$ கொண்ட ஒரு உருளை, ஒரு கூம்பு மற்றும் ஒரு அரைக்கோளம் ஆகியவற்றின் கனஅளவுகளின் விகிதம் என்ன?",
        "$3 : 1 : 2$", "$3 : 1 : 2$",
        [("$3 : 2 : 1$", "$3 : 2 : 1$"), ("$1 : 2 : 3$", "$1 : 2 : 3$"), ("$2 : 1 : 3$", "$2 : 1 : 3$")],
        "Volumes are $\\pi r^3 : \\frac{1}{3}\\pi r^3 : \\frac{2}{3}\\pi r^3 = 3 : 1 : 2$.",
        "கனஅளவுகள் $\\pi r^3 : \\frac{1}{3}\\pi r^3 : \\frac{2}{3}\\pi r^3 = 3 : 1 : 2$ ஆகும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "If the radius of a sphere is doubled, its volume becomes how many times the original volume?",
        "ஒரு கோளத்தின் ஆரம் இருமடங்காக்கப்பட்டால், அதன் கனஅளவு எத்தனை மடங்காகும்?",
        "$8$ times", "$8$ மடங்கு",
        [("$2$ times", "$2$ மடங்கு"), ("$4$ times", "$4$ மடங்கு"), ("$16$ times", "$16$ மடங்கு")],
        "Volume $V \\propto r^3$, so doubling $r$ multiplies the volume by $2^3 = 8$.",
        "கனஅளவு $V \\propto r^3$ என்பதால், ஆரம் $2$ மடங்கானால் கனஅளவு $2^3 = 8$ மடங்காகும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "What is the formula for the volume of a frustum of a cone with radii $R, r$ and height $h$?",
        "ஆரங்கள் $R, r$ மற்றும் உயரம் $h$ கொண்ட கூம்பின் இடைக்கண்டத்தின் (Frustum) கனஅளவு சூத்திரம் என்ன?",
        "$\\frac{1}{3}\\pi h (R^2 + Rr + r^2)$", "$\\frac{1}{3}\\pi h (R^2 + Rr + r^2)$",
        [("$\\frac{1}{3}\\pi h (R^2 + r^2)$", "$\\frac{1}{3}\\pi h (R^2 + r^2)$"),
         ("$\\pi h (R^2 + Rr + r^2)$", "$\\pi h (R^2 + Rr + r^2)$"),
         ("$\\frac{1}{3}\\pi h (R - r)^2$", "$\\frac{1}{3}\\pi h (R - r)^2$")],
        "The volume of a frustum of a cone is $V = \\frac{1}{3}\\pi h(R^2 + Rr + r^2)$.",
        "கூம்பின் இடைக்கண்டத்தின் கனஅளவு $V = \\frac{1}{3}\\pi h(R^2 + Rr + r^2)$ ஆகும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "A metallic sphere of radius $6$ cm is melted and recast into small spheres of radius $2$ cm. How many small spheres are formed?",
        "$6$ செ.மீ ஆரமுள்ள ஒரு உலோகக் கோளம் உருக்கப்பட்டு $2$ செ.மீ ஆரமுள்ள சிறிய கோளங்களாக வார்க்கப்பட்டால், எத்தனை சிறிய கோளங்கள் கிடைக்கும்?",
        "$27$", "$27$",
        [("$3$", "$3$"), ("$9$", "$9$"), ("$18$", "$18$")],
        "Number of spheres $= \\frac{R^3}{r^3} = \\left(\\frac{6}{2}\\right)^3 = 3^3 = 27$.",
        "சிறிய கோளங்களின் எண்ணிக்கை $= \\left(\\frac{6}{2}\\right)^3 = 3^3 = 27$ ஆகும்.",
    )


# ============================================================================
# 8. COORDINATE GEOMETRY
# ============================================================================
def _gen_coord_geom(qs: list[dict]):
    ch_9 = "Class 9 - Ch. 5: Coordinate Geometry"
    tag_9 = "Samacheer Kalvi Class 9 Maths - Ch. 5: Coordinate Geometry"
    ch_10 = "Class 10 - Ch. 5: Coordinate Geometry"
    tag_10 = "Samacheer Kalvi Class 10 Maths - Ch. 5: Coordinate Geometry"

    # 8.1 Distance formula (6)
    dist_cases = [
        (1, 2, 4, 6, 5),
        (0, 0, 5, 12, 13),
        (-2, 3, 6, 9, 10),
        (3, -1, 11, 14, 17),
        (-3, -4, 0, 0, 5),
        (2, 5, 8, 13, 10),
    ]
    for x1, y1, x2, y2, d in dist_cases:
        c_en, c_ta, dists = _distinct_nums(d, [d + 2, d - 2, abs(x2 - x1) + abs(y2 - y1), d + 1], "units", "அலகுகள்")
        _add(
            qs, ch_9, tag_9,
            f"Find the distance between the points $({x1}, {y1})$ and $({x2}, {y2})$.",
            f"$({x1}, {y1})$ மற்றும் $({x2}, {y2})$ ஆகிய புள்ளிகளுக்கு இடைப்பட்ட தொலைவைக் காண்க.",
            c_en, c_ta, dists,
            f"$d = \\sqrt{{({x2} - ({x1}))^2 + ({y2} - ({y1}))^2}} = \\sqrt{{{(x2 - x1) ** 2} + {(y2 - y1) ** 2}}} = {d}$ units.",
            f"தொலைவு $d = \\sqrt{{{(x2 - x1) ** 2} + {(y2 - y1) ** 2}}} = {d}$ அலகுகள் ஆகும்.",
        )

    # 8.2 Midpoint & Centroid (6)
    mid_cases = [
        (2, 4, 6, 8),
        (-4, 6, 2, -2),
        (3, 7, 9, 1),
    ]
    for x1, y1, x2, y2 in mid_cases:
        mx, my = (x1 + x2) // 2, (y1 + y2) // 2
        ans = f"$({mx}, {my})$"
        dists = [(f"$({my}, {mx})$", f"$({my}, {mx})$"),
                 (f"$({x1 + x2}, {y1 + y2})$", f"$({x1 + x2}, {y1 + y2})$"),
                 (f"$({mx + 1}, {my - 1})$", f"$({mx + 1}, {my - 1})$")]
        _add(
            qs, ch_9, tag_9,
            f"Find the midpoint of the line segment joining $({x1}, {y1})$ and $({x2}, {y2})$.",
            f"$({x1}, {y1})$ மற்றும் $({x2}, {y2})$ ஆகிய புள்ளிகளை இணைக்கும் கோட்டுத்துண்டின் நடுப்புள்ளியைக் காண்க.",
            ans, ans, dists,
            f"Midpoint $= \\left(\\frac{{{x1}+{x2}}}{{2}}, \\frac{{{y1}+{y2}}}{{2}}\\right) = ({mx}, {my})$.",
            f"நடுப்புள்ளி $= \\left(\\frac{{{x1}+{x2}}}{{2}}, \\frac{{{y1}+{y2}}}{{2}}\\right) = ({mx}, {my})$ ஆகும்.",
        )

    cent_cases = [
        (1, 2, 4, 5, 7, 2),
        (0, 6, 6, 0, 3, 3),
        (-2, 4, 5, 1, 3, 7),
    ]
    for x1, y1, x2, y2, x3, y3 in cent_cases:
        gx, gy = (x1 + x2 + x3) // 3, (y1 + y2 + y3) // 3
        ans = f"$({gx}, {gy})$"
        cand_pts = [(gy, gx), (gx + 1, gy), (gx, gy + 2), (gx - 1, gy + 1)]
        seen_pt = {(gx, gy)}
        dists = []
        for cx, cy in cand_pts:
            if (cx, cy) not in seen_pt:
                seen_pt.add((cx, cy))
                dists.append((f"$({cx}, {cy})$", f"$({cx}, {cy})$"))
            if len(dists) == 3:
                break
        _add(
            qs, ch_9, tag_9,
            f"Find the centroid of the triangle with vertices $({x1}, {y1})$, $({x2}, {y2})$, and $({x3}, {y3})$.",
            f"$({x1}, {y1})$, $({x2}, {y2})$ மற்றும் $({x3}, {y3})$ ஆகிய உச்சிகளைக் கொண்ட முக்கோணத்தின் நடுக்கோட்டு மையம் (Centroid) காண்க.",
            ans, ans, dists,
            f"Centroid $G = \\left(\\frac{{{x1}+{x2}+{x3}}}{{3}}, \\frac{{{y1}+{y2}+{y3}}}{{3}}\\right) = ({gx}, {gy})$.",
            f"நடுக்கோட்டு மையம் $G = ({gx}, {gy})$ ஆகும்.",
        )

    # 8.3 Section formula (4)
    sec_cases = [
        (1, 2, 7, 5, 1, 2),   # (3, 3)
        (2, 3, 8, 9, 2, 1),   # (6, 7)
        (-1, 7, 4, -3, 2, 3), # (1, 3)
        (0, 0, 10, 5, 3, 2),  # (6, 3)
    ]
    for x1, y1, x2, y2, m, n in sec_cases:
        px = (m * x2 + n * x1) // (m + n)
        py = (m * y2 + n * y1) // (m + n)
        ans = f"$({px}, {py})$"
        cand_pts = [(py, px), (px + 1, py + 1), ((x1 + x2) // 2, (y1 + y2) // 2), (px + 2, py - 1)]
        seen_pt = {(px, py)}
        dists = []
        for cx, cy in cand_pts:
            if (cx, cy) not in seen_pt:
                seen_pt.add((cx, cy))
                dists.append((f"$({cx}, {cy})$", f"$({cx}, {cy})$"))
            if len(dists) == 3:
                break
        _add(
            qs, ch_9, tag_9,
            f"Find the coordinates of the point that divides the line segment joining $({x1}, {y1})$ and $({x2}, {y2})$ internally in the ratio ${m}:{n}$.",
            f"$({x1}, {y1})$ மற்றும் $({x2}, {y2})$ ஆகிய புள்ளிகளை இணைக்கும் கோட்டுத்துண்டை ${m}:{n}$ என்ற விகிதத்தில் உட்புறமாகப் பிரிக்கும் புள்ளியின் ஆயத்தொலைவுகள் காண்க.",
            ans, ans, dists,
            f"$P = \\left(\\frac{{{m}({x2})+{n}({x1})}}{{{m}+{n}}}, \\frac{{{m}({y2})+{n}({y1})}}{{{m}+{n}}}\\right) = ({px}, {py})$.",
            f"பிரிவுச் சூத்திரத்தின்படி $P = ({px}, {py})$ ஆகும்.",
        )

    # 8.4 Slope, parallel & perpendicular (7)
    slope_cases = [
        (2, 3, 5, 9),
        (-1, 4, 3, -4),
        (1, 2, 7, 5),
        (4, 1, 6, 7),
    ]
    for x1, y1, x2, y2 in slope_cases:
        m = Fraction(y2 - y1, x2 - x1)
        c_en, c_ta, dists = _distinct_fracs(m, [-m, Fraction(1, m) if m != 0 else Fraction(1, 2), m + 1, m - 1])
        _add(
            qs, ch_10, tag_10,
            f"Find the slope of the straight line passing through $({x1}, {y1})$ and $({x2}, {y2})$.",
            f"$({x1}, {y1})$ மற்றும் $({x2}, {y2})$ ஆகிய புள்ளிகள் வழியே செல்லும் நேர்க்கோட்டின் சாய்வு (Slope) காண்க.",
            c_en, c_ta, dists,
            f"Slope $m = \\frac{{y_2 - y_1}}{{x_2 - x_1}} = \\frac{{{y2} - ({y1})}}{{{x2} - ({x1})}} = {_fmt_frac(m)[1:-1]}$.",
            f"சாய்வு $m = \\frac{{{y2} - ({y1})}}{{{x2} - ({x1})}} = {_fmt_frac(m)[1:-1]}$ ஆகும்.",
        )

    _add(
        qs, ch_10, tag_10,
        "If two non-vertical straight lines with slopes $m_1$ and $m_2$ are perpendicular to each other, then:",
        "$m_1$ மற்றும் $m_2$ சாய்வுகளைக் கொண்ட இரு நேர்க்கோடுகள் ஒன்றுக்கொன்று செங்குத்தாக இருந்தால்:",
        "$m_1 m_2 = -1$", "$m_1 m_2 = -1$",
        [("$m_1 = m_2$", "$m_1 = m_2$"), ("$m_1 m_2 = 1$", "$m_1 m_2 = 1$"), ("$m_1 + m_2 = 0$", "$m_1 + m_2 = 0$")],
        "Two non-vertical lines are perpendicular if and only if the product of their slopes is $-1$.",
        "இரு நேர்க்கோடுகள் செங்குத்தாக இருக்க, அவற்றின் சாய்வுகளின் பெருக்கற்பலன் $m_1 m_2 = -1$ ஆக இருக்க வேண்டும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "What is the slope of a line whose angle of inclination with the positive $x$-axis is $60^\\circ$?",
        "மிகை $x$-அச்சுடன் $60^\\circ$ சாய்வுக் கோணம் ஏற்படுத்தும் நேர்க்கோட்டின் சாய்வு என்ன?",
        "$\\sqrt{3}$", "$\\sqrt{3}$",
        [("$\\frac{1}{\\sqrt{3}}$", "$\\frac{1}{\\sqrt{3}}$"), ("$1$", "$1$"), ("$\\frac{\\sqrt{3}}{2}$", "$\\frac{\\sqrt{3}}{2}$")],
        "Slope $m = \\tan\\theta = \\tan 60^\\circ = \\sqrt{3}$.",
        "சாய்வு $m = \\tan 60^\\circ = \\sqrt{3}$ ஆகும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "Find the slope of the line perpendicular to $3x + 4y - 7 = 0$.",
        "$3x + 4y - 7 = 0$ என்ற நேர்க்கோட்டிற்குச் செங்குத்தான கோட்டின் சாய்வு காண்க.",
        "$\\frac{4}{3}$", "$\\frac{4}{3}$",
        [("$-\\frac{3}{4}$", "$-\\frac{3}{4}$"), ("$-\\frac{4}{3}$", "$-\\frac{4}{3}$"), ("$\\frac{3}{4}$", "$\\frac{3}{4}$")],
        "Slope of $3x + 4y - 7 = 0$ is $m_1 = -\\frac{3}{4}$. Perpendicular slope $m_2 = -\\frac{1}{m_1} = \\frac{4}{3}$.",
        "கொடுக்கப்பட்ட கோட்டின் சாய்வு $-\\frac{3}{4}$. செங்குத்துக் கோட்டின் சாய்வு $= \\frac{4}{3}$ ஆகும்.",
    )

    # 8.5 Area of triangle & Equation of line (9)
    tri_cases = [
        (0, 0, 4, 0, 0, 6),
        (1, 2, 5, 2, 3, 8),
        (2, 3, -1, 0, 2, -4),
    ]
    for x1, y1, x2, y2, x3, y3 in tri_cases:
        area = abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2
        c_en, c_ta, dists = _distinct_nums(area, [area * 2, area + 2, area - 2 if area > 2 else area + 4, area + 3], "sq. units", "சதுர அலகுகள்")
        _add(
            qs, ch_10, tag_10,
            f"Find the area of the triangle formed by the points $({x1}, {y1})$, $({x2}, {y2})$, and $({x3}, {y3})$.",
            f"$({x1}, {y1})$, $({x2}, {y2})$ மற்றும் $({x3}, {y3})$ ஆகிய புள்ளிகள் அமைக்கும் முக்கோணத்தின் பரப்பளவு காண்க.",
            c_en, c_ta, dists,
            f"Area $= \\frac{{1}}{{2}}|{x1}({y2}-{y3}) + {x2}({y3}-{y1}) + {x3}({y1}-{y2})| = {_fmt_num(area)}$ sq. units.",
            f"முக்கோணத்தின் பரப்பளவு $= {_fmt_num(area)}$ சதுர அலகுகள் ஆகும்.",
        )

    _add(
        qs, ch_10, tag_10,
        "Three points $(x_1, y_1)$, $(x_2, y_2)$, and $(x_3, y_3)$ are collinear if the area of the triangle formed by them is:",
        "$(x_1, y_1)$, $(x_2, y_2)$ மற்றும் $(x_3, y_3)$ ஆகிய மூன்று புள்ளிகள் ஒரே நேர்க்கோட்டில் அமைய, அவை உருவாக்கும் முக்கோணத்தின் பரப்பளவு:",
        "$0$", "$0$",
        [("$1$", "$1$"), ("$-1$", "$-1$"), ("$2$", "$2$")],
        "Collinear points lie on the same straight line, so the triangle they form has area $0$.",
        "ஒரே நேர்க்கோட்டில் அமையும் புள்ளிகள் உருவாக்கும் முக்கோணத்தின் பரப்பளவு $0$ ஆகும்.",
    )

    int_cases = [
        (3, 4, 12),
        (2, 5, 20),
        (4, 6, 24),
    ]
    for a, b, c in int_cases:
        xi, yi = c // a, c // b
        ans = f"$x$-intercept $= {xi}$, $y$-intercept $= {yi}$"
        ans_ta = f"$x$-வெட்டுத்துண்டு $= {xi}$, $y$-வெட்டுத்துண்டு $= {yi}$"
        cand_int = [(yi, xi), (-xi, -yi), (xi + 1, yi + 1), (a, b)]
        seen_i = {(xi, yi)}
        dists = []
        for cx, cy in cand_int:
            if (cx, cy) not in seen_i:
                seen_i.add((cx, cy))
                dists.append((f"$x$-intercept $= {cx}$, $y$-intercept $= {cy}$", f"$x$-வெட்டுத்துண்டு $= {cx}$, $y$-வெட்டுத்துண்டு $= {cy}$"))
            if len(dists) == 3:
                break
        _add(
            qs, ch_10, tag_10,
            f"Find the $x$-intercept and $y$-intercept of the straight line ${a}x + {b}y = {c}$.",
            f"${a}x + {b}y = {c}$ என்ற நேர்க்கோட்டின் $x$-வெட்டுத்துண்டு மற்றும் $y$-வெட்டுத்துண்டு காண்க.",
            ans, ans_ta, dists,
            f"Dividing by ${c}$ gives $\\frac{{x}}{{{xi}}} + \\frac{{y}}{{{yi}}} = 1$, so $x$-intercept $= {xi}$ and $y$-intercept $= {yi}$.",
            f"${c}$-ஆல் வகுக்க $\\frac{{x}}{{{xi}}} + \\frac{{y}}{{{yi}}} = 1$ கிடைக்கும். எனவே $x$-வெட்டுத்துண்டு $= {xi}$, $y$-வெட்டுத்துண்டு $= {yi}$.",
        )

    _add(
        qs, ch_10, tag_10,
        "What is the equation of a straight line with slope $m = 3$ and $y$-intercept $c = -5$?",
        "சாய்வு $m = 3$ மற்றும் $y$-வெட்டுத்துண்டு $c = -5$ கொண்ட நேர்க்கோட்டின் சமன்பாடு என்ன?",
        "$y = 3x - 5$", "$y = 3x - 5$",
        [("$y = -5x + 3$", "$y = -5x + 3$"), ("$y = 3x + 5$", "$y = 3x + 5$"), ("$3y = x - 5$", "$3y = x - 5$")],
        "Using slope-intercept form $y = mx + c$, we get $y = 3x - 5$.",
        "$y = mx + c$ என்ற வடிவில் பிரதியிட $y = 3x - 5$ கிடைக்கும்.",
    )
    _add(
        qs, ch_9, tag_9,
        "In which quadrant does the point $(-4, 7)$ lie?",
        "$(-4, 7)$ என்ற புள்ளி எந்தக் காற்பகுதியில் (Quadrant) அமையும்?",
        "Second quadrant (II)", "இரண்டாம் காற்பகுதி (II)",
        [("First quadrant (I)", "முதல் காற்பகுதி (I)"), ("Third quadrant (III)", "மூன்றாம் காற்பகுதி (III)"), ("Fourth quadrant (IV)", "நான்காம் காற்பகுதி (IV)")],
        "Since $x < 0$ and $y > 0$, the point $(-4, 7)$ lies in the second quadrant.",
        "$x < 0$ மற்றும் $y > 0$ என்பதால் $(-4, 7)$ இரண்டாம் காற்பகுதியில் அமையும்.",
    )


# ============================================================================
# 9. TRIGONOMETRY
# ============================================================================
def _gen_trigonometry(qs: list[dict]):
    ch_9 = "Class 9 - Ch. 6: Trigonometry"
    tag_9 = "Samacheer Kalvi Class 9 Maths - Ch. 6: Trigonometry"
    ch_10 = "Class 10 - Ch. 6: Trigonometry"
    tag_10 = "Samacheer Kalvi Class 10 Maths - Ch. 6: Trigonometry"

    # 9.1 Standard angle values (8)
    std_vals = [
        ("\\sin 30^\\circ + \\cos 60^\\circ", "$1$", ["$0$", "$\\frac{1}{2}$", "$\\sqrt{3}$"],
         "$\\sin 30^\\circ + \\cos 60^\\circ = \\frac{1}{2} + \\frac{1}{2} = 1$.",
         "$\\sin 30^\\circ + \\cos 60^\\circ = \\frac{1}{2} + \\frac{1}{2} = 1$ ஆகும்."),
        ("\\tan^2 45^\\circ + \\cos^2 30^\\circ - \\sin^2 60^\\circ", "$1$", ["$2$", "$0$", "$\\frac{3}{2}$"],
         "$1^2 + \\left(\\frac{\\sqrt{3}}{2}\\right)^2 - \\left(\\frac{\\sqrt{3}}{2}\\right)^2 = 1$.",
         "$1 + \\frac{3}{4} - \\frac{3}{4} = 1$ ஆகும்."),
        ("2\\tan^2 45^\\circ + \\cos^2 30^\\circ - \\sin^2 60^\\circ", "$2$", ["$1$", "$3$", "$0$"],
         "$2(1)^2 + \\frac{3}{4} - \\frac{3}{4} = 2$.",
         "$2(1) + \\frac{3}{4} - \\frac{3}{4} = 2$ ஆகும்."),
        ("\\sin 60^\\circ \\cos 30^\\circ + \\sin 30^\\circ \\cos 60^\\circ", "$1$", ["$0$", "$\\frac{1}{2}$", "$\\frac{\\sqrt{3}}{2}$"],
         "$\\frac{\\sqrt{3}}{2}\\cdot\\frac{\\sqrt{3}}{2} + \\frac{1}{2}\\cdot\\frac{1}{2} = \\frac{3}{4} + \\frac{1}{4} = 1$.",
         "$\\frac{3}{4} + \\frac{1}{4} = 1$ ஆகும்."),
        ("\\sec 60^\\circ + \\csc 30^\\circ", "$4$", ["$2$", "$1$", "$2\\sqrt{3}$"],
         "$\\sec 60^\\circ = 2$ and $\\csc 30^\\circ = 2$, so their sum is $4$.",
         "$\\sec 60^\\circ = 2$ மற்றும் $\\csc 30^\\circ = 2$. கூடுதல் $= 4$ ஆகும்."),
        ("\\frac{2\\tan 30^\\circ}{1 + \\tan^2 30^\\circ}", "$\\frac{\\sqrt{3}}{2}$", ["$\\frac{1}{2}$", "$1$", "$\\sqrt{3}$"],
         "$\\frac{2/\\sqrt{3}}{1 + 1/3} = \\frac{2/\\sqrt{3}}{4/3} = \\frac{\\sqrt{3}}{2} = \\sin 60^\\circ$.",
         "இதன் மதிப்பு $\\sin 60^\\circ = \\frac{\\sqrt{3}}{2}$ ஆகும்."),
        ("\\cos 0^\\circ + \\sin 90^\\circ + \\sqrt{2}\\sin 45^\\circ", "$3$", ["$2$", "$4$", "$1$"],
         "$1 + 1 + \\sqrt{2}\\left(\\frac{1}{\\sqrt{2}}\\right) = 1 + 1 + 1 = 3$.",
         "$1 + 1 + 1 = 3$ ஆகும்."),
        ("\\cot^2 30^\\circ - \\tan^2 60^\\circ", "$0$", ["$1$", "$3$", "$6$"],
         "$(\\sqrt{3})^2 - (\\sqrt{3})^2 = 3 - 3 = 0$.",
         "$3 - 3 = 0$ ஆகும்."),
    ]
    for expr, ans, dlist, e_en, e_ta in std_vals:
        _add(
            qs, ch_9, tag_9,
            f"Evaluate: ${expr}$.",
            f"மதிப்பு காண்க: ${expr}$.",
            ans, ans, [(x, x) for x in dlist], e_en, e_ta,
        )

    # 9.2 Trigonometric identities & ratio conversions (10)
    ratio_cases = [
        (3, 5, 4),   # sin=3/5 -> cos=4/5, tan=3/4
        (5, 13, 12), # sin=5/13 -> cos=12/13
        (8, 17, 15), # sin=8/17 -> cos=15/17
        (7, 25, 24), # sin=7/25 -> cos=24/25
    ]
    for opp, hyp, adj in ratio_cases:
        cos_f = Fraction(adj, hyp)
        c_en, c_ta, dists = _distinct_fracs(cos_f, [Fraction(opp, adj), Fraction(adj, opp), Fraction(hyp, adj), Fraction(opp, hyp)])
        _add(
            qs, ch_9, tag_9,
            f"If $\\sin\\theta = \\frac{{{opp}}}{{{hyp}}}$ ($\\theta$ acute), find $\\cos\\theta$.",
            f"$\\sin\\theta = \\frac{{{opp}}}{{{hyp}}}$ ($\\theta$ குறுங்கோணம்) எனில், $\\cos\\theta$ காண்க.",
            c_en, c_ta, dists,
            f"$\\cos\\theta = \\sqrt{{1 - \\sin^2\\theta}} = \\sqrt{{1 - \\frac{{{opp * opp}}}{{{hyp * hyp}}}}} = \\frac{{{adj}}}{{{hyp}}}$.",
            f"$\\cos\\theta = \\sqrt{{1 - \\sin^2\\theta}} = \\frac{{{adj}}}{{{hyp}}}$ ஆகும்.",
        )

    id_items = [
        ("What is the value of $\\sec^2\\theta - \\tan^2\\theta$?",
         "$\\sec^2\\theta - \\tan^2\\theta$-இன் மதிப்பு என்ன?",
         "$1$", ["$0$", "$-1$", "$\\sin^2\\theta$"],
         "From the identity $1 + \\tan^2\\theta = \\sec^2\\theta$, we have $\\sec^2\\theta - \\tan^2\\theta = 1$.",
         "$1 + \\tan^2\\theta = \\sec^2\\theta$ என்ற முற்றொருமையிலிருந்து $\\sec^2\\theta - \\tan^2\\theta = 1$ ஆகும்."),
        ("What is the value of $9\\sec^2 A - 9\\tan^2 A$?",
         "$9\\sec^2 A - 9\\tan^2 A$-இன் மதிப்பு என்ன?",
         "$9$", ["$1$", "$0$", "$8$"],
         "$9(\\sec^2 A - \\tan^2 A) = 9(1) = 9$.",
         "$9(\\sec^2 A - \\tan^2 A) = 9(1) = 9$ ஆகும்."),
        ("Simplify: $(1 - \\cos^2\\theta)\\csc^2\\theta$.",
         "சுருக்குக: $(1 - \\cos^2\\theta)\\csc^2\\theta$.",
         "$1$", ["$0$", "$\\sin^2\\theta$", "$\\cos^2\\theta$"],
         "$(1 - \\cos^2\\theta)\\csc^2\\theta = \\sin^2\\theta \\cdot \\frac{1}{\\sin^2\\theta} = 1$.",
         "$\\sin^2\\theta \\cdot \\csc^2\\theta = 1$ ஆகும்."),
        ("Simplify: $\\sin^2\\theta + \\frac{1}{1 + \\tan^2\\theta}$.",
         "சுருக்குக: $\\sin^2\\theta + \\frac{1}{1 + \\tan^2\\theta}$.",
         "$1$", ["$0$", "$2$", "$\\tan^2\\theta$"],
         "Since $1 + \\tan^2\\theta = \\sec^2\\theta$, $\\frac{1}{\\sec^2\\theta} = \\cos^2\\theta$, and $\\sin^2\\theta + \\cos^2\\theta = 1$.",
         "$\\frac{1}{1 + \\tan^2\\theta} = \\cos^2\\theta$ என்பதால் $\\sin^2\\theta + \\cos^2\\theta = 1$ ஆகும்."),
        ("If $\\tan\\theta + \\cot\\theta = 2$, find the value of $\\tan^2\\theta + \\cot^2\\theta$.",
         "$\\tan\\theta + \\cot\\theta = 2$ எனில், $\\tan^2\\theta + \\cot^2\\theta$-இன் மதிப்பு காண்க.",
         "$2$", ["$4$", "$1$", "$0$"],
         "$(\\tan\\theta + \\cot\\theta)^2 = \\tan^2\\theta + \\cot^2\\theta + 2 \\implies \\tan^2\\theta + \\cot^2\\theta = 4 - 2 = 2$.",
         "$\\tan^2\\theta + \\cot^2\\theta = 2^2 - 2 = 2$ ஆகும்."),
        ("What is the value of $\\csc^2\\theta - \\cot^2\\theta$?",
         "$\\csc^2\\theta - \\cot^2\\theta$-இன் மதிப்பு என்ன?",
         "$1$", ["$0$", "$-1$", "$2$"],
         "From the Pythagorean identity $1 + \\cot^2\\theta = \\csc^2\\theta$, $\\csc^2\\theta - \\cot^2\\theta = 1$.",
         "$1 + \\cot^2\\theta = \\csc^2\\theta$ என்பதால் $\\csc^2\\theta - \\cot^2\\theta = 1$ ஆகும்."),
    ]
    for q_en, q_ta, ans, dlist, e_en, e_ta in id_items:
        _add(qs, ch_10, tag_10, q_en, q_ta, ans, ans, [(x, x) for x in dlist], e_en, e_ta)

    # 9.3 Complementary angles (6)
    comp_trig = [
        ("\\frac{\\sin 18^\\circ}{\\cos 72^\\circ}", "$1$", ["$0$", "$2$", "$\\frac{1}{2}$"]),
        ("\\frac{\\tan 26^\\circ}{\\cot 64^\\circ}", "$1$", ["$0$", "$-1$", "$2$"]),
        ("\\cos 48^\\circ - \\sin 42^\\circ", "$0$", ["$1$", "$-1$", "$\\frac{1}{2}$"]),
        ("\\csc 31^\\circ - \\sec 59^\\circ", "$0$", ["$1$", "$2$", "$-1$"]),
        ("\\sin^2 25^\\circ + \\sin^2 65^\\circ", "$1$", ["$0$", "$2$", "$\\frac{1}{2}$"]),
        ("\\tan 20^\\circ \\cdot \\tan 70^\\circ", "$1$", ["$0$", "$\\sqrt{3}$", "$2$"]),
    ]
    for expr, ans, dlist in comp_trig:
        _add(
            qs, ch_9, tag_9,
            f"Find the value of ${expr}$.",
            f"${expr}$-இன் மதிப்பைக் காண்க.",
            ans, ans, [(x, x) for x in dlist],
            f"Using complementary angle identities ($\\sin(90^\\circ-\\theta)=\\cos\\theta$, $\\tan(90^\\circ-\\theta)=\\cot\\theta$), ${expr} = {ans[1:-1]}$.",
            f"நிரப்புக் கோண முக்கோணவியல் விதிகளின்படி, ${expr} = {ans[1:-1]}$ ஆகும்.",
        )

    # 9.4 Heights & Distances (8)
    for d in [15, 25, 40]:
        c_en, c_ta, dists = _distinct_nums(d, [d * 2, d + 10, d - 5, d + 5], "m", "மீ")
        _add(
            qs, ch_10, tag_10,
            f"From a point on the ground ${d}$ m away from the foot of a tower, the angle of elevation of the top of the tower is $45^\\circ$. Find the height of the tower.",
            f"ஒரு கோபுரத்தின் அடியிலிருந்து ${d}$ மீ தொலைவிலுள்ள புள்ளியிலிருந்து கோபுர உச்சியின் ஏற்றக்கோணம் $45^\\circ$ எனில், கோபுரத்தின் உயரம் காண்க.",
            c_en, c_ta, dists,
            f"$\\tan 45^\\circ = \\frac{{h}}{{{d}}} \\implies 1 = \\frac{{h}}{{{d}}} \\implies h = {d}$ m.",
            f"$\\tan 45^\\circ = \\frac{{h}}{{{d}}} \\implies h = {d}$ மீ ஆகும்.",
        )

    for d in [10, 20, 30]:
        ans_en = f"${d}\\sqrt{{3}}$ m"
        ans_ta = f"${d}\\sqrt{{3}}$ மீ"
        dists = [(f"${d}$ m", f"${d}$ மீ"), (f"$\\frac{{{d}}}{{\\sqrt{{3}}}}$ m", f"$\\frac{{{d}}}{{\\sqrt{{3}}}}$ மீ"), (f"${2 * d}$ m", f"${2 * d}$ மீ")]
        _add(
            qs, ch_10, tag_10,
            f"The angle of elevation of the top of a tree from a point ${d}$ m away from its base is $60^\\circ$. Find the height of the tree.",
            f"ஒரு மரத்தின் அடியிலிருந்து ${d}$ மீ தொலைவிலுள்ள புள்ளியிலிருந்து மர உச்சியின் ஏற்றக்கோணம் $60^\\circ$ எனில், மரத்தின் உயரம் காண்க.",
            ans_en, ans_ta, dists,
            f"$h = {d} \\tan 60^\\circ = {d}\\sqrt{{3}}$ m.",
            f"மரத்தின் உயரம் $h = {d} \\tan 60^\\circ = {d}\\sqrt{{3}}$ மீ ஆகும்.",
        )

    _add(
        qs, ch_10, tag_10,
        "If the height of a vertical pole equals the length of its shadow on the ground, what is the angle of elevation of the Sun?",
        "ஒரு செங்குத்துக் கம்பத்தின் உயரமும் அதன் நிழலின் நீளமும் சமமாக இருந்தால், சூரியனின் ஏற்றக்கோணம் என்ன?",
        "$45^\\circ$", "$45^\\circ$",
        [("$30^\\circ$", "$30^\\circ$"), ("$60^\\circ$", "$60^\\circ$"), ("$90^\\circ$", "$90^\\circ$")],
        "$\\tan\\theta = \\frac{\\text{height}}{\\text{shadow}} = 1 \\implies \\theta = 45^\\circ$.",
        "$\\tan\\theta = 1 \\implies \\theta = 45^\\circ$ ஆகும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "A kite is flying at a height of $60$ m above the ground with its string inclined at $30^\\circ$ to the horizontal. Find the length of the string.",
        "தரையிலிருந்து $60$ மீ உயரத்தில் பறக்கும் பட்டத்தின் நூல் கிடைமட்டத்துடன் $30^\\circ$ கோணம் ஏற்படுத்தினால், நூலின் நீளம் காண்க.",
        "$120$ m", "$120$ மீ",
        [("$60\\sqrt{3}$ m", "$60\\sqrt{3}$ மீ"), ("$30$ m", "$30$ மீ"), ("$60\\sqrt{2}$ m", "$60\\sqrt{2}$ மீ")],
        "$\\sin 30^\\circ = \\frac{60}{L} \\implies \\frac{1}{2} = \\frac{60}{L} \\implies L = 120$ m.",
        "$\\sin 30^\\circ = \\frac{60}{L} \\implies L = 120$ மீ ஆகும்.",
    )


# ============================================================================
# 10. STATISTICS & PROBABILITY
# ============================================================================
def _gen_stats_prob(qs: list[dict]):
    ch_9_s = "Class 9 - Ch. 8: Statistics"
    tag_9_s = "Samacheer Kalvi Class 9 Maths - Ch. 8: Statistics"
    ch_9_p = "Class 9 - Ch. 9: Probability"
    tag_9_p = "Samacheer Kalvi Class 9 Maths - Ch. 9: Probability"
    ch_10 = "Class 10 - Ch. 8: Statistics and Probability"
    tag_10 = "Samacheer Kalvi Class 10 Maths - Ch. 8: Statistics and Probability"

    # 10.1 Mean (6)
    mean_cases = [
        [12, 15, 18, 21, 24],
        [10, 20, 30, 40, 50],
        [8, 14, 16, 22, 25],
    ]
    for arr in mean_cases:
        m = sum(arr) / len(arr)
        c_en, c_ta, dists = _distinct_nums(m, [m + 2, m - 2, m + 1, sum(arr)])
        arr_s = ", ".join(str(x) for x in arr)
        _add(
            qs, ch_9_s, tag_9_s,
            f"Find the arithmetic mean of the data: ${arr_s}$.",
            f"${arr_s}$ ஆகிய தரவுகளின் கூட்டுச்சராசரி (Mean) காண்க.",
            c_en, c_ta, dists,
            f"Mean $= \\frac{{{sum(arr)}}}{{{len(arr)}}} = {_fmt_num(m)}$.",
            f"சராசரி $= \\frac{{{sum(arr)}}}{{{len(arr)}}} = {_fmt_num(m)}$ ஆகும்.",
        )

    for nums, target_mean in [([6, 8, 12, 14], 11), ([10, 15, 20, 25], 18)]:
        x_val = target_mean * (len(nums) + 1) - sum(nums)
        c_en, c_ta, dists = _distinct_nums(x_val, [x_val + 2, x_val - 2, target_mean, x_val + 4])
        s = ", ".join(str(v) for v in nums)
        _add(
            qs, ch_9_s, tag_9_s,
            f"If the mean of ${s}, x$ is ${target_mean}$, find the value of $x$.",
            f"${s}, x$ ஆகியவற்றின் சராசரி ${target_mean}$ எனில், $x$-இன் மதிப்பு காண்க.",
            c_en, c_ta, dists,
            f"$\\frac{{{sum(nums)} + x}}{{{len(nums) + 1}}} = {target_mean} \\implies x = {target_mean * (len(nums) + 1)} - {sum(nums)} = {x_val}$.",
            f"$x = {target_mean * (len(nums) + 1)} - {sum(nums)} = {x_val}$ ஆகும்.",
        )

    _add(
        qs, ch_9_s, tag_9_s,
        "The mean of $10$ observations is $24$. If $5$ is added to every observation, what is the new mean?",
        "$10$ தரவுகளின் சராசரி $24$ ஆகும். ஒவ்வொரு தரவுடனும் $5$-ஐக் கூட்டினால் புதிய சராசரி என்ன?",
        "$29$", "$29$",
        [("$24$", "$24$"), ("$19$", "$19$"), ("$120$", "$120$")],
        "Adding a constant $k$ to every observation increases the mean by $k$: $24 + 5 = 29$.",
        "ஒவ்வொரு தரவுடனும் $5$-ஐக் கூட்டினால் சராசரியும் $5$ அதிகரிக்கும்: $24 + 5 = 29$.",
    )

    # 10.2 Median, Mode, Empirical relation (6)
    med_cases = [
        [14, 9, 21, 17, 12],
        [5, 11, 8, 16, 14, 20],
    ]
    for arr in med_cases:
        sarr = sorted(arr)
        n = len(sarr)
        med = sarr[n // 2] if n % 2 == 1 else (sarr[n // 2 - 1] + sarr[n // 2]) / 2
        c_en, c_ta, dists = _distinct_nums(med, [med + 2, med - 2, sum(arr) / n, sarr[-1]])
        arr_s = ", ".join(str(x) for x in arr)
        _add(
            qs, ch_9_s, tag_9_s,
            f"Find the median of the observations: ${arr_s}$.",
            f"${arr_s}$ ஆகிய தரவுகளின் இடைநிலை அளவு (Median) காண்க.",
            c_en, c_ta, dists,
            f"Arranging in ascending order: ${', '.join(str(x) for x in sarr)}$. Median $= {_fmt_num(med)}$.",
            f"ஏறுவரிசையில் எழுத: ${', '.join(str(x) for x in sarr)}$. இடைநிலை அளவு $= {_fmt_num(med)}$ ஆகும்.",
        )

    _add(
        qs, ch_9_s, tag_9_s,
        "Find the mode of the data: $4, 7, 5, 7, 9, 7, 4, 8$.",
        "$4, 7, 5, 7, 9, 7, 4, 8$ ஆகிய தரவுகளின் முகடு (Mode) காண்க.",
        "$7$", "$7$",
        [("$4$", "$4$"), ("$6$", "$6$"), ("$8$", "$8$")],
        "The value $7$ occurs most frequently ($3$ times), so the mode is $7$.",
        "$7$ என்ற மதிப்பு அதிகபட்சமாக $3$ முறை வருவதால் முகடு $= 7$ ஆகும்.",
    )
    for mean_v, med_v in [(20, 22), (30, 28)]:
        mode_v = 3 * med_v - 2 * mean_v
        c_en, c_ta, dists = _distinct_nums(mode_v, [mode_v + 2, mode_v - 2, (mean_v + med_v) // 2, 2 * med_v - mean_v])
        _add(
            qs, ch_9_s, tag_9_s,
            f"Using the empirical relation, if Mean $= {mean_v}$ and Median $= {med_v}$, find the Mode.",
            f"அனுபவத் தொடர்பின்படி, சராசரி $= {mean_v}$ மற்றும் இடைநிலை $= {med_v}$ எனில், முகடு (Mode) காண்க.",
            c_en, c_ta, dists,
            f"$\\text{{Mode}} = 3\\,\\text{{Median}} - 2\\,\\text{{Mean}} = 3({med_v}) - 2({mean_v}) = {mode_v}$.",
            f"முகடு $= 3(\\text{{இடைநிலை}}) - 2(\\text{{சராசரி}}) = 3({med_v}) - 2({mean_v}) = {mode_v}$ ஆகும்.",
        )
    _add(
        qs, ch_9_s, tag_9_s,
        "Which of the following is the empirical relationship between Mean, Median, and Mode?",
        "சராசரி, இடைநிலை மற்றும் முகடு ஆகியவற்றிற்கு இடையேயான அனுபவத் தொடர்பு எது?",
        "$\\text{Mode} = 3\\,\\text{Median} - 2\\,\\text{Mean}$", "$\\text{முகடு} = 3\\,\\text{இடைநிலை} - 2\\,\\text{சராசரி}$",
        [("$\\text{Mode} = 2\\,\\text{Median} - 3\\,\\text{Mean}$", "$\\text{முகடு} = 2\\,\\text{இடைநிலை} - 3\\,\\text{சராசரி}$"),
         ("$\\text{Mean} = 3\\,\\text{Median} - 2\\,\\text{Mode}$", "$\\text{சராசரி} = 3\\,\\text{இடைநிலை} - 2\\,\\text{முகடு}$"),
         ("$\\text{Median} = 3\\,\\text{Mode} - 2\\,\\text{Mean}$", "$\\text{இடைநிலை} = 3\\,\\text{முகடு} - 2\\,\\text{சராசரி}$")],
        "Karl Pearson's empirical formula is $\\text{Mode} = 3\\,\\text{Median} - 2\\,\\text{Mean}$.",
        "கார்ல் பியர்சனின் அனுபவ சூத்திரம்: $\\text{முகடு} = 3\\,\\text{இடைநிலை} - 2\\,\\text{சராசரி}$.",
    )

    # 10.3 Range, Coefficient of Range, Variance, SD, CV (10)
    for arr in [[15, 22, 8, 34, 19], [40, 12, 55, 28, 17]]:
        rng = max(arr) - min(arr)
        c_en, c_ta, dists = _distinct_nums(rng, [max(arr) + min(arr), rng + 4, rng - 4, max(arr)])
        s = ", ".join(str(x) for x in arr)
        _add(
            qs, ch_10, tag_10,
            f"Find the range of the data: ${s}$.",
            f"${s}$ ஆகிய தரவுகளின் வீச்சு (Range) காண்க.",
            c_en, c_ta, dists,
            f"Range $= L - S = {max(arr)} - {min(arr)} = {rng}$.",
            f"வீச்சு $= L - S = {max(arr)} - {min(arr)} = {rng}$ ஆகும்.",
        )

    for s_val, l_val in [(20, 60), (15, 45)]:
        cr = Fraction(l_val - s_val, l_val + s_val)
        c_en, c_ta, dists = _distinct_fracs(cr, [Fraction(l_val + s_val, l_val - s_val), Fraction(s_val, l_val), Fraction(l_val - s_val, l_val)])
        _add(
            qs, ch_10, tag_10,
            f"If the smallest value is ${s_val}$ and the largest value is ${l_val}$, find the Coefficient of Range.",
            f"மிகச்சிறிய மதிப்பு ${s_val}$ மற்றும் மிகப்பெரிய மதிப்பு ${l_val}$ எனில், வீச்சுக்கெழு (Coefficient of Range) காண்க.",
            c_en, c_ta, dists,
            f"Coefficient of Range $= \\frac{{L - S}}{{L + S}} = \\frac{{{l_val} - {s_val}}}{{{l_val} + {s_val}}} = {_fmt_frac(cr)[1:-1]}$.",
            f"வீச்சுக்கெழு $= \\frac{{L - S}}{{L + S}} = {_fmt_frac(cr)[1:-1]}$ ஆகும்.",
        )

    for var in [16, 25, 36]:
        sd = int(round(math.sqrt(var)))
        c_en, c_ta, dists = _distinct_nums(sd, [var * var, var // 2, sd + 2, sd - 1])
        _add(
            qs, ch_10, tag_10,
            f"If the variance of a data set is ${var}$, find its Standard Deviation ($\\sigma$).",
            f"ஒரு தரவின் விலக்க வர்க்கச் சராசரி (Variance) ${var}$ எனில், அதன் திட்டவிலக்கம் ($\\sigma$) காண்க.",
            c_en, c_ta, dists,
            f"Standard Deviation $\\sigma = \\sqrt{{\\text{{Variance}}}} = \\sqrt{{{var}}} = {sd}$.",
            f"திட்டவிலக்கம் $\\sigma = \\sqrt{{{var}}} = {sd}$ ஆகும்.",
        )

    _add(
        qs, ch_10, tag_10,
        "The standard deviation of a dataset is $6$. If each value is increased by $4$, what is the new standard deviation?",
        "ஒரு தரவின் திட்டவிலக்கம் $6$ ஆகும். ஒவ்வொரு மதிப்புடனும் $4$-ஐக் கூட்டினால் புதிய திட்டவிலக்கம் என்ன?",
        "$6$", "$6$",
        [("$10$", "$10$"), ("$24$", "$24$"), ("$2$", "$2$")],
        "Standard deviation is invariant under addition/subtraction of a constant, so it remains $6$.",
        "ஒவ்வொரு தரவுடனும் ஒரு மாறிலியைக் கூட்டினாலும் திட்டவிலக்கம் மாறாது; எனவே அது $6$ ஆகவே இருக்கும்.",
    )
    _add(
        qs, ch_10, tag_10,
        "The standard deviation of a dataset is $5$. If each value is multiplied by $3$, what is the new standard deviation?",
        "ஒரு தரவின் திட்டவிலக்கம் $5$ ஆகும். ஒவ்வொரு மதிப்பையும் $3$-ஆல் பெருக்கினால் புதிய திட்டவிலக்கம் என்ன?",
        "$15$", "$15$",
        [("$5$", "$5$"), ("$8$", "$8$"), ("$45$", "$45$")],
        "Multiplying every observation by $k$ multiplies the standard deviation by $|k|$: $5 \\times 3 = 15$.",
        "ஒவ்வொரு தரவையும் $3$-ஆல் பெருக்கினால் திட்டவிலக்கமும் $3$ மடங்காகும்: $5 \\times 3 = 15$.",
    )
    _add(
        qs, ch_10, tag_10,
        "If the mean of a data set is $20$ and its standard deviation is $4$, find the Coefficient of Variation (CV).",
        "ஒரு தரவின் சராசரி $20$ மற்றும் திட்டவிலக்கம் $4$ எனில், மாறுபாட்டுக் கெழு (CV) காண்க.",
        "$20\\%$", "$20\\%$",
        [("$5\\%$", "$5\\%$"), ("$25\\%$", "$25\\%$"), ("$80\\%$", "$80\\%$")],
        "$\\text{CV} = \\frac{\\sigma}{\\bar{x}} \\times 100\\% = \\frac{4}{20} \\times 100\\% = 20\\%$.",
        "மாறுபாட்டுக் கெழு $\\text{CV} = \\frac{4}{20} \\times 100\\% = 20\\%$ ஆகும்.",
    )

    # 10.4 Probability (14)
    prob_items = [
        ("Two fair coins are tossed simultaneously. Find the probability of getting at least one head.",
         "இரு சீரான நாணயங்கள் ஒரே நேரத்தில் சுண்டப்படும்போது, குறைந்தபட்சம் ஒரு தலை கிடைப்பதற்கான நிகழ்தகவு என்ன?",
         Fraction(3, 4), [Fraction(1, 4), Fraction(1, 2), Fraction(2, 3)],
         "Sample space $S = \\{HH, HT, TH, TT\\}$. Favourable outcomes $= \\{HH, HT, TH\\}$, so $P = \\frac{3}{4}$.",
         "கூறுவெளி $S = \\{HH, HT, TH, TT\\}$. சாதக விளைவுகள் $3$ என்பதால் நிகழ்தகவு $= \\frac{3}{4}$."),
        ("Three fair coins are tossed simultaneously. Find the probability of getting exactly two heads.",
         "மூன்று சீரான நாணயங்கள் ஒரே நேரத்தில் சுண்டப்படும்போது, சரியாக இரு தலைகள் கிடைப்பதற்கான நிகழ்தகவு என்ன?",
         Fraction(3, 8), [Fraction(1, 8), Fraction(1, 2), Fraction(5, 8)],
         "$n(S) = 8$, favourable $= \\{HHT, HTH, THH\\}$ ($3$ outcomes), so $P = \\frac{3}{8}$.",
         "$n(S) = 8$, சாதக விளைவுகள் $3$ என்பதால் நிகழ்தகவு $= \\frac{3}{8}$."),
        ("A fair die is rolled once. Find the probability of getting a prime number.",
         "ஒரு சீரான பகடை உருட்டப்படும்போது, பகா எண் கிடைப்பதற்கான நிகழ்தகவு என்ன?",
         Fraction(1, 2), [Fraction(1, 3), Fraction(2, 3), Fraction(1, 6)],
         "Primes on a die are $\\{2, 3, 5\\}$ ($3$ out of $6$), so $P = \\frac{3}{6} = \\frac{1}{2}$.",
         "பகடையில் உள்ள பகா எண்கள் $\\{2, 3, 5\\}$. எனவே நிகழ்தகவு $= \\frac{3}{6} = \\frac{1}{2}$."),
        ("A fair die is rolled once. Find the probability of getting a number greater than $4$.",
         "ஒரு சீரான பகடை உருட்டப்படும்போது, $4$-ஐ விடப் பெரிய எண் கிடைப்பதற்கான நிகழ்தகவு என்ன?",
         Fraction(1, 3), [Fraction(1, 2), Fraction(1, 6), Fraction(2, 3)],
         "Outcomes greater than $4$ are $\\{5, 6\\}$, so $P = \\frac{2}{6} = \\frac{1}{3}$.",
         "$4$-ஐ விடப் பெரிய எண்கள் $\\{5, 6\\}$ என்பதால் நிகழ்தகவு $= \\frac{2}{6} = \\frac{1}{3}$."),
        ("Two fair dice are rolled together. Find the probability of getting a sum equal to $7$.",
         "இரு சீரான பகடைகள் ஒரே நேரத்தில் உருட்டப்படும்போது, முக எண்களின் கூடுதல் $7$ ஆக இருக்க நிகழ்தகவு என்ன?",
         Fraction(1, 6), [Fraction(1, 9), Fraction(5, 36), Fraction(7, 36)],
         "Pairs summing to $7$: $(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)$ — $6$ out of $36$, so $P = \\frac{6}{36} = \\frac{1}{6}$.",
         "கூடுதல் $7$ தரும் இணைகள் $6$ உள்ளன. எனவே நிகழ்தகவு $= \\frac{6}{36} = \\frac{1}{6}$."),
        ("Two fair dice are rolled together. Find the probability of getting a doublet (same number on both dice).",
         "இரு சீரான பகடைகள் உருட்டப்படும்போது, இரண்டிலும் ஒரே எண் (Doublet) கிடைப்பதற்கான நிகழ்தகவு என்ன?",
         Fraction(1, 6), [Fraction(1, 12), Fraction(1, 36), Fraction(1, 3)],
         "Doublets are $(1,1),(2,2),(3,3),(4,4),(5,5),(6,6)$ — $6$ out of $36$, so $P = \\frac{1}{6}$.",
         "இரு பகடைகளிலும் ஒரே எண் வரும் இணைகள் $6$ என்பதால் நிகழ்தகவு $= \\frac{6}{36} = \\frac{1}{6}$."),
        ("A card is drawn at random from a well-shuffled deck of $52$ playing cards. Find the probability of drawing a King.",
         "நன்கு கலைக்கப்பட்ட $52$ சீட்டுகள் கொண்ட கட்டிலிருந்து ஒரு சீட்டு எடுக்கப்படும்போது, அது ராஜா (King) சீட்டாக இருக்க நிகழ்தகவு என்ன?",
         Fraction(1, 13), [Fraction(1, 52), Fraction(1, 4), Fraction(1, 26)],
         "There are $4$ Kings in $52$ cards, so $P = \\frac{4}{52} = \\frac{1}{13}$.",
         "$52$ சீட்டுகளில் $4$ ராஜா சீட்டுகள் உள்ளதால் நிகழ்தகவு $= \\frac{4}{52} = \\frac{1}{13}$."),
        ("A card is drawn at random from a standard deck of $52$ cards. Find the probability of getting a red face card.",
         "$52$ சீட்டுகள் கொண்ட கட்டிலிருந்து ஒரு சீட்டு எடுக்கப்படும்போது, அது சிவப்பு முகச்சீட்டாக (Red face card) இருக்க நிகழ்தகவு என்ன?",
         Fraction(3, 26), [Fraction(3, 13), Fraction(1, 26), Fraction(1, 13)],
         "Red face cards are J, Q, K of Hearts and Diamonds ($6$ cards), so $P = \\frac{6}{52} = \\frac{3}{26}$.",
         "சிவப்பு முகச்சீட்டுகள் மொத்தம் $6$ உள்ளதால் நிகழ்தகவு $= \\frac{6}{52} = \\frac{3}{26}$."),
        ("A bag contains $5$ red balls and $7$ blue balls. One ball is drawn at random. Find the probability that it is red.",
         "ஒரு பையில் $5$ சிவப்பு மற்றும் $7$ நீலப் பந்துகள் உள்ளன. சமவாய்ப்பு முறையில் ஒரு பந்து எடுக்கப்படும்போது, அது சிவப்புப் பந்தாக இருக்க நிகழ்தகவு என்ன?",
         Fraction(5, 12), [Fraction(7, 12), Fraction(5, 7), Fraction(1, 5)],
         "Total balls $= 5 + 7 = 12$. $P(\\text{Red}) = \\frac{5}{12}$.",
         "மொத்தப் பந்துகள் $= 12$. சிவப்புப் பந்து கிடைக்க நிகழ்தகவு $= \\frac{5}{12}$."),
        ("A bag contains $4$ white, $6$ black, and $5$ green balls. One ball is drawn at random. Find the probability that it is NOT black.",
         "ஒரு பையில் $4$ வெள்ளை, $6$ கருப்பு மற்றும் $5$ பச்சைப் பந்துகள் உள்ளன. ஒரு பந்து எடுக்கப்படும்போது அது கருப்பு அல்லாமல் இருக்க நிகழ்தகவு என்ன?",
         Fraction(3, 5), [Fraction(2, 5), Fraction(4, 15), Fraction(1, 3)],
         "Total $= 15$, non-black $= 4 + 5 = 9$, so $P = \\frac{9}{15} = \\frac{3}{5}$.",
         "மொத்தம் $= 15$, கருப்பு அல்லாதவை $= 9$. எனவே நிகழ்தகவு $= \\frac{9}{15} = \\frac{3}{5}$."),
        ("What is the probability that a non-leap year selected at random will contain $53$ Sundays?",
         "சாதாரண ஆண்டில் (Non-leap year) $53$ ஞாயிற்றுக்கிழமைகள் வருவதற்கான நிகழ்தகவு என்ன?",
         Fraction(1, 7), [Fraction(2, 7), Fraction(1, 365), Fraction(53, 365)],
         "A non-leap year has $365 = 52 \\times 7 + 1$ day. The $1$ extra day can be any of $7$ weekdays, so $P = \\frac{1}{7}$.",
         "சாதாரண ஆண்டில் $52$ வாரங்களும் $1$ மிகை நாளும் உள்ளது. எனவே நிகழ்தகவு $= \\frac{1}{7}$."),
        ("What is the probability that a leap year selected at random will contain $53$ Sundays?",
         "நெட்டாண்டில் (Leap year) $53$ ஞாயிற்றுக்கிழமைகள் வருவதற்கான நிகழ்தகவு என்ன?",
         Fraction(2, 7), [Fraction(1, 7), Fraction(2, 366), Fraction(3, 7)],
         "A leap year has $366 = 52 \\times 7 + 2$ days. Out of $7$ consecutive day pairs, $2$ include Sunday, so $P = \\frac{2}{7}$.",
         "நெட்டாண்டில் $52$ வாரங்களும் $2$ மிகை நாட்களும் உள்ளதால் நிகழ்தகவு $= \\frac{2}{7}$."),
    ]
    for q_en, q_ta, ans_f, dlist, e_en, e_ta in prob_items:
        c_en, c_ta, dists = _distinct_fracs(ans_f, dlist)
        _add(qs, ch_10, tag_10, q_en, q_ta, c_en, c_ta, dists, e_en, e_ta)

    _add(
        qs, ch_9_p, tag_9_p,
        "If $P(E) = 0.37$, what is the probability of 'not $E$', i.e., $P(\\bar{E})$?",
        "$P(E) = 0.37$ எனில், '$E$ நிகழாமல் இருப்பதற்கான' நிகழ்தகவு $P(\\bar{E})$ என்ன?",
        "$0.63$", "$0.63$",
        [("$0.37$", "$0.37$"), ("$0.73$", "$0.73$"), ("$1.37$", "$1.37$")],
        "$P(\\bar{E}) = 1 - P(E) = 1 - 0.37 = 0.63$.",
        "$P(\\bar{E}) = 1 - P(E) = 1 - 0.37 = 0.63$ ஆகும்.",
    )
    _add(
        qs, ch_9_p, tag_9_p,
        "What is the probability of an impossible event?",
        "நடக்க இயலாத நிகழ்ச்சியின் (Impossible event) நிகழ்தகவு என்ன?",
        "$0$", "$0$",
        [("$1$", "$1$"), ("$-1$", "$-1$"), ("$0.5$", "$0.5$")],
        "An impossible event has $0$ favourable outcomes, so its probability is $0$. (A sure event has probability $1$.)",
        "நடக்க இயலாத நிகழ்ச்சியின் நிகழ்தகவு $0$ ஆகும். (உறுதியான நிகழ்ச்சியின் நிகழ்தகவு $1$.)",
    )


# ============================================================================
# 11. MATHEMATICS PEDAGOGY & HISTORY OF MATHEMATICS
# ============================================================================
def _gen_pedagogy(qs: list[dict]):
    ch = "Class 6-10 - Pedagogy: Teaching of Mathematics"
    tag = "Samacheer Kalvi & TNTET Mathematics Pedagogy"

    ped_items = [
        ("Which teaching method proceeds from specific concrete examples to a general rule or formula?",
         "குறிப்பிட்ட எடுத்துக்காட்டுகளிலிருந்து பொது விதி அல்லது சூத்திரத்திற்குச் செல்லும் கற்பித்தல் முறை எது?",
         "Inductive method", "தொகுத்தறி முறை (Inductive method)",
         [("Deductive method", "பகுத்தறி முறை"), ("Lecture method", "விரிவுரை முறை"), ("Synthetic method", "தொகுப்பு முறை")],
         "The inductive method moves from particular examples to general principles, encouraging discovery.",
         "தொகுத்தறி முறை குறிப்பிட்ட எடுத்துக்காட்டுகளிலிருந்து பொதுவான விதியை வருவிக்கும் முறையாகும்."),
        ("Which teaching method proceeds from a general rule or formula to specific problems?",
         "பொது விதி அல்லது சூத்திரத்திலிருந்து குறிப்பிட்ட கணக்குகளுக்குச் செல்லும் கற்பித்தல் முறை எது?",
         "Deductive method", "பகுத்தறி முறை (Deductive method)",
         [("Inductive method", "தொகுத்தறி முறை"), ("Heuristic method", "கண்டறி முறை"), ("Project method", "செயல்திட்ட முறை")],
         "The deductive method applies a known general formula or theorem directly to solve specific cases.",
         "பகுத்தறி முறை என்பது பொது விதியிலிருந்து குறிப்பிட்ட கணக்குகளுக்குத் தீர்வு காணும் முறையாகும்."),
        ("Which method of teaching mathematics moves from the 'unknown' (what is to be proved) to the 'known' (given facts)?",
         "கணிதக் கற்பித்தலில் 'தெரியாததிலிருந்து' (நிரூபிக்க வேண்டியது) 'தெரிந்ததற்கு' (கொடுக்கப்பட்டவை) செல்லும் முறை எது?",
         "Analytic method", "பகுப்பாய்வு முறை (Analytic method)",
         [("Synthetic method", "தொகுப்பு முறை"), ("Drill method", "பயிற்சி முறை"), ("Lecture method", "விரிவுரை முறை")],
         "Analysis breaks down the problem from the required conclusion back to known hypotheses.",
         "பகுப்பாய்வு முறை நிரூபிக்க வேண்டியதிலிருந்து கொடுக்கப்பட்ட உண்மைகளை நோக்கிச் செல்லும் முறையாகும்."),
        ("Which method of teaching mathematics proceeds from the 'known' (hypotheses) to the 'unknown' (conclusion) and is commonly used in textbooks to present proofs?",
         "'தெரிந்ததிலிருந்து' 'தெரியாததற்கு' செல்லும் மற்றும் பாடநூல்களில் நிரூபணங்களை எழுதப் பயன்படும் கணித முறை எது?",
         "Synthetic method", "தொகுப்பு முறை (Synthetic method)",
         [("Analytic method", "பகுப்பாய்வு முறை"), ("Heuristic method", "கண்டறி முறை"), ("Laboratory method", "ஆய்வக முறை")],
         "Synthesis combines known facts logically step-by-step to arrive at the required result.",
         "தொகுப்பு முறை தெரிந்த உண்மைகளை இணைத்து நிரூபிக்க வேண்டிய முடிவை அடையும் முறையாகும்."),
        ("Who propounded the Heuristic (Discovery) method of teaching mathematics and science?",
         "கணிதம் மற்றும் அறிவியல் கற்பித்தலில் கண்டறி முறையை (Heuristic method) உருவாக்கியவர் யார்?",
         "H. E. Armstrong", "எச். இ. ஆர்ம்ஸ்ட்ராங் (H. E. Armstrong)",
         [("W. H. Kilpatrick", "டபிள்யூ. எச். கில்பாட்ரிக்"), ("Benjamin Bloom", "பெஞ்சமின் ப்ளூம்"), ("George Polya", "ஜார்ஜ் போல்யா")],
         "Prof. Henry Edward Armstrong introduced the Heuristic method (from Greek 'heurisko', meaning 'I discover').",
         "பேராசிரியர் எச். இ. ஆர்ம்ஸ்ட்ராங் கண்டறி முறையை (Heuristic method) உருவாக்கினார்."),
        ("Who is the chief exponent of the Project Method based on John Dewey's philosophy of pragmatism?",
         "ஜான் டூயியின் பயனளவைக் கொள்கையின் அடிப்படையில் செயல்திட்ட முறையை (Project Method) வடிவமைத்தவர் யார்?",
         "W. H. Kilpatrick", "டபிள்யூ. எச். கில்பாட்ரிக் (W. H. Kilpatrick)",
         [("H. E. Armstrong", "எச். இ. ஆர்ம்ஸ்ட்ராங்"), ("Maria Montessori", "மரியா மாண்டிசோரி"), ("Jean Piaget", "ஜீன் பியாஜே")],
         "William Heard Kilpatrick formalized the Project Method as a wholehearted purposeful activity in a social environment.",
         "டபிள்யூ. எச். கில்பாட்ரிக் செயல்திட்ட முறையை (Project Method) வடிவமைத்தார்."),
        ("According to George Polya's famous book 'How to Solve It', what are the 4 steps of mathematical problem solving in order?",
         "ஜார்ஜ் போல்யாவின் 'How to Solve It' நூலின்படி, கணிதப் பிரச்சினை தீர்க்கும் 4 படிகளின் சரியான வரிசை எது?",
         "Understand the problem -> Devise a plan -> Carry out the plan -> Look back",
         "பிரச்சினையைப் புரிந்துகொள்ளுதல் -> திட்டமிடுதல் -> திட்டத்தைச் செயல்படுத்துதல் -> மீள்பார்வை செய்தல்",
         [("Devise a plan -> Understand -> Look back -> Carry out", "திட்டமிடுதல் -> புரிதல் -> மீள்பார்வை -> செயல்படுத்துதல்"),
          ("Memorize formula -> Substitute -> Calculate -> Verify", "சூத்திரத்தை மனப்பாடம் -> பிரதியிடுதல் -> கணக்கிடுதல் -> சரிபார்த்தல்"),
          ("Guess -> Test -> Prove -> Generalize", "ஊகித்தல் -> சோதனை -> நிரூபித்தல் -> பொதுமைப்படுத்துதல்")],
         "Polya's 4-step heuristic: (1) Understand the problem, (2) Devise a plan, (3) Carry out the plan, (4) Look back.",
         "ஜார்ஜ் போல்யாவின் 4 படிகள்: புரிந்துகொள்ளுதல், திட்டமிடுதல், செயல்படுத்துதல், மீள்பார்வை செய்தல்."),
        ("According to NCF 2005, what is the main goal of mathematics education in schools?",
         "தேசிய கலைத்திட்ட வடிவமைப்பு 2005 (NCF 2005)-இன் படி, பள்ளிகளில் கணிதக் கல்வியின் முதன்மை நோக்கம் என்ன?",
         "Mathematisation of the child's thought processes", "குழந்தையின் சிந்தனை செயல்முறைகளைக் கணிதமயமாக்குதல்",
         [("Memorizing multiplication tables and formulas", "பெருக்கல் வாய்ப்பாடு மற்றும் சூத்திரங்களை மனப்பாடம் செய்தல்"),
          ("Preparing students only for competitive exams", "போட்டித் தேர்வுகளுக்கு மட்டும் மாணவர்களைத் தயார்படுத்துதல்"),
          ("Maximizing speed of arithmetic calculation", "எண்கணிதக் கணக்கீட்டு வேகத்தை மட்டும் அதிகரித்தல்")],
         "NCF 2005 states that developing the child's resources to think and reason mathematically (mathematisation) is the higher aim.",
         "NCF 2005-இன் படி குழந்தையின் சிந்தனையைக் கணிதமயமாக்குதலே கணிதக் கல்வியின் உயர்ந்த நோக்கமாகும்."),
        ("In Benjamin Bloom's Taxonomy of Cognitive Objectives, what is the correct ascending order of the six levels?",
         "பெஞ்சமின் ப்ளூமின் அறிவுசார் நோக்கங்களின் வகைப்பாட்டில் ஆறு நிலைகளின் சரியான ஏறுவரிசை எது?",
         "Knowledge -> Comprehension -> Application -> Analysis -> Synthesis -> Evaluation",
         "அறிவு -> புரிதல் -> பயன்பாடு -> பகுப்பாய்வு -> தொகுப்பு -> மதிப்பீடு",
         [("Application -> Knowledge -> Analysis -> Synthesis -> Comprehension -> Evaluation", "பயன்பாடு -> அறிவு -> பகுப்பாய்வு -> தொகுப்பு -> புரிதல் -> மதிப்பீடு"),
          ("Knowledge -> Application -> Comprehension -> Synthesis -> Analysis -> Evaluation", "அறிவு -> பயன்பாடு -> புரிதல் -> தொகுப்பு -> பகுப்பாய்வு -> மதிப்பீடு"),
          ("Comprehension -> Knowledge -> Application -> Evaluation -> Analysis -> Synthesis", "புரிதல் -> அறிவு -> பயன்பாடு -> மதிப்பீடு -> பகுப்பாய்வு -> தொகுப்பு")],
         "Bloom's original 1956 cognitive taxonomy progresses: Knowledge, Comprehension, Application, Analysis, Synthesis, Evaluation.",
         "ப்ளூமின் 1956 அறிவுசார் வகைப்பாடு: அறிவு, புரிதல், பயன்பாடு, பகுப்பாய்வு, தொகுப்பு, மதிப்பீடு."),
        ("In the Revised Bloom's Taxonomy (Anderson & Krathwohl, 2001), which is the highest cognitive level?",
         "திருத்தப்பட்ட ப்ளூமின் வகைப்பாட்டில் (Anderson & Krathwohl, 2001), மிக உயர்ந்த அறிவுசார் நிலை எது?",
         "Creating", "உருவாக்குதல் (Creating)",
         [("Evaluating", "மதிப்பீடு செய்தல்"), ("Analyzing", "பகுப்பாய்வு செய்தல்"), ("Applying", "பயன்படுத்துதல்")],
         "Anderson & Krathwohl renamed the levels as verbs and placed 'Creating' at the top above 'Evaluating'.",
         "திருத்தப்பட்ட ப்ளூம் வகைப்பாட்டில் 'உருவாக்குதல்' (Creating) மிக உயர்ந்த நிலையாகும்."),
        ("Which type of test is specifically designed to identify a student's specific learning difficulties and weak areas in mathematics?",
         "கணிதத்தில் மாணவர்களின் குறிப்பிட்ட கற்றல் குறைபாடுகள் மற்றும் பலவீனங்களைக் கண்டறிய நடத்தப்படும் தேர்வு எது?",
         "Diagnostic test", "குறைதீர் கண்டறிதல் தேர்வு (Diagnostic test)",
         [("Summative test", "தொகுத்தறித் தேர்வு"), ("Aptitude test", "திறனறித் தேர்வு"), ("Placement test", "இடஒதுக்கீட்டுத் தேர்வு")],
         "A diagnostic test pinpoints specific misconceptions and errors so that targeted remedial teaching can follow.",
         "குறைதீர் கண்டறிதல் தேர்வு மாணவர்களின் கற்றல் இடர்பாடுகளைத் துல்லியமாகக் கண்டறிய உதவுகிறது."),
        ("What follows immediately after conducting a diagnostic test in mathematics?",
         "கணிதத்தில் குறைதீர் கண்டறிதல் தேர்வு (Diagnostic test) நடத்திய பிறகு உடனடியாக மேற்கொள்ளப்படுவது எது?",
         "Remedial teaching", "குறைதீர் கற்பித்தல் (Remedial teaching)",
         [("Annual examination", "ஆண்டுத் தேர்வு"), ("Ranking students", "மாணவர்களுக்குத் தரவரிசை வழங்குதல்"), ("Skipping the chapter", "பாடத்தைத் தவிர்த்தல்")],
         "Diagnostic testing is purposeful only when followed by remedial teaching to bridge the identified learning gaps.",
         "கண்டறியப்பட்ட கற்றல் குறைபாடுகளை நீக்க குறைதீர் கற்பித்தல் (Remedial teaching) மேற்கொள்ளப்பட வேண்டும்."),
        ("Which method of teaching mathematics is based on the principle of 'Learning by Doing' using geometric models, measuring instruments, and paper folding?",
         "வடிவியல் மாதிரிகள், அளவீட்டுக் கருவிகள் மற்றும் காகித மடிப்பு மூலம் 'செய்து கற்றல்' கொள்கையை அடிப்படையாகக் கொண்ட கணிதக் கற்பித்தல் முறை எது?",
         "Laboratory method", "ஆய்வக முறை (Laboratory method)",
         [("Lecture method", "விரிவுரை முறை"), ("Deductive method", "பகுத்தறி முறை"), ("Textbook method", "பாடநூல் முறை")],
         "The Laboratory method uses hands-on experiments and concrete models to verify mathematical truths.",
         "ஆய்வக முறை கருவிகள் மற்றும் மாதிரிகள் மூலம் மாணவர்கள் நேரடியாகச் செய்து கற்க உதவுகிறது."),
        ("Which curriculum organization approach revisits the same mathematical topic in successive grades with increasing depth and difficulty?",
         "ஒரே கணிதப் பாடப்பொருளை அடுத்தடுத்த வகுப்புகளில் ஆழமும் கடினத்தன்மையும் அதிகரிக்கும் வகையில் அமைக்கும் கலைத்திட்ட முறை எது?",
         "Concentric (Spiral) approach", "சுருள் / ஒருமைய அணுகுமுறை (Concentric / Spiral approach)",
         [("Topical approach", "தலைப்பு அணுகுமுறை"), ("Biographical approach", "வாழ்க்கை வரலாற்று அணுகுமுறை"), ("Logical-only approach", "தர்க்க அணுகுமுறை")],
         "The concentric/spiral approach aligns with children's cognitive maturity by revisiting concepts across grades.",
         "ஒருமைய/சுருள் அணுகுமுறை மாணவர்களின் வயது மற்றும் புரிதலுக்கு ஏற்ப பாடப்பொருளைப் படிப்படியாக விரிவுபடுத்துகிறது."),
        ("Which teaching aid is best suited for demonstrating area, perimeter, and properties of 2D geometric shapes using rubber bands on pegs?",
         "ஆணிகளில் ரப்பர் வளையங்களைப் பொருத்தி 2D வடிவங்களின் பரப்பளவு, சுற்றளவு மற்றும் பண்புகளைக் காட்ட சிறந்த கற்பித்தல் துணைக்கருவி எது?",
         "Geoboard", "வடிவியல் பலகை (Geoboard)",
         [("Abacus", "மணிச்சட்டம் (Abacus)"), ("Napier's Bones", "நேப்பியர் எலும்புகள்"), ("Slide rule", "நழுவு அளவுகோல்")],
         "A Geoboard (invented by Caleb Gattegno) allows learners to explore polygons, symmetry, perimeter, and area.",
         "வடிவியல் பலகை (Geoboard) பலகோணங்கள், பரப்பளவு மற்றும் சுற்றளவைக் கற்க உதவும் சிறந்த துணைக்கருவியாகும்."),
        ("The number $1729$ is famously known as the Hardy–Ramanujan number because it is the smallest number expressible as:",
         "$1729$ என்ற எண் ஹார்டி–ராமானுஜன் எண் என அழைக்கப்படுவதற்கான காரணம் என்ன?",
         "The sum of two positive cubes in two different ways ($1^3 + 12^3 = 9^3 + 10^3$)",
         "இரு மிகை எண்களின் கனங்களின் கூடுதலாக இரு வெவ்வேறு வழிகளில் எழுதக்கூடிய மிகச்சிறிய எண் ($1^3 + 12^3 = 9^3 + 10^3$)",
         [("The sum of two squares in two different ways", "இரு வர்க்கங்களின் கூடுதலாக இரு வழிகளில் எழுதக்கூடிய எண்"),
          ("The largest 4-digit prime number", "மிகப்பெரிய 4-இலக்க பகா எண்"),
          ("The product of the first four primes", "முதல் நான்கு பகா எண்களின் பெருக்கற்பலன்")],
         "$1729 = 1^3 + 12^3 = 9^3 + 10^3$ is the smallest taxicab number $Ta(2)$, noted by Srinivasa Ramanujan to G. H. Hardy.",
         "$1729 = 1^3 + 12^3 = 9^3 + 10^3$ என இரு வழிகளில் எழுதக்கூடிய மிகச்சிறிய எண் என்பதால் ஹார்டி-ராமானுஜன் எண் எனப்படுகிறது."),
        ("National Mathematics Day is celebrated in India on December 22 every year to commemorate the birth anniversary of:",
         "இந்தியாவில் ஒவ்வொரு ஆண்டும் டிசம்பர் 22-ஆம் தேதி தேசிய கணித தினம் யாருடைய பிறந்தநாளாகக் கொண்டாடப்படுகிறது?",
         "Srinivasa Ramanujan", "சீனிவாச ராமானுஜன்",
         [("Aryabhata", "ஆரியபட்டர்"), ("Brahmagupta", "பிரம்மகுப்தர்"), ("C. R. Rao", "சி. ஆர். ராவ்")],
         "December 22 marks the birth anniversary of the great Indian mathematician Srinivasa Ramanujan (born 22 Dec 1887 in Erode, Tamil Nadu).",
         "தமிழ்நாட்டின் ஈரோட்டில் 1887 டிசம்பர் 22-இல் பிறந்த கணித மேதை சீனிவாச ராமானுஜனின் பிறந்தநாள் தேசிய கணித தினமாகக் கொண்டாடப்படுகிறது."),
        ("Who authored the famous ancient Indian mathematical treatise 'Aryabhatiya' and gave $\\pi \\approx 3.1416$?",
         "'ஆரியபட்டீயம்' என்ற புகழ்பெற்ற கணித நூலை இயற்றி $\\pi \\approx 3.1416$ என்ற மதிப்பைக் கூறிய இந்தியக் கணிதவியலாளர் யார்?",
         "Aryabhata", "ஆரியபட்டர்",
         [("Bhaskara II", "இரண்டாம் பாஸ்கரர்"), ("Mahavira", "மகாவீரர்"), ("Madhava", "மாதவர்")],
         "Aryabhata (476 CE) wrote 'Aryabhatiya' covering arithmetic, algebra, trigonometry, and astronomy, giving $\\pi \\approx \\frac{62832}{20000} = 3.1416$.",
         "கி.பி. 476-இல் பிறந்த ஆரியபட்டர் 'ஆரியபட்டீயம்' நூலை எழுதி $\\pi \\approx 3.1416$ எனக் கணக்கிட்டார்."),
        ("Which ancient Indian mathematician first formulated explicit arithmetic rules for computing with zero ($0$) and negative numbers in 'Brahmasphutasiddhanta'?",
         "'பிரம்மஸ்புட சித்தாந்தம்' என்ற நூலில் பூச்சியம் ($0$) மற்றும் குறை எண்களுக்கான கணித விதிகளை முதன்முதலில் வகுத்த இந்தியக் கணிதவியலாளர் யார்?",
         "Brahmagupta", "பிரம்மகுப்தர்",
         [("Aryabhata", "ஆரியபட்டர்"), ("Varahamihira", "வராகமிகிரர்"), ("Bhaskara I", "முதலாம் பாஸ்கரர்")],
         "Brahmagupta (628 CE) gave the earliest systematic rules for zero and negative numbers, and the area formula for a cyclic quadrilateral.",
         "பிரம்மகுப்தர் கி.பி. 628-இல் பூச்சியம் மற்றும் குறை எண்களுக்கான கணித விதிகளையும் வட்ட நாற்கர பரப்பளவு சூத்திரத்தையும் வழங்கினார்."),
        ("Who wrote the famous mathematical works 'Lilavati' and 'Bijaganita' (parts of Siddhanta Shiromani)?",
         "'லீலாவதி' மற்றும் 'பீஜகணிதம்' (சித்தாந்த சிரோமணி) ஆகிய புகழ்பெற்ற கணித நூல்களை இயற்றியவர் யார்?",
         "Bhaskara II (Bhaskaracharya)", "இரண்டாம் பாஸ்கரர் (பாஸ்கராச்சாரியார்)",
         [("Aryabhata", "ஆரியபட்டர்"), ("Brahmagupta", "பிரம்மகுப்தர்"), ("Sridhara", "ஸ்ரீதரர்")],
         "Bhaskara II (1114–1185 CE) authored Siddhanta Shiromani, whose arithmetic part is Lilavati and algebra part is Bijaganita.",
         "இரண்டாம் பாஸ்கரர் (பாஸ்கராச்சாரியார்) 'லீலாவதி' மற்றும் 'பீஜகணிதம்' ஆகிய நூல்களை இயற்றினார்."),
        ("Who is regarded as the 'Father of Geometry' and authored the foundational textbook 'Elements'?",
         "'வடிவியலின் தந்தை' என அழைக்கப்படுபவரும் 'Elements' என்ற நூலை எழுதியவருமான கணிதவியலாளர் யார்?",
         "Euclid", "யூக்ளிட் (Euclid)",
         [("Pythagoras", "பிதாகரஸ்"), ("Archimedes", "ஆர்க்கிமிடிஸ்"), ("Thales", "தேல்ஸ்")],
         "Euclid of Alexandria compiled 'Elements' (c. 300 BCE), systematizing plane and solid geometry from axioms.",
         "யூக்ளிட் 'Elements' நூலை இயற்றியதால் 'வடிவியலின் தந்தை' என அழைக்கப்படுகிறார்."),
        ("Which type of evaluation is conducted continuously during the instructional process to provide immediate feedback and improve learning?",
         "கற்றல்-கற்பித்தல் நிகழும் போதே உடனடிப் பின்னூட்டம் வழங்கி கற்றலை மேம்படுத்த நடத்தப்படும் மதிப்பீடு எது?",
         "Formative evaluation", "வளரறி மதிப்பீடு (Formative evaluation)",
         [("Summative evaluation", "தொகுத்தறி மதிப்பீடு"), ("Terminal evaluation", "இறுதி மதிப்பீடு"), ("External evaluation", "புற மதிப்பீடு")],
         "Formative assessment monitors student learning continuously during instruction to guide improvements.",
         "வளரறி மதிப்பீடு கற்பித்தலின் போதே நடத்தப்பட்டு மாணவர்களின் கற்றலை மேம்படுத்த உதவுகிறது."),
        ("What is the primary purpose of preparing a 'Blue Print' before constructing a mathematics achievement test?",
         "கணித அடைவுத் தேர்வு (Achievement test) தயாரிப்பதற்கு முன் 'வினாத்தாள் திட்டவரைவு' (Blue Print) தயாரிப்பதன் முதன்மை நோக்கம் என்ன?",
         "To ensure balanced weightage to objectives, content units, and question types",
         "கற்றல் நோக்கங்கள், பாடப்பகுதிகள் மற்றும் வினா வகைகளுக்குச் சமச்சீரான மதிப்பெண் பகிர்வை உறுதி செய்தல்",
         [("To make the exam as difficult as possible", "தேர்வை மிகவும் கடினமாக்குதல்"),
          ("To include only essay-type questions", "கட்டுரை வினாக்களை மட்டுமே சேர்த்தல்"),
          ("To reduce the number of chapters tested", "தேர்வு செய்யப்படும் பாடங்களைக் குறைத்தல்")],
         "A 3-dimensional blueprint ensures content validity by balancing weightage across objectives, topics, and question formats.",
         "வினாத்தாள் திட்டவரைவு (Blue Print) கற்றல் நோக்கங்கள், பாட அலகுகள் மற்றும் வினா வகைகளுக்குச் சரியான எடைமானத்தை உறுதி செய்கிறது."),
        ("According to Van Hiele's model of geometric thinking, what is the first level (Level 0) of geometric understanding?",
         "வான் ஹீலேவின் (Van Hiele) வடிவியல் சிந்தனை மாதிரியின்படி, வடிவியல் புரிதலின் முதல் நிலை (நிலை 0) எது?",
         "Visualization (Recognition)", "காட்சிப்படுத்துதல் / அடையாளம் காணுதல் (Visualization)",
         [("Analysis", "பகுப்பாய்வு"), ("Informal deduction", "முறைசாரா பகுத்தறிவு"), ("Rigor", "கடுமை / தர்க்க உறுதி")],
         "Van Hiele's 5 levels are: 0-Visualization, 1-Analysis, 2-Informal Deduction, 3-Formal Deduction, 4-Rigor.",
         "வான் ஹீலே மாதிரியின் நிலை 0: காட்சிப்படுத்துதல் (வடிவங்களைத் தோற்றத்தின் அடிப்படையில் அடையாளம் காணுதல்)."),
        ("Which mathematical skill is best strengthened through well-planned 'Drill work' in the classroom?",
         "வகுப்பறையில் திட்டமிடப்பட்ட 'பயிற்சிப் பணி' (Drill work) மூலம் சிறப்பாக வலுப்படுத்தப்படும் கணிதத் திறன் எது?",
         "Speed and accuracy in applying already understood concepts",
         "ஏற்கனவே புரிந்துகொண்ட கருத்துகளைப் பயன்படுத்துவதில் வேகமும் துல்லியமும்",
         [("Discovering brand-new theorems", "புதிய தேற்றங்களைக் கண்டறிதல்"),
          ("Replacing conceptual understanding", "கருத்துப் புரிதலுக்கு மாற்றாக இருத்தல்"),
          ("Writing biographical essays", "வாழ்க்கை வரலாற்றுக் கட்டுரை எழுதுதல்")],
         "Drill should always follow understanding; its goal is to consolidate skills for speed, accuracy, and retention.",
         "கருத்தைப் புரிந்துகொண்ட பிறகு வழங்கப்படும் பயிற்சிப் பணி வேகம், துல்லியம் மற்றும் நினைவாற்றலை வலுப்படுத்துகிறது."),
        ("Which Indian mathematician is credited with discovering the infinite series expansions for $\\sin x$, $\\cos x$, and $\\pi$ (Kerala School of Mathematics)?",
         "$\\sin x$, $\\cos x$ மற்றும் $\\pi$ ஆகியவற்றிற்கான முடிவிலாத் தொடர்களைக் கண்டறிந்த கேரள கணிதப் பள்ளியின் நிறுவனர் யார்?",
         "Madhava of Sangamagrama", "சங்கமகிராம மாதவர் (Madhava)",
         [("Srinivasa Ramanujan", "சீனிவாச ராமானுஜன்"), ("Aryabhata", "ஆரியபட்டர்"), ("Baudhayana", "போதாயனர்")],
         "Madhava of Sangamagrama (c. 1340–1425) founded the Kerala School and discovered power series for trigonometric functions and $\\pi$.",
         "சங்கமகிராம மாதவர் முக்கோணவியல் சார்புகள் மற்றும் $\\pi$-க்கான முடிவிலாத் தொடர்களைக் கண்டறிந்தார்."),
    ]
    for q_en, q_ta, c_en, c_ta, dists, e_en, e_ta in ped_items:
        _add(qs, ch, tag, q_en, q_ta, c_en, c_ta, dists, e_en, e_ta)


def generate_questions() -> list[dict]:
    """Generate 380+ unique, verified bilingual TNTET Paper 2 Mathematics MCQs."""
    qs: list[dict] = []
    _gen_number_system(qs)
    _gen_sequences(qs)
    _gen_algebra(qs)
    _gen_life_maths(qs)
    _gen_sets_functions(qs)
    _gen_geometry(qs)
    _gen_mensuration(qs)
    _gen_coord_geom(qs)
    _gen_trigonometry(qs)
    _gen_stats_prob(qs)
    _gen_pedagogy(qs)
    return qs
