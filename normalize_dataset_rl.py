import pandas as pd
import math

# Load dataset
data = pd.read_csv("gesture_data_right.csv", header=None)

features = data.iloc[:, :-1]
labels = data.iloc[:, -1]

normalized_rows = []

for _, row in features.iterrows():

    landmarks = row.values.reshape(21, 2)

    wrist = landmarks[0]

    # Step 1: Translate (remove position)
    translated = landmarks - wrist

    # Step 2: Calculate hand size
    middle_tip = landmarks[12]
    hand_size = math.dist(wrist, middle_tip)

    if hand_size == 0:
        continue

    # Step 3: Scale normalization
    normalized = translated / hand_size

    normalized_rows.append(normalized.flatten())

# Convert to dataframe
normalized_df = pd.DataFrame(normalized_rows)

# Add labels
normalized_df["label"] = labels[:len(normalized_df)].values

# Save new dataset
normalized_df.to_csv("gesture_data_right_normalized.csv", index=False, header=False)

print("Normalization complete.")