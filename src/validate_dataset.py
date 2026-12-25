from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "processed" / "PET_RHA_specimen_level_dataset.csv"

df = pd.read_csv(DATA)
required = {
    "Observation_ID", "Mix_ID", "Age_Days", "Specimen",
    "Compressive_Strength_MPa", "PET_pct", "RHA_pct"
}
missing = required.difference(df.columns)
assert not missing, f"Missing required columns: {sorted(missing)}"

assert len(df) == 180, f"Expected 180 specimen records, found {len(df)}"
assert df["Mix_ID"].nunique() == 10, "Expected 10 independent mix groups"
assert sorted(df["Age_Days"].unique().tolist()) == [3, 7, 14, 28, 56, 90]
assert df["Observation_ID"].is_unique, "Observation_ID must be unique"
assert not df[list(required)].isna().any().any(), "Missing values in required fields"
assert not df.duplicated(["Mix_ID", "Age_Days", "Specimen"]).any(), "Duplicate specimen key"
counts = df.groupby(["Mix_ID", "Age_Days"]).size()
assert (counts == 3).all(), "Each mix-age group must contain three specimens"

print("Dataset validation passed.")
print(f"Rows: {len(df)} | Mix groups: {df['Mix_ID'].nunique()} | Ages: {sorted(df['Age_Days'].unique())}")
print(f"Strength range: {df['Compressive_Strength_MPa'].min():.2f}–{df['Compressive_Strength_MPa'].max():.2f} MPa")
