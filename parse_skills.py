import os
import json
import pandas as pd
from dotenv import load_dotenv
from google import genai

# 1. Load environment variables from .env
load_dotenv()

# 2. Create Gemini client
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY not found in environment")

client = genai.Client(api_key=api_key)

MODEL = "gemini-2.5-flash"  # fast, good for this kind of task


# def extract_skills_from_description(description: str) -> dict:
#     """
#     Call Gemini to extract structured info from a job description.
#     Returns a Python dict with fixed keys.
#     """
#     prompt = """
# You are helping a university analyze job postings.

# From the following job description, extract the following fields and return ONLY valid JSON:

# - required_skills: list of strings (hard/technical skills explicitly required)
# - preferred_skills: list of strings (nice-to-have, preferred, bonus)
# - yoe_required: string or null (years of experience required)
# - degree_required: string or null (any degree or education requirement)
# - salary_info: string or null (any salary or compensation details)

# Respond ONLY with JSON, no explanation.
# """

#     response = client.models.generate_content(
#         model=MODEL,
#         contents=prompt + "\n\nJOB DESCRIPTION:\n" + description,
#     )

#     raw_text = response.text.strip()
#     # The model should return valid JSON because we asked it to.
#     # If it ever fails, this will raise a JSONDecodeError (we can handle later).
#     return json.loads(raw_text)

def extract_skills_from_description(description: str) -> dict:
    """
    Call Gemini to extract structured info from a job description.
    Returns a Python dict with fixed keys.
    """
    prompt = """
You are helping a university analyze job postings.

From the following job description, extract the following fields and return ONLY valid JSON:

- required_skills: list of strings (hard/technical skills explicitly required)
- preferred_skills: list of strings (nice-to-have, preferred, bonus)
- yoe_required: string or null (years of experience required)
- degree_required: string or null (any degree or education requirement)
- salary_info: string or null (any salary or compensation details)

Respond ONLY with JSON, no explanation.
"""

    # Use a structured "user" message
    response = client.models.generate_content(
        model=MODEL,
        contents=[
            {
                "role": "user",
                "parts": [
                    {"text": prompt},
                    {"text": "\n\nJOB DESCRIPTION:\n"},
                    {"text": description},
                ],
            }
        ],
    )

    raw_text = response.text.strip()

    if not raw_text:
        raise RuntimeError("Empty response from Gemini (no text returned).")

    # Sometimes models wrap JSON in ```json ... ``` fences; strip those
    if raw_text.startswith("```"):
        lines = raw_text.splitlines()
        # drop first line (``` or ```json)
        lines = lines[1:]
        # drop last line if it's ``` 
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        raw_text = "\n".join(lines).strip()

    try:
        return json.loads(raw_text)
    except json.JSONDecodeError as e:
        print("DEBUG: raw_text from Gemini was:\n")
        print(raw_text[:800])  # show first 800 chars
        print("\nEND DEBUG\n")
        raise e



if __name__ == "__main__":
    df = pd.read_csv("jobs.csv")

    rows = []
    # Limit to first 10 rows while testing so we don't spam the API
    for idx, row in df.head(10).iterrows():
        desc = row.get("description", "")
        title = row.get("title", "Unknown title")

        if not isinstance(desc, str) or not desc.strip():
            print(f"Skipping row {idx} (no description)")
            continue

        print(f"\nProcessing row {idx}: {title}")
        print("Description length:", len(desc))

        try:
            skills = extract_skills_from_description(desc)
        except Exception as e:
            print(f"  Error calling Gemini for row {idx}: {e}")
            continue

        # Copy original row to a dict and extend it with extracted fields
        out = row.to_dict()
        out["required_skills_extracted"] = ", ".join(skills.get("required_skills", []))
        out["preferred_skills_extracted"] = ", ".join(skills.get("preferred_skills", []))
        out["yoe_required_extracted"] = skills.get("yoe_required")
        out["degree_required_extracted"] = skills.get("degree_required")
        out["salary_info_extracted"] = skills.get("salary_info")

        rows.append(out)

    if rows:
        out_df = pd.DataFrame(rows)
        out_df.to_csv("jobs_with_skills_sample.csv", index=False)
        print("\nSaved jobs_with_skills_sample.csv with", len(out_df), "rows")
    else:
        print("No rows processed.")

