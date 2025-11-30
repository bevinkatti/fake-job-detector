import pandas as pd
from pathlib import Path


PROCESSED_PATH = Path("data/processed/enhanced_training_data.csv")
RAW_DIR = Path("data/raw")


REQUIRED_COLS = ["text", "title", "company", "email", "salary", "location", "label"]


def load_kaggle_dataset() -> pd.DataFrame:
    kaggle_path = RAW_DIR / "fake_job_postings.csv"  # rename if your file is different
    if not kaggle_path.exists():
        print(f"[WARN] Kaggle file not found at {kaggle_path}. Skipping Kaggle dataset.")
        return pd.DataFrame(columns=REQUIRED_COLS)

    print(f"[INFO] Loading Kaggle dataset from {kaggle_path}")
    df = pd.read_csv(kaggle_path)

    # Make sure expected columns exist
    for col in ["title", "company_profile", "description", "requirements", "benefits", "company", "location"]:
        if col not in df.columns:
            df[col] = ""

    # Build unified text field
    df["text"] = (
        df["title"].fillna("") + " " +
        df["company_profile"].fillna("") + " " +
        df["description"].fillna("") + " " +
        df["requirements"].fillna("") + " " +
        df["benefits"].fillna("")
    )

    # Map fraudulent  label
    if "fraudulent" in df.columns:
        df["label"] = df["fraudulent"].apply(lambda x: "fake" if x == 1 else "legit")
    else:
        # Fallback: if no fraudulent column, treat all as legit
        df["label"] = "legit"

    # Build output dataframe with required columns
    out = pd.DataFrame()
    out["text"] = df["text"].fillna("")
    out["title"] = df["title"].fillna("")
    out["company"] = df["company"].fillna("")
    out["email"] = ""  # Kaggle dataset doesn't have email
    out["salary"] = df["salary_range"].fillna("") if "salary_range" in df.columns else ""
    out["location"] = df["location"].fillna("")
    out["label"] = df["label"].astype(str).str.strip().str.lower()

    print(f"[INFO] Kaggle dataset loaded with {len(out)} rows")
    return out


def load_custom_file(filename: str) -> pd.DataFrame:
    path = RAW_DIR / filename
    if not path.exists():
        print(f"[WARN] Custom file {filename} not found. Skipping.")
        return pd.DataFrame(columns=REQUIRED_COLS)

    print(f"[INFO] Loading custom data from {path}")
    df = pd.read_csv(path)

    # Ensure all required columns exist
    for col in REQUIRED_COLS:
        if col not in df.columns:
            df[col] = ""

    df = df[REQUIRED_COLS].copy()
    df["text"] = df["text"].fillna("")
    df["label"] = df["label"].astype(str).str.strip().str.lower()

    print(f"[INFO] Loaded {len(df)} rows from {filename}")
    return df


def generate_training_data():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)

    kaggle_df = load_kaggle_dataset()
    custom_scams_df = load_custom_file("custom_scams.csv")
    custom_legit_df = load_custom_file("custom_legit.csv")

    all_df = pd.concat([kaggle_df, custom_scams_df, custom_legit_df], ignore_index=True)

    # Drop rows with empty text or label
    all_df = all_df[(all_df["text"].str.strip() != "") & (all_df["label"].str.strip() != "")]
    # Remove exact text duplicates
    all_df = all_df.drop_duplicates(subset=["text"])

    # Shuffle for better training mix
    all_df = all_df.sample(frac=1.0, random_state=42).reset_index(drop=True)

    all_df.to_csv(PROCESSED_PATH, index=False)
    print(f"[OK] Saved merged training data to {PROCESSED_PATH} with {len(all_df)} rows")


if __name__ == "__main__":
    generate_training_data()
