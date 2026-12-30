"""Package the report and its sources, leaving the original PDF in place."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "submission" / "数学建模第二次上机报告.pdf"
OUTPUT = ROOT / "submission" / "project-02_提交材料.zip"
SOURCES = (
    ".gitignore", "README.md", "requirements.txt",
    "docs/assignment/数学建模第二次上机题目.docx", "docs/solution_notes.md",
    "docs/latex/main.tex", "docs/latex/assets/cug-emblem.png",
    "scripts/build_report.sh", "scripts/package_submission.py", "scripts/make_materials.py",
    "src/check_global_limit.py", "src/verify_results.py", "src/solve_problem1.py",
    "src/solve_problem2.py", "src/solve_problem3.py",
    "results/logs/problem1_global_limit_run.txt", "results/logs/problem1_run.txt",
    "results/logs/problem2_run.txt", "results/logs/problem3_run.txt",
)


def report_source():
    if REPORT.is_file():
        return REPORT
    existing = [p for p in REPORT.parent.glob(f"{REPORT.stem}_*.pdf") if p.is_file()]
    if len(existing) == 1:
        return existing[0]
    raise FileNotFoundError("缺少唯一的报告 PDF，请先运行 bash scripts/build_report.sh")


def submission_files():
    for name in SOURCES:
        yield ROOT / name
    for problem in ("problem1", "problem1_global", "problem2", "problem3"):
        yield ROOT / "docs/latex/assets" / f"{problem}_terminal.png"
        yield ROOT / "results/screenshots" / f"{problem}_terminal_original.png"
        figure = ROOT / "results/figures" / f"{problem}_result.png"
        if figure.is_file():
            yield figure


def main():
    report = report_source()
    temporary = OUTPUT.with_suffix(".zip.tmp")
    try:
        with ZipFile(temporary, "w", ZIP_DEFLATED) as archive:
            for path in submission_files():
                archive.write(path, Path("project-02") / path.relative_to(ROOT))
            archive.write(report, Path("project-02") / REPORT.relative_to(ROOT))
        temporary.replace(OUTPUT)
    finally:
        temporary.unlink(missing_ok=True)
    print(OUTPUT)


if __name__ == "__main__":
    main()
