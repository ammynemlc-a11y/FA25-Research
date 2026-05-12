import pandas as pd
from collections import Counter

df = pd.read_csv("jobs_with_skills_sample.csv")

# ----- Required skills frequency -----
all_required = []

for skills_str in df["required_skills_extracted"].dropna():
    for s in skills_str.split(","):
        skill = s.strip()
        if skill:
            all_required.append(skill.lower())  # normalize

counter = Counter(all_required)

print("Top required skills in this sample:\n")
for skill, count in counter.most_common(10):
    print(f"{skill}: {count}")

# ----- Degree requirements -----
print("\nDegree requirements in this sample:\n")
print(df["degree_required_extracted"].value_counts(dropna=False))

# ----- Years of experience -----
print("\nYears of experience requirements:\n")
print(df["yoe_required_extracted"].value_counts(dropna=False))
