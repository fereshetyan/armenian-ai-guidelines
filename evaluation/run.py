#!/usr/bin/env python3
"""Run the register evaluation: baseline vs skill, same model, same prompts.

Both conditions run with an empty XDG_CONFIG_HOME, so the global AGENTS.md
and globally installed skills are out of the picture and the only difference
between A and B is the skill itself.

Condition A: the raw prompt.
Condition B: the same prompt plus "use the skill in ./armenian-writing/",
with the skill directory copied into the working directory. The model has to
route to the right style profile by itself, which is part of what is tested.

Usage
    python3 evaluation/run.py --model deepseek/deepseek-flash --runs 1
    python3 evaluation/run.py --cases off-01,conv-01 --runs 1
    python3 evaluation/run.py --dry-run
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "armenian-writing"
CASES_FILE = ROOT / "evaluation" / "test-cases.jsonl"
LINT = ROOT / "evaluation" / "lint" / "armenian_lint.py"

ANSI = re.compile(r"\x1b\[[0-9;]*m")
CYRILLIC = re.compile(r"[\u0400-\u04FF]")
ARMENIAN = re.compile(r"[\u0531-\u0587]")
HEADER = re.compile(r"^>\s+\S+\s+·\s+\S+\s*$", re.MULTILINE)

SKILL_INVOCATION = (
    "\n\nUse the `armenian-writing` skill available in `./armenian-writing/`."
)


def load_cases(only: set[str] | None) -> list[dict]:
    cases = []
    for line in CASES_FILE.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        case = json.loads(line)
        if only and case["id"] not in only:
            continue
        cases.append(case)
    return cases


def clean_output(raw: str) -> str:
    text = ANSI.sub("", raw)
    text = HEADER.sub("", text)
    return text.strip()


def run_once(prompt: str, workdir: Path, env: dict, model: str, timeout: int) -> dict:
    cmd = ["opencode", "run", "--model", model, "--archived", prompt]
    started = time.monotonic()
    try:
        proc = subprocess.run(
            cmd,
            cwd=workdir,
            check=False,
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        out, err, code = proc.stdout, proc.stderr, proc.returncode
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout or ""
        err = exc.stderr or ""
        code = "timeout"
    return {
        "text": clean_output(out.decode() if isinstance(out, bytes) else out),
        "stderr": (err.decode() if isinstance(err, bytes) else err)[-500:],
        "exit": code,
        "seconds": round(time.monotonic() - started, 1),
    }


def language_stats(text: str) -> dict:
    arm = len(ARMENIAN.findall(text))
    cyr = len(CYRILLIC.findall(text))
    total = arm + cyr
    return {
        "arm": arm,
        "cyr": cyr,
        "arm_share": round(arm / total, 2) if total else 0.0,
    }


def forbidden_hits(case: dict, text: str) -> list[dict]:
    """Return every mention of a forbidden phrase with the line it appears in.

    A model may quote the prohibition ("not «կապ է հաստատվել»") while
    obeying it, so a match is a candidate for review, not a verdict.
    """
    hits = []
    for line in text.splitlines():
        low = line.lower()
        for phrase in case.get("forbidden", []):
            if phrase.lower() in low:
                hits.append({"phrase": phrase, "line": line.strip()[:160]})
    return hits


def lint(text: str) -> dict:
    proc = subprocess.run(
        [sys.executable, str(LINT), "--json"],
        input=text,
        check=False,
        capture_output=True,
        text=True,
    )
    try:
        findings = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {"error": 0, "warn": 0, "info": 0, "rules": []}
    counts = {"error": 0, "warn": 0, "info": 0}
    for f in findings:
        counts[f["level"]] = counts.get(f["level"], 0) + 1
    counts["rules"] = sorted({f["rule"] for f in findings})
    return counts


def build_report(manifest: dict, results: list[dict]) -> str:
    lines = [
        "# Փորձի արդյունքներ (Run Report)",
        "",
        f"- Մոդել՝ `{manifest['model']}`",
        f"- Ամսաթիվ՝ {manifest['started']}",
        f"- Դեպքեր՝ {manifest['cases']}, կրկնություններ՝ {manifest['runs']}",
        f"- Սկիլի commit՝ `{manifest['commit']}`",
        "",
        (
            "Աղյուսակը պարունակում է միայն **օբյեկտիվ** չափումներ։ "
            "Ռեգիստրը, բնականությունը և իմաստը գնահատվում են ձեռքով՝ ըստ "
            "[`rubric.md`](../rubric.md)-ի և լրացվում են ստորև՝ երկրորդ աղյուսակում։"
        ),
        "",
        "| Դեպք | Ռեգիստր | A հայ% | B հայ% | A lint | B lint | A արգելված | B արգելված |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in results:
        a, b = r["conditions"]["A"], r["conditions"]["B"]
        lines.append(
            f"| {r['id']} | {r['register']} | "
            f"{int(a['lang']['arm_share'] * 100)}% | {int(b['lang']['arm_share'] * 100)}% | "
            f"{a['lint']['error']}/{a['lint']['warn']} | "
            f"{b['lint']['error']}/{b['lint']['warn']} | "
            f"{len(a['forbidden'])} | {len(b['forbidden'])} |"
        )

    def total(cond: str, key: str) -> int:
        return sum(r["conditions"][cond]["lint"][key] for r in results)

    def forb(cond: str) -> int:
        return sum(len(r["conditions"][cond]["forbidden"]) for r in results)

    def share(cond: str) -> int:
        vals = [r["conditions"][cond]["lang"]["arm_share"] for r in results]
        return round(100 * sum(vals) / len(vals))

    lines += [
        "",
        (
            f"**Ընդամենը.** հայերենի բաժին՝ A {share('A')}% / B {share('B')}% · "
            f"lint error՝ A {total('A', 'error')} / B {total('B', 'error')} · "
            f"warn՝ A {total('A', 'warn')} / B {total('B', 'warn')} · "
            f"արգելված արտահայտություն՝ A {forb('A')} / B {forb('B')}"
        ),
        "",
        "**Արգելվածների մանրամասն.**",
        "",
    ]
    for r in results:
        for cond in ("A", "B"):
            for hit in r["conditions"][cond]["forbidden"]:
                lines.append(f"- `{r['id']}` {cond}՝ `{hit['phrase']}` — {hit['line']}")
    if not any(
        len(r["conditions"][c]["forbidden"]) for r in results for c in ("A", "B")
    ):
        lines.append("- ոչ մի արգելված արտահայտություն չի հանդիպել")
    lines += [
        "",
        (
            "Ցանկը **թեկնածուներ** է, ոչ դատավճիռ. մոդելը կարող է մեջբերել "
            "արգելքը՝ այն չխախտելով («ոչ «կապ է հաստատվել»»)։ Տողը ցուցադրված "
            "է հենց դրա համար. որոշումը՝ մարդու։"
        ),
    ]

    lines += [
        "",
        "## Ձեռքով գնահատում",
        "",
        "| Դեպք | Ռեգիստր | A score | B score | Հաղթող | Նշում |",
        "| :--- | :--- | :---: | :---: | :---: | :--- |",
    ]
    for r in results:
        lines.append(f"| {r['id']} | {r['register']} | | | | |")
    lines += ["", f"**Միջին.** A՝ — · B՝ — · Հաղթանակ՝ —/{len(results)}", ""]

    rules: dict[str, set] = {"A": set(), "B": set()}
    for r in results:
        for cond in ("A", "B"):
            rules[cond].update(r["conditions"][cond]["lint"]["rules"])
    only_b = rules["B"] - rules["A"]
    only_a = rules["A"] - rules["B"]
    if only_a or only_b:
        lines += [
            "**Լինթերի կանոններ, որոնք հանդիպել են միայն մեկ պայմանում.**",
            "",
            f"- Միայն A՝ {', '.join(sorted(only_a)) or '—'}",
            f"- Միայն B՝ {', '.join(sorted(only_b)) or '—'}",
            "",
        ]

    lines += ["---", "", "## Պատասխանները", ""]
    for r in results:
        lines += [f"### {r['id']} · {r['register']}", "", f"> {r['prompt']}", ""]
        for cond in ("A", "B"):
            c = r["conditions"][cond]
            lines += [
                (
                    f"<details><summary><b>{cond}</b> · {c['seconds']}s · "
                    f"{c['lint']['error']} error · հայ {int(c['lang']['arm_share'] * 100)}%</summary>"
                ),
                "",
                "```text",
                c["text"] or "(empty)",
                "```",
                "",
                "</details>",
                "",
            ]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="deepseek/deepseek-flash")
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--cases", default="", help="comma-separated case ids")
    ap.add_argument("--out", default="")
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument(
        "--report-only",
        default="",
        help="regenerate report.md from an existing results dir",
    )
    args = ap.parse_args()

    only = {c.strip() for c in args.cases.split(",") if c.strip()} or None
    cases = load_cases(only)

    if args.report_only:
        out = ROOT / args.report_only
        data = json.loads((out / "raw.json").read_text(encoding="utf-8"))
        by_id = {c["id"]: c for c in load_cases(None)}
        for r in data["results"]:
            case = by_id[r["id"]]
            for cond in ("A", "B"):
                text = r["conditions"][cond]["text"]
                r["conditions"][cond]["lang"] = language_stats(text)
                r["conditions"][cond]["forbidden"] = forbidden_hits(case, text)
                r["conditions"][cond]["lint"] = lint(text)
        (out / "report.md").write_text(
            build_report(data["manifest"], data["results"]), encoding="utf-8"
        )
        print(f"report rewritten in {out}")
        return 0
    if not cases:
        print("no cases matched", file=sys.stderr)
        return 2

    stamp = datetime.now(UTC).strftime("%Y-%m-%dT%H-%M")
    out_dir = ROOT / (args.out or f"evaluation/results/{stamp}")
    commit = (
        subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
            capture_output=True,
            check=False,
            text=True,
        ).stdout.strip()
        or "unknown"
    )

    manifest = {
        "model": args.model,
        "started": stamp,
        "cases": len(cases),
        "runs": args.runs,
        "commit": commit,
    }

    if args.dry_run:
        for case in cases:
            print(f"[A] {case['id']}: {case['prompt'][:70]}...")
            print(f"[B] {case['id']}: same + skill invocation")
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    results = []

    empty_config = Path(tempfile.mkdtemp(prefix="opencode-eval-conf-"))
    env = {**os.environ, "XDG_CONFIG_HOME": str(empty_config)}
    env.pop("OPENCODE_CONFIG", None)

    for case in cases:
        for run in range(1, args.runs + 1):
            workdir = Path(tempfile.mkdtemp(prefix=f"eval-{case['id']}-"))
            entry = {
                "id": case["id"],
                "register": case["register"],
                "prompt": case["prompt"],
                "run": run,
                "conditions": {},
            }
            for cond in ("A", "B"):
                base = workdir / cond
                base.mkdir()
                prompt = case["prompt"]
                if cond == "B":
                    shutil.copytree(SKILL_DIR, base / "armenian-writing")
                    prompt += SKILL_INVOCATION
                print(f"· {case['id']} run{run} {cond}", flush=True)
                res = run_once(prompt, base, env, args.model, args.timeout)
                res["lint"] = lint(res["text"])
                res["lang"] = language_stats(res["text"])
                res["forbidden"] = forbidden_hits(case, res["text"])
                entry["conditions"][cond] = res
                (out_dir / f"{case['id']}-r{run}-{cond}.md").write_text(
                    res["text"] + "\n", encoding="utf-8"
                )
            results.append(entry)
            shutil.rmtree(workdir, ignore_errors=True)

    (out_dir / "raw.json").write_text(
        json.dumps(
            {"manifest": manifest, "results": results}, ensure_ascii=False, indent=2
        ),
        encoding="utf-8",
    )
    (out_dir / "report.md").write_text(
        build_report(manifest, results), encoding="utf-8"
    )
    shutil.rmtree(empty_config, ignore_errors=True)

    print(f"\nwritten to {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
