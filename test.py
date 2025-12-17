import os
import pandas as pd
import re

folder = "data/ai_generated"
rows = []

def get_file_number(filename):
    # Extract numbers from filename like "email_14.txt"
    match = re.search(r'(\d+)', filename)
    if match:
        return int(match.group(1))
    return None

for f in os.listdir(folder):
    if f.endswith(".txt"):
        file_num = get_file_number(f)
        if file_num is None:
            continue  # skip files without numbers

        # Apply your labeling logic
        if 1 <= file_num <= 13:
            label = 1  # phishing
        elif 14 <= file_num <= 23:
            label = 0  # safe
        elif 24 <= file_num <= 60:
            label = 1  # phishing
        elif 61 <= file_num <= 83:
            label = 0  # safe
        else:
            continue  # out-of-range files ignored

        # Read file text
        with open(os.path.join(folder, f), 'r', errors='ignore') as fh:
            txt = fh.read()

        rows.append({"text": txt, "label": label})

df_ai = pd.DataFrame(rows)
df_ai.to_csv("ai_generated.csv", index=False)

print("CSV created successfully with", len(df_ai), "rows.")
df_ai.head()
