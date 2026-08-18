from tools import (
    analyze_resume_match,
    analyze_candidate_profile,
)

def test_analyze_resume_match():
    result = analyze_resume_match()

    assert "Python" in result
    assert "SQL" in result
    assert "Power BI" in result
    assert "Data visualization" in result
    assert "Data analysis" in result

    assert "Matching requirements" in result
    assert "Missing requirements" in result


def test_analyze_candidate_profile():
    result = analyze_candidate_profile()

    assert "Python" in result
    assert "SQL" in result
    assert "Power BI" in result

    assert "Data visualization" in result
    assert "Data analysis" in result

    assert "Supported by LinkedIn" in result
    assert "Not supported by the provided profile" in result