# Energy Efficiency Model Estimation Project

Predict heating load (Y1) and cooling load (Y2).

## Dataset
768 observations, 8 input features, and 2 targets.
Source: https://archive.ics.uci.edu/dataset/242/energy+efficiency
Citation: Tsanas, A. & Xifara, A. (2012). Energy Efficiency [Dataset].
UCI Machine Learning Repository. https://doi.org/10.24432/C51307
Dataset license: Creative Commons Attribution 4.0 International.

## Setup
Use Python 3.11.
Create an environment: python -m venv .venv
Install packages: .venv/Scripts/python.exe -m pip install -r requirements.txt
Open the notebook in VS Code and select the .venv kernel.

## Files
- notebooks/01_EDA_Data_Preparation.ipynb: analysis and baseline.
- data/energy_efficiency.csv: original dataset.
- data/split_assignments.csv: shared row assignments.
- src/preprocessing.py: shared preprocessing.
- src/evaluation.py: shared scoring.
- EVALUATION_PROTOCOL.md: evaluation rules.
- TEAM_SUBMISSION.md: submission instructions.
- results/figures/: saved plots.
- results/baseline_validation.csv: validation baseline.
- results/model_results_template.csv: empty results template.

## Common experiment
Training: 460 rows. Validation: 154 rows. Test: 154 rows.
Seed: 42. Preserve CSV row order and use saved split assignments.
Exclude X2 because X2 = X3 + 2*X4.
Scale numerical inputs and one-hot encode X6 and X8.
Fit preprocessing inside each model Pipeline.
Report MAE, RMSE, and R2 separately for each target.
Select settings on validation data; reserve test data for final evaluation.

## Findings and limitations
No missing values, duplicate rows, or infinite values were detected.
Removing X2 resolves the exact geometric dependency.
Substantial multicollinearity remains.
The random split evaluates configurations of represented building shapes,
rather than entirely unseen shapes.

## Status
EDA, preprocessing, shared splits, scoring, and validation baseline are ready.
Team model training and final comparison are pending.
