import re

# manual mapping (core business logic)
SKILL_MAPPING = {
    "python3": "python",
    "py": "python",
    "python programming": "python",
    "postgresql": "postgres",
    "psql": "postgres",
    "aws s3": "aws",
    "amazon web services": "aws",
    "gcp": "google cloud",
    "google cloud platform": "google cloud",
}

def clean_text(text: str) -> str:
    """
    Basic cleaning:
    - lowercase
    - remove extra spaces
    - remove special chars
    """
    text = text.lower()
    text = text.strip()
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text


def normalize_skill(skill: str) -> str:
    """
    Main normalization function
    """
    if not skill:
        return None

    skill = clean_text(skill)

    # direct mapping
    if skill in SKILL_MAPPING:
        return SKILL_MAPPING[skill]

    return skill