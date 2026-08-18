from pathlib import Path

from smolagents import tool


@tool
def analyze_resume_match() -> str:
    """
    Compares the skills listed in the resume with the requirements
    listed in the job description.

    Reads:
    - input/resume.tex
    - input/job_description.txt

    Returns matching and missing requirements.
    """

    resume = Path("input/resume.tex").read_text(encoding="utf-8")
    job_description = Path(
        "input/job_description.txt"
    ).read_text(encoding="utf-8")

    skills_marker = r"\section{Skills}"

    if skills_marker in resume:
        skills_text = resume.split(skills_marker, 1)[1]
        skills_text = skills_text.split(
            r"\section{", 1
        )[0]
    else:
        skills_text = ""

    resume_skills = [
        skill.strip()
        for skill in skills_text.split(",")
        if skill.strip()
    ]

    requirements = [
        line[2:].strip()
        for line in job_description.splitlines()
        if line.startswith("- ")
    ]

    matching = [
        requirement
        for requirement in requirements
        if any(
            requirement.lower() == skill.lower()
            for skill in resume_skills
        )
    ]

    missing = [
        requirement
        for requirement in requirements
        if requirement not in matching
    ]

    return (
        f"Resume skills: {resume_skills}\n"
        f"Job requirements: {requirements}\n"
        f"Matching requirements: {matching}\n"
        f"Missing requirements: {missing}"
    )


@tool
def analyze_candidate_profile() -> str:
    """
    Checks whether job requirements that are missing from the resume
    are supported by the candidate's LinkedIn profile.

    Reads:
    - input/resume.tex
    - input/linkedin.txt
    - input/job_description.txt

    Never assumes that a missing requirement is a skill
    the candidate possesses.
    """

    resume = Path("input/resume.tex").read_text(
        encoding="utf-8"
    )

    linkedin = Path("input/linkedin.txt").read_text(
        encoding="utf-8"
    )

    job_description = Path(
        "input/job_description.txt"
    ).read_text(encoding="utf-8")

    skills_marker = r"\section{Skills}"

    if skills_marker in resume:
        skills_text = resume.split(skills_marker, 1)[1]
        skills_text = skills_text.split(
            r"\section{", 1
        )[0]
    else:
        skills_text = ""

    resume_skills = [
        skill.strip()
        for skill in skills_text.split(",")
        if skill.strip()
    ]

    requirements = [
        line[2:].strip()
        for line in job_description.splitlines()
        if line.startswith("- ")
    ]

    covered_by_resume = []
    supported_by_linkedin = []
    unsupported = []

    for requirement in requirements:
        requirement_lower = requirement.lower()

        in_resume = any(
            requirement_lower == skill.lower()
            for skill in resume_skills
        )

        in_linkedin = requirement_lower in linkedin.lower()

        if in_resume:
            covered_by_resume.append(requirement)

        elif in_linkedin:
            supported_by_linkedin.append(requirement)

        else:
            unsupported.append(requirement)

    return (
        f"Covered by resume: {covered_by_resume}\n"
        f"Supported by LinkedIn but not clearly in resume: "
        f"{supported_by_linkedin}\n"
        f"Not supported by the provided profile: {unsupported}"
    )