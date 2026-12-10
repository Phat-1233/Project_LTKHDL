# LLM Usage

Each significant use of an LLM tool, as required by the project rules (section 6).

## Nguyễn Thành Phát (24127483) – preprocessing, Q3, Q4

Tool: Claude (Anthropic), chat.

| What I asked | How I used or changed the answer |
| --- | --- |
| Explain the project requirements, the dataset and the exploration notebook (hidden missing values, IQR, chi-square, p-value, Cramér's V, confounders). | Used as a tutor to understand the data before starting my part. |
| Write `src/preprocess.py` following the cleaning plan in notebook 01. | Claude drafted the functions. I ran them, checked the row count after each step (101,766 → 99,340) and the missing values left. |
| Propose a design for Q4 (readmission spiral) and Q3 (young adults). | Claude suggested the within-patient comparison, the cluster bootstrap by patient, direct standardisation and the robustness checks. I chose the Q3 question from its suggestions after the first Q3 idea (medication change) was dropped. |
| Code and English text for `04_q3_young_patients.ipynb` and `05_q4_spiral.ipynb`. | Claude drafted the code and the markdown section by section. I ran every cell, checked the outputs, asked it to explain each step until I could explain it myself, and asked for fixes when something was wrong (confusing table labels, a legend covering a bar). |
| Git help: branches, fixing commits, merging the branches into `main`. | Followed the commands; Claude did the final merge and the README update for Q3 and Q4. |

## Lương Gia Bảo – exploration, Q1, Q2

<!-- Bảo: add your entries here (tool, what you asked, how you used or changed the answer). -->
