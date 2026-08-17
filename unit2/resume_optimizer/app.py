from smolagents import CodeAgent, InferenceClientModel

from tools import (
    analyze_resume_match,
    analyze_candidate_profile,
    optimize_resume,
)

agent = CodeAgent(
    tools=[
        analyze_resume_match,
        analyze_candidate_profile,
        optimize_resume,
    ],

    model=InferenceClientModel(
        model_id="Qwen/Qwen2.5-Coder-32B-Instruct"
    ),

    max_steps=5,
)

agent.run(
    """
    Analyze the candidate's fit for the job and optimize the resume.

    You MUST use all three tools.

    First, use analyze_resume_match to compare the resume
    with the job description.

    Then, use analyze_candidate_profile to check whether
    missing requirements are supported by the candidate's
    LinkedIn profile.

    Finally, use optimize_resume to create an optimized
    copy of the resume.

    Only apply improvements that are supported by the
    resume or LinkedIn profile.

    Never invent:
    - skills
    - experience
    - responsibilities
    - achievements
    - technologies

    Preserve the original resume.

    Save the optimized version as:
    output/optimized_resume.tex

    Explain what was changed.
    """
)