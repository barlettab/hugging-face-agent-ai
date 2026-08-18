from smolagents import CodeAgent, InferenceClientModel

from tools import (
    analyze_resume_match,
    analyze_candidate_profile,
)


agent = CodeAgent(
    tools=[
        analyze_resume_match,
        analyze_candidate_profile,
    ],
    model=InferenceClientModel(
        model_id="Qwen/Qwen2.5-Coder-32B-Instruct"
    ),
    max_steps=4,
)


agent.run(
    """
    Analyze the candidate's fit for the job.

    You MUST use both tools.

    First, use analyze_resume_match to compare the
    resume with the job description.

    Then, use analyze_candidate_profile to determine
    whether missing requirements are supported by
    the candidate's LinkedIn profile.

    Provide a concise final analysis containing:

    1. Requirements already covered by the resume.
    2. Requirements supported by LinkedIn but not clearly
       represented in the resume.
    3. Requirements not supported by either source.
    4. Suggestions for what could reasonably be highlighted
       in the resume.

    Never invent skills, experience, responsibilities,
    achievements, or technologies.
    """
)