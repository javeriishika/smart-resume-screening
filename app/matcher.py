from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match(
    jd,
    resume,
    jd_skills,
    resume_skills,
    experience
):

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform([jd, resume])

    similarity_score = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    match_score = round(similarity_score * 100, 2)

    matched_skills = list(
        set(jd_skills) & set(resume_skills)
    )

    missing_skills = list(
        set(jd_skills) - set(resume_skills)
    )

    explanation = generate_explanation(
        score=match_score,
        matched=matched_skills,
        missing=missing_skills
    )

    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "experience": experience,
        "explanation": explanation
    }


def generate_explanation(score, matched, missing):

    if score >= 80:
        strength = "strong"

    elif score >= 60:
        strength = "moderate"

    else:
        strength = "weak"

    explanation = (
        f"The resume has a {strength} match with the job description. "
        f"The candidate matches {len(matched)} required skills "
        f"and is missing {len(missing)} skills. "
    )

    if matched:
        explanation += (
            f"Matched skills include: {', '.join(matched)}. "
        )

    if missing:
        explanation += (
            f"Missing skills include: {', '.join(missing)}."
        )

    return explanation