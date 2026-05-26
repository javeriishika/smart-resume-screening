import re

SKILLS_DB = [
    "python",
    "java",
    "c++",
    "sql",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "fastapi",
    "django",
    "flask",
    "nlp",
    "data analysis",
    "pandas",
    "numpy",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "git",
    "linux",
    "opencv",
    "langchain",
    "rag",
    "generative ai",
    "llm"
]


def extract_skills(text: str):

    text = text.lower()

    found_skills = []

    for skill in SKILLS_DB:

        if skill.lower() in text:
            found_skills.append(skill)

    return list(set(found_skills))


def extract_experience(text: str):

    text = text.lower()

    pattern = r'(\d+)\s*(?:years|year)'

    matches = re.findall(pattern, text)

    if matches:
        return max(matches)

    return "Not Mentioned"