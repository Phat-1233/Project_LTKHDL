# Readmission of Diabetic Patients in 130 US Hospitals

Final project for **CSC17104 – Programming for Data Science** (HCMUS, 2026).

We study 30-day hospital readmission of diabetic patients, using about 100,000 hospital encounters from 130 US hospitals (1999–2008). The project covers data collection, exploration, preprocessing, three non-ML analysis questions and one machine-learning question.

## 1. Team members

| Name                 | Student ID | Questions |
| -------------------- | ---------- | --------- |
| Lương Gia Bảo     | 24127330   | Q1, Q2    |
| Nguyễn Thành Phát | 24127483   | Q3, Q4    |

## 2. Task breakdown

| Task                                                                             | Notebook / File                               | Owner                |
| -------------------------------------------------------------------------------- | --------------------------------------------- | -------------------- |
| Data collection and exploration                                                  | `notebooks/01_collection_exploration.ipynb` | Lương Gia Bảo     |
| Data preprocessing                                                              | `src/preprocess.py`, `src/data_utils.py`  | Nguyễn Thành Phát |
| Q1 – Discharge destination and 30-day readmission                               | `notebooks/02_q1_discharge.ipynb`           | Lương Gia Bảo     |
| Q2 – Predicting 30-day readmission with a limited number of calls (ML question) | `notebooks/03_q2_readmission_model.ipynb`   | Lương Gia Bảo     |
| Q3 – Why do young adults (20–39) have a high 30-day readmission rate?           | `notebooks/04_q3_young_patients.ipynb`      | Nguyễn Thành Phát |
| Q4 – Is there a readmission "spiral"?                                           | `notebooks/05_q4_spiral.ipynb`              | Nguyễn Thành Phát |

## 3. Dataset

- **Name:** Diabetes 130-US Hospitals for Years 1999–2008.
- **Source:** UCI Machine Learning Repository, https://archive.ics.uci.edu/dataset/296 (DOI: https://doi.org/10.24432/C5230J). The records come from the Health Facts database (Cerner Corporation) and were extracted by Strack et al.
- **Paper:** B. Strack, J. P. DeShazo, C. Gennings, J. L. Olmo, S. Ventura, K. J. Cios, J. N. Clore. *Impact of HbA1c Measurement on Hospital Readmission Rates: Analysis of 70,000 Clinical Database Patient Records.* BioMed Research International, 2014. https://doi.org/10.1155/2014/781670
- **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/legalcode). Sharing and adaptation are allowed with appropriate credit.
- **Files:**
  - `diabetic_data.csv`: 101,766 rows × 50 columns. **One row is one hospital encounter**, not one patient (71,518 patients; many come back more than once).
  - `IDS_mapping.csv`: names of the codes in `admission_type_id`, `discharge_disposition_id` and `admission_source_id`.
- **Main columns:** demographics (race, gender, age group), admission information (type, source, discharge destination, length of stay), number of lab tests, procedures, medications and diagnoses, visits in the previous year (outpatient, emergency, inpatient), three ICD-9 diagnosis codes, two lab results (HbA1c, glucose), 23 diabetes medications, and the target `readmitted` (`<30`, `>30`, `NO`).
- **Target used in this project:** `readmit_30` = 1 if the patient was readmitted **within 30 days** (`readmitted == "<30"`), about 11% of encounters.
- **Known limitations:** no dates (only `encounter_id` as an approximate time order), missing values coded as `?` (`weight` is 97% missing), and readmissions to hospitals outside the 130 hospitals are not recorded.

### Related public work

- Original study and code by the dataset authors' group (KDIS lab): https://github.com/kdis-lab/Early_readmission_diabetic_patients
- Predicting Diabetes Patient Readmission: https://github.com/swengzju/Predicting-Diabetes-Patient-Readmission
- Deep learning for diabetes readmission: https://github.com/andrewwlong/diabetes_readmission_deep
- UC Berkeley iSchool student project, *What are predictors of medication change and hospital readmission in diabetic patients?*: https://www.ischool.berkeley.edu/projects/2017/what-are-predictors-medication-change-and-hospital-readmission-diabetic-patients

## 4. Questions

| No. | Question                                                                                                                                                                                       | Type             |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- |
| Q1  | Does where patients go after discharge (home, home health, nursing facility, rehab, another hospital) change their risk of coming back within 30 days, even for patients who are equally sick? | Analysis         |
| Q2  | If the hospital can only call 10% of the patients at discharge, how many 30-day readmissions can a model catch (recall@top10%), and which factors drive the risk?                              | Machine learning |
| Q3  | Why do young adults (20–39) have a higher 30-day readmission rate than middle-aged patients (40–59), and is it explained by their reason for admission?                                        | Analysis         |
| Q4  | Is there a readmission "spiral": does each new encounter of the same patient carry a higher 30-day readmission risk than the previous one, beyond the fact that frequent patients are sicker?  | Analysis         |

## 5. Key findings

**Data**

- About 11% of encounters are readmitted within 30 days, so the target is imbalanced and accuracy is not a useful metric.
- Previous hospital use is the strongest single signal: the 30-day readmission rate rises from about 9% with no inpatient stay in the previous year to over 35% with five or more.

