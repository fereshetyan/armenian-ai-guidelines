#!/usr/bin/env python3
"""Objective lint checks for Eastern Armenian text.

Only checks that do not require human judgement: spelling of normative terms,
known calques, punctuation mechanics, and repeated passive constructions.
Naturalness and register are out of scope.

Usage
    python3 armenian_lint.py FILE [FILE ...]
    python3 armenian_lint.py < FILE
    cat FILE | python3 armenian_lint.py --json
    python3 armenian_lint.py FILE --heuristics

Exit code: 1 if any error-level finding, 0 otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass

ARM = r"\u0531-\u0587"

# (rule id, level, pattern, message)
RULES: list[tuple[str, str, str, str]] = [
    (
        "cyber-spelling",
        "error",
        r"կիբեր(անվտանգություն|միջադեպ|հարձակում)",
        "Թավ «ռ»-ով՝ կիբեռ... (ՀՀ օրենք ՀՕ-442-Ն, հոդվ. 3)",
    ),
    (
        "calque-actually",
        "error",
        r"տեղի է ունեցել\s+իրականում",
        "«Actually happened»-ի բառացի թարգմանություն. գրիր՝ իրականում / փաստացի",
    ),
    (
        "copula-handisanum",
        "warn",
        r"հանդիսանում\s+(է|են)",
        "«Հանդիսանալ»-ը կապակցական բայ չէ. սովորաբար բավարար է «է/են»",
    ),
    (
        "passive-my-side",
        "warn",
        r"մեր\s+կողմից",
        "Պաշտոնական տեքստում առաջին դեմքի ավելորդ գործածություն",
    ),
    (
        "calque-frameworks",
        "warn",
        r"այս\s+շրջանակներում",
        "Ռուսերեն «в этих рамках»։ Գրիր՝ այս համատեքստում / այս առումով",
    ),
    ("filler-at-moment", "warn", r"տվյալ\s+պահին", "Լցոն. գրիր՝ այժմ / ներկայումս"),
    ("calque-db", "warn", r"տվյալների\s+բազա", "Գրիր՝ տվյալների շտեմարան"),
    ("borrowed-info", "warn", r"ինֆորմացիա", "Գրիր՝ տեղեկատվություն / տեղեկություն"),
    (
        "user-friendly",
        "warn",
        r"օգտագործողի\s+բարեկամական",
        "Գրիր՝ օգտագործողի համար հարմար",
    ),
    (
        "western-orthography",
        "warn",
        r"ութիւն",
        "Արևմտահայերեն վերջավորություն արևելահայերեն տեքստում. գրիր՝ -ություն",
    ),
    (
        "latin-fullstop",
        "info",
        rf"[{ARM}]\.(?=\s|$)",
        "Հայերեն նախադասությունն ավարտվում է ։-ով, ոչ լատինական .-ով",
    ),
    (
        "comma-before-ew",
        "info",
        r",\s+և\s",
        "Միատարր անդամների թվարկման մեջ «և»-ից առաջ ստորակետ չի դրվում",
    ),
    ("ew-ligature", "info", "\u0565\u0582", "«և»-ը մեկ նշան է, ոչ «ե» + «ւ»"),
    (
        "space-before-punct",
        "error",
        r"(?<=[\u0531-\u0587])\s+[։,;:]",
        "Հայերեն բառից հետո՝ բացատ, ապա կետադրական նշան։ Բացատը հանիր",
    ),
]

# Heuristic checks: noisier, off by default.
HEURISTICS: list[tuple[str, str, str, str]] = [
    (
        "verb-final",
        "info",
        "",
        "Երկար նախադասություն՝ ստորոգյալը վերջում. ստուգիր, արդյոք դա բխում է շեշտադրումից",
    ),
    ("passive-chain", "info", "", "Կրավորականի շղթա (3+)՝ տեքստը ծանրանում է"),
]

FINITE_END = re.compile(r"(ում|ել|վել|աց|եց|վեց|ան|են|էր|իր)$")


@dataclass
class Finding:
    file: str
    line: int
    rule: str
    level: str
    message: str
    snippet: str


def snippet(line: str, start: int, end: int, width: int = 28) -> str:
    left = max(0, start - width)
    right = min(len(line), end + width)
    text = line[left:right].strip()
    return ("…" if left else "") + text + ("…" if right < len(line) else "")


def lint_text(text: str, name: str, heuristics: bool = False) -> list[Finding]:
    findings: list[Finding] = []
    lines = text.splitlines()

    for lineno, line in enumerate(lines, 1):
        for rule, level, pattern, message in RULES:
            for m in re.finditer(pattern, line, re.IGNORECASE):
                findings.append(
                    Finding(
                        name,
                        lineno,
                        rule,
                        level,
                        message,
                        snippet(line, m.start(), m.end()),
                    )
                )

    if heuristics:
        findings.extend(_verb_final(lines, name))
        findings.extend(_passive_chain(text, name))

    findings.sort(key=lambda f: (f.line, f.rule))
    return findings


def _sentences(lines: list[str]) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    for lineno, line in enumerate(lines, 1):
        if line.lstrip().startswith(("#", "|", "```", ">", "-", "*", "1.")):
            continue
        for part in re.split(r"[։.!?]+", line):
            part = part.strip()
            if part:
                out.append((lineno, part))
    return out


def _verb_final(lines: list[str], name: str) -> list[Finding]:
    findings = []
    for lineno, sentence in _sentences(lines):
        words = sentence.split()
        if len(words) < 10:
            continue
        last = re.sub(rf"[^\w{ARM}]", "", words[-1])
        if FINITE_END.search(last):
            findings.append(
                Finding(
                    name,
                    lineno,
                    "verb-final",
                    "info",
                    "Երկար նախադասություն՝ ստորոգյալը վերջում. ստուգիր շեշտադրումը",
                    sentence[:70],
                )
            )
    return findings


def _passive_chain(text: str, name: str) -> list[Finding]:
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if len(re.findall(r"վում\s+(է|են)|վել\s+(է|են)", line)) >= 3:
            findings.append(
                Finding(
                    name,
                    lineno,
                    "passive-chain",
                    "info",
                    "Կրավորականի շղթա (3+)՝ տեքստը ծանրանում է",
                    line.strip()[:70],
                )
            )
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Objective lint checks for Eastern Armenian."
    )
    parser.add_argument("files", nargs="*", help="files to check; stdin if omitted")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument(
        "--heuristics", action="store_true", help="enable noisy heuristic checks"
    )
    args = parser.parse_args()

    sources: list[tuple[str, str]] = []
    if args.files:
        for path in args.files:
            try:
                with open(path, encoding="utf-8") as fh:
                    sources.append((path, fh.read()))
            except OSError as exc:
                print(f"error: {exc}", file=sys.stderr)
                return 2
    else:
        sources.append(("<stdin>", sys.stdin.read()))

    all_findings: list[Finding] = []
    for name, text in sources:
        all_findings.extend(lint_text(text, name, args.heuristics))

    if args.json:
        print(
            json.dumps([asdict(f) for f in all_findings], ensure_ascii=False, indent=2)
        )
    else:
        for f in all_findings:
            print(f"{f.file}:{f.line}: [{f.level}] {f.message}")
            print(f"    {f.snippet}")
        counts = {
            lvl: sum(1 for f in all_findings if f.level == lvl)
            for lvl in ("error", "warn", "info")
        }
        print(
            f"\n{counts['error']} error, {counts['warn']} warn, {counts['info']} info"
        )

    return 1 if any(f.level == "error" for f in all_findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
