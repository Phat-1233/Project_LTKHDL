# LLM Usage

Each significant use of an LLM tool, as required by the project rules (section 6).

## Nguyễn Thành Phát (24127483) – preprocessing, Q3, Q4

Tool: Claude (Anthropic), chat.

| What I asked                                                                                                                                            | How I used or changed the answer                                                                                                                                                                                                                                   |
| ------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Explain the project requirements, the dataset and the exploration notebook (hidden missing values, IQR, chi-square, p-value, Cramér's V, confounders). | Used as a tutor to understand the data before starting my part.                                                                                                                                                                                                    |
| Write `src/preprocess.py` following the cleaning plan in notebook 01.                                                                                 | Claude drafted the functions. I ran them, checked the row count after each step (101,766 → 99,340) and the missing values left.                                                                                                                                   |
| Propose a design for Q4 (readmission spiral) and Q3 (young adults).                                                                                     | Claude suggested the within-patient comparison, the cluster bootstrap by patient, direct standardisation and the robustness checks. I chose the Q3 question from its suggestions after the first Q3 idea (medication change) was dropped.                          |
| Code and English text for `04_q3_young_patients.ipynb` and `05_q4_spiral.ipynb`.                                                                    | Claude drafted the code and the markdown section by section. I ran every cell, checked the outputs, asked it to explain each step until I could explain it myself, and asked for fixes when something was wrong (confusing table labels, a legend covering a bar). |
| Git help: branches, fixing commits, merging the branches into `main`.                                                                                 | Followed the commands; Claude did the final merge and the README update for Q3 and Q4.                                                                                                                                                                             |

## Lương Gia Bảo – exploration, Q1, Q2

Tool: Claude (Anthropic), chat.

| What I Asked                                                                                                                      | How I Used or Changed the Answer                                                                    |
| :-------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------- |
| Read the dataset to check whether this dataset is error or not.                                                                   | To make sure that the dataset is downloaded properly and can be used without any problem.           |
| Ask whether the `None` value in the dataset is a real missing value or not                                                      | AI check the description in the original source and states that it has another meaning.             |
| Check my notebook for data exploration and propose suggestion.                                                                    | Point out some errors in my implementation, and suggest grouping the diagnosis columns into groups. |
| Suggest some possible questions that can cover the project requirement                                                            | Pick out one question for the notebook 02 from its suggestion                                       |
| Ask some function syntax, handling logic and debug and some new concepts for me like **Cramer's V** or **chi-square** | Learn new concepts and apply in the project                                                         |
| Recheck the whole project and logical error                                                                                       | Go over the repo one last time before submitting.                                                   |
| Ask AI to make the slides based on my template and my script and the time boundary                                                | Correct some wrong figures and some minor details in its design                                     |