**Q1 – Discharge destination.** Every destination has a higher 30-day readmission rate than going home (9.3%): home health 12.7%, nursing facility 14.7%, another hospital 17.4%, rehab 27.7%. Patients sent to facilities are sicker and older, but this explains only part of the gap. After adjusting for severity, prior use, age and primary diagnosis, the odds ratios against Home are 1.23 (home health), 1.50 (nursing facility), 1.95 (another hospital) and **3.84 (rehab, 95% CI 3.44–4.29)**. The result holds with first encounters only and with other definitions of severity.

**Q2 – Who to call.** Calling the 10% of patients with the highest risk predicted by a gradient-boosting model reaches **26.3% of the 30-day readmissions** (95% CI 24.6–28.0%), 2.6 times more than random calls (10.3%). A simple rule (most hospital stays in the previous year) already reaches 21.7%. The model adds most for first-time patients (26.0% vs 18.1%). The discharge destination and the number of stays in the previous year drive the ranking; diabetes-specific measures add almost nothing. About three in four readmissions are still missed, because in the recorded data they look like patients who are not readmitted.

**Q3 – Young adults.** The readmission rate by age is U-shaped: patients aged 20–29 have the highest rate of any age band (14.3%), and the 20–39 group is above the 40–59 group (12.2% vs 10.1%, +2.1 points, 95% CI 0.6–3.7). Young adults are admitted for diabetes much more often (29.2% vs 10.8% of encounters), mostly for diabetic ketoacidosis (DKA). This mix explains about half of the gap: with the diagnosis mix of the 40–59 group, the 20–39 rate would be 11.1%. The clearest difference is for DKA admissions (17.3% vs 10.4%, +6.9 points, 95% CI 1.1–12.8), and it is still there at the first encounter (8.0% vs 4.4%). The overall gap disappears when only first encounters are counted (−0.1 points): it comes from a small group of young patients who come back many times.

**Q4 – Readmission spiral.** The raw 30-day readmission rate rises with the encounter number: 9.0% at the first encounter, 14.2% at the second, 17.4% at the third and 27.1% from the fifth on. Most of this rise is not a spiral. The last encounter of a patient is rarely followed by a readmission (5.0% vs 26.7% for other encounters), and patients with many encounters are sicker from the start. Following the same 2,890 patients with at least four encounters over their first three, the rate goes 25.6% → 28.8% → 28.3%: a small step after the first encounter (+3.2 points, 95% CI 1.0–5.3) and no further increase (−0.6 points, 95% CI −2.8 to 1.7). The result is the same without patients who have more than ten encounters.

## 6. Repository structure

```
.
├── data/
│   ├── raw/                  # diabetic_data.csv, IDS_mapping.csv (not tracked, see 7.2)
│   └── processed/            # diabetic_clean.csv, created by src/preprocess.py (not tracked)
├── notebooks/
│   ├── 01_collection_exploration.ipynb
│   ├── 02_q1_discharge.ipynb
│   ├── 03_q2_readmission_model.ipynb
│   ├── 04_q3_young_patients.ipynb
│   └── 05_q4_spiral.ipynb
├── src/
│   ├── data_utils.py         # loading, summary tables, ICD-9 grouping
│   └── preprocess.py         # shared cleaning steps -> data/processed/diabetic_clean.csv
├── slides.pdf                # presentation slides
├── environment.yml
├── LLM_USAGE.md
└── README.md
```

## 7. How to run

### 7.1 Create the environment

```bash
conda env create -f environment.yml
conda activate min_ds-env
```

### 7.2 Download the data

1. Download the dataset from https://archive.ics.uci.edu/dataset/296.
2. Unzip it and copy `diabetic_data.csv` and `IDS_mapping.csv` into `data/raw/`.

### 7.3 Build the clean data

From the project root:

```bash
python -m src.preprocess
```

This creates `data/processed/diabetic_clean.csv` (99,340 encounters after removing invalid gender and expired / hospice encounters).

### 7.4 Run the notebooks in order

Open each notebook from the `notebooks/` folder and run all cells:

1. `01_collection_exploration.ipynb`
2. `02_q1_discharge.ipynb`
3. `03_q2_readmission_model.ipynb`
4. `04_q3_young_patients.ipynb`
5. `05_q4_spiral.ipynb`

All random steps use a fixed seed (42 in Q1–Q2, 0 for the bootstraps in Q3–Q4), so the results are reproducible with the same package versions.

## 8. Use of LLMs

LLM assistance is logged in `LLM_USAGE.md`.

## 9. Limitations and future work

**Limitations**

- **Observational data:** every result is an association, not a cause.
- **Scope:** US hospitals in 1999–2008 only; readmissions to hospitals outside the 130 are not recorded.
- **No dates:** `encounter_id` is used as the time order (checked indirectly in Q2 and Q4).
- **Coarse measures:** `number_diagnoses` is capped at 9, and the type of diabetes is not recorded (Q3).
- **Methods:** the within-patient comparison of Q4 uses only the 2,890 patients with at least four encounters; the Q2 model still misses about three in four readmissions.

**Future work**

- Data with real dates, to measure the time between encounters directly.
- The type of diabetes and social or follow-up information (medication access, outpatient visits), to explain the young-adult DKA readmissions (Q3) and the readmissions the model misses (Q2).
- A method closer to a causal comparison (e.g. matching patients sent home with patients sent to rehab) for Q1, and a check on more recent data.

## 10. Individual reflection

### Lương Gia Bảo

<!-- Difficulties you faced and how you overcame them, what you learned, and how you used LLM tools. -->

### Nguyễn Thành Phát

<!-- Difficulties you faced and how you overcame them, what you learned, and how you used LLM tools. -->
