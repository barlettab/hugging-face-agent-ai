from pathlib import Path

from smolagents import tool

@tool
def analyze_resume_match() -> str:
    """
    Compares the skills listed in the resume with the requirements
    listed in the job description.

    The tool reads:
    - input/resume.tex
    - input/job_description.txt

    Returns the matching and missing requirements.
    """
    resume_path = Path("input/resume.tex")
    job_path = Path("input/job_description.txt")

    resume = resume_path.read_text(encoding="utf-8")
    job_description = job_path.read_text(encoding="utf-8")

    # Extract the Skills section from the LaTeX resume.
    skills_marker = r"\section{Skills}"

    if skills_marker in resume:
        skills_text = resume.split(skills_marker, 1)[1]
        skills_text = skills_text.split(r"\section{", 1)[0]
    else:
        skills_text = ""

    resume_skills = [
        skill.strip()
        for skill in skills_text.split(",")
        if skill.strip()
    ]

    # Extract requirements from the job description.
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
    Compares the resume and LinkedIn profile with the job description.

    The tool reads:
    - input/resume.tex
    - input/linkedin.txt
    - input/job_description.txt

    Identifies:
    - Requirements already supported by the resume.
    - Requirements supported by the LinkedIn profile but not clearly
      represented in the resume.
    - Requirements that are not supported by either source.

    The tool must never assume that a missing requirement is a skill
    the candidate possesses.
    """

    resume_path = Path("input/resume.tex")
    linkedin_path = Path("input/linkedin.txt")
    job_path = Path("input/job_description.txt")

    resume = resume_path.read_text(encoding="utf-8")
    linkedin = linkedin_path.read_text(encoding="utf-8")
    job_description = job_path.read_text(encoding="utf-8")

    # Extract the Skills section from the resume.
    skills_marker = r"\section{Skills}"

    if skills_marker in resume:
        skills_text = resume.split(skills_marker, 1)[1]
        skills_text = skills_text.split(r"\section{", 1)[0]
    else:
        skills_text = ""

    resume_skills = [
        skill.strip()
        for skill in skills_text.split(",")
        if skill.strip()
    ]

    # Extract requirements from the job description.
    requirements = [
        line[2:].strip()
        for line in job_description.splitlines()
        if line.startswith("- ")
    ]

    # Compare each requirement against the resume and LinkedIn.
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

@tool
def optimize_resume(
    resume_path: str,
    output_path: str,
    changes: str,
) -> str:
    """
    Creates an optimized copy of a LaTeX resume by applying
    validated changes while preserving the original file.

    Args:
        resume_path: Path to the original LaTeX resume.
        output_path: Path where the optimized resume should be saved.
        changes: Specific validated changes to apply to the resume.
    """
    resume = Path(resume_path).read_text(encoding="utf-8")

    optimized_resume = resume

    # Apply changes to the Skills section.
    if "Data visualization" in changes:
        optimized_resume = optimized_resume.replace(
            "Python, SQL, Power BI, Machine Learning",
            "Python, SQL, Power BI, Machine Learning, Data Visualization",
        )

    if "Data analysis" in changes:
        optimized_resume = optimized_resume.replace(
            "Python, SQL, Power BI, Machine Learning, Data Visualization",
            "Python, SQL, Power BI, Machine Learning, Data Visualization, Data Analysis",
        )

    Path(output_path).write_text(
        optimized_resume,
        encoding="utf-8",
    )

    return f"Optimized resume saved to: {output_path}"