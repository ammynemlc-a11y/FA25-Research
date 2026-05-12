import pandas as pd
from collections import Counter

# 1. Load the extracted skills data
df = pd.read_csv("jobs_with_skills_sample.csv")

print("Columns:", df.columns)
print("\nSample extracted skills:\n")
print(df["required_skills_extracted"].head())


# 2. Split the comma-separated skills into lists
def split_skills(skill_str):
    if pd.isna(skill_str):
        return []
    return [s.strip() for s in skill_str.split(",")]

df["skills_list"] = df["required_skills_extracted"].apply(split_skills)

print("\nParsed skills list:")
print(df["skills_list"].head())


# 3. Define a small, clear canonical mapping
CANONICAL_SKILLS = {
    "react": ["react", "reactjs", "react native"],
    "nextjs": ["next.js", "nextjs"],
    "nodejs": ["node.js", "nodejs"],
    "typescript": ["typescript"],
    "python": ["python"],
    "java": ["java"],
    "golang": ["go", "golang"],
    "csharp": ["c#", "csharp"],
    "dotnet": [".net"],
    "aws": ["aws"],
    "docker": ["docker"],
    "cicd": ["ci/cd", "ci cd", "ci-cd"],
    "postgresql": ["postgres", "postgresql"],
    "redis": ["redis"],
    "dynamodb": ["dynamodb"],
    "sql": ["sql"],
    "nosql": ["nosql"],
    "ml": ["machine learning", "ml"],
    "ai": ["ai", "ai applications"],
    "llm": ["llm", "llm agentic workflows"],
    "ds_algos": ["data structures", "algorithms"],
    "system_design": ["system design"],
}

def normalize_phrases(phrases):
    normalized = set()
    for phrase in phrases:
        phrase_l = phrase.lower()
        for canon, variants in CANONICAL_SKILLS.items():
            if any(v in phrase_l for v in variants):
                normalized.add(canon)
    return list(normalized)

df["normalized_skills"] = df["skills_list"].apply(normalize_phrases)

print("\nNormalized skills:")
print(df["normalized_skills"].head())


# 4. Save to a new CSV
df.to_csv("jobs_with_normalized_skills.csv", index=False)
print("\nSaved jobs_with_normalized_skills.csv!")


# 5. Compute simple frequency counts for poster use
all_norm_skills = []
for skills in df["normalized_skills"]:
    all_norm_skills.extend(skills)

counter = Counter(all_norm_skills)
print("\nTop normalized skills in this sample:\n")
for skill, count in counter.most_common(15):
    print(f"{skill}: {count}")

