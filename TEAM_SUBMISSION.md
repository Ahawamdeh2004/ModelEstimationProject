# Team model submission

Follow EVALUATION_PROTOCOL.md.

1. Load the shared data without changing row order.
2. Use data/split_assignments.csv for train/validation/test rows.
3. Use make_preprocessor from src.preprocessing inside your model Pipeline.
4. Fit on training data and choose settings using validation RMSE.
5. Score using evaluate_predictions from src.evaluation.
6. Freeze settings before final testing.
7. Refit a fresh pipeline on training plus validation for final test scoring.

Fit separate target models if your estimator cannot predict both targets.
Two-target predictions must use column order Y1, Y2.
Use random_state=42 wherever supported.

Copy results/model_results_template.csv and fill it with actual results.
Save your copy under results/submissions/ with a unique model filename.
Include your training script or notebook.

Metadata:
- parameters: estimator settings, preferably JSON.
- seed: 42.
- training_scope: train for validation; train_validation for final test.
- feature_set: common_v1, or a documented alternative.
- protocol: random_60_20_20_seed42_v1.

Keep validation and test comparisons separate.
Compare the same target, split, protocol, and feature set.
Do not enter invented scores.
Final comparison is pending until team results are available.
