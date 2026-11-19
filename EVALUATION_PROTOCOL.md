# Common model evaluation procedure

1. Use data/energy_efficiency.csv without changing row order.
2. Use data/split_assignments.csv for all train/validation/test assignments.
3. Targets are Y1 (heating) and Y2 (cooling); neither is an input.
4. Use src.preprocessing.make_preprocessor inside a model Pipeline.
   It excludes redundant X2, scales numerical inputs, and encodes categories.
5. Fit models and preprocessing on training rows only during development.
6. Choose hyperparameters using validation RMSE, separately for each target.
   Document candidate settings. Report MAE and R2 alongside RMSE.
   For joint-target models, predeclare the arithmetic mean of the two
   validation RMSE values as the selection criterion.
7. Do not select settings or features using test results.
8. After settings are frozen, create a fresh pipeline and refit on combined
   training and validation rows. Refit preprocessing on those rows as well.
9. Evaluate each finalized model on the same test rows using
   src.evaluation.evaluate_predictions. Report each target separately.
10. Keep validation and final test result tables separate. Record the model
    settings, seed, feature set, and training-data scope with each submission.
11. If cross-validation is added for tuning, use identical training folds
    across models and fit preprocessing inside each fold's Pipeline.

Scope: the random split measures new configurations of represented building
shapes. Performance on entirely unseen shapes requires a separate grouped
evaluation.

Final model comparison remains pending until team model results are available.
