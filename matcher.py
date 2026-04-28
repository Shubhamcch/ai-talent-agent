def match_score(candidate, jd):
    score = 0

    matched_skills = set(candidate["skills"]) & set(jd["skills"])
    score += len(matched_skills) * 20

    if candidate["experience"] >= jd["experience"]:
        score += 30

    return min(score, 100)