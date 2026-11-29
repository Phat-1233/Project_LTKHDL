"""Shared cleaning steps for the Diabetes 130-US dataset (plan in notebook 01, section 7)."""
import pandas as pd

from src.data_utils import PROCESSED_DIR, EXPIRED_OR_HOSPICE_CODES, load_raw, icd9_group

CLEAN_PATH = PROCESSED_DIR / "diabetic_clean.csv"
DROP_COLUMNS = ["weight", "examide", "citoglipton"]
MISSING_TO_CATEGORY = ["race", "payer_code", "medical_specialty"]
DIAG_COLUMNS = ["diag_1", "diag_2", "diag_3"]


def report(df, step):
    print(f"{step:<45} rows = {len(df):>7,}   cols = {df.shape[1]}")
    return df


def drop_invalid_gender(df):
    return df[df["gender"] != "Unknown/Invalid"]


def drop_expired_or_hospice(df):
    return df[~df["discharge_disposition_id"].isin(EXPIRED_OR_HOSPICE_CODES)]


def drop_columns(df):
    return df.drop(columns=DROP_COLUMNS)


def group_rare_specialties(df, min_share=0.01):
    share = df["medical_specialty"].value_counts(normalize=True)
    keep = share[share >= min_share].index
    out = df.copy()
    is_rare = out["medical_specialty"].notna() & ~out["medical_specialty"].isin(keep)
    out.loc[is_rare, "medical_specialty"] = "Other"
    return out


def fill_missing_category(df):
    return df.fillna({col: "Missing" for col in MISSING_TO_CATEGORY})


def add_diag_groups(df):
    out = df.copy()
    for col in DIAG_COLUMNS:
        out[f"{col}_group"] = out[col].map(icd9_group)
    return out


def rename_not_tested(df):
    return df.replace({"max_glu_serum": {"None": "Not tested"}, "A1Cresult": {"None": "Not tested"}})


def add_target(df):
    return df.assign(readmit_30=(df["readmitted"] == "<30").astype(int))


def clean(df):
    report(df, "0. raw")
    df = report(drop_invalid_gender(df), "1. drop gender Unknown/Invalid")
    df = report(drop_expired_or_hospice(df), "2. drop expired / hospice")
    df = report(drop_columns(df), "3. drop weight, examide, citoglipton")
    df = report(group_rare_specialties(df), "4. group rare specialties into Other")
    df = report(fill_missing_category(df), "5. fill race/payer/specialty with Missing")
    df = report(add_diag_groups(df), "6. add diag_*_group")
    df = report(rename_not_tested(df), "7. None -> Not tested in lab tests")
    df = report(add_target(df), "8. add readmit_30")
    return df


def save_clean(df, path=CLEAN_PATH):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def load_clean(path=CLEAN_PATH):
    return pd.read_csv(path, keep_default_na=False, na_values=[""], low_memory=False)


if __name__ == "__main__":
    data = clean(load_raw())
    save_clean(data)
    print("saved to", CLEAN_PATH)