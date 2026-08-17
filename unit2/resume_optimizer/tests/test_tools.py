from pathlib import Path
from tools import (
    analyze_resume_match,
    analyze_candidate_profile,
    optimize_resume,
)


def test_analyze_resume_match():
    result = analyze_resume_match()

    assert "Python" in result
    assert "SQL" in result
    assert "Power BI" in result
    assert "Data visualization" in result
    assert "Data analysis" in result


def test_analyze_candidate_profile():
    result = analyze_candidate_profile()

    assert "Data visualization" in result
    assert "Data analysis" in result


def test_optimize_resume(tmp_path):
    resume_path = Path("input/resume.tex")
    output_path = tmp_path / "optimized_resume.tex"

    original_resume = resume_path.read_text(encoding="utf-8")

    result = optimize_resume(
        resume_path=str(resume_path),
        output_path=str(output_path),
        changes="Add Data visualization and Data analysis to the skills section.",
    )

    assert output_path.exists()
    assert "Optimized resume saved to" in result

    optimized_resume = output_path.read_text(encoding="utf-8")

    assert "Data Visualization" in optimized_resume
    assert "Data Analysis" in optimized_resume

    # The original resume must remain unchanged.
    assert resume_path.read_text(encoding="utf-8") == original_resume