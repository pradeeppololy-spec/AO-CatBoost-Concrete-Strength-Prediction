# AO-CatBoost-Concrete-Strength-Prediction

Research repository for group-aware prediction of compressive strength in PET–RHA concrete.

## Study scope

- 10 concrete mix formulations (M0–M9).
- 180 cube-strength observations: 6 curing ages (3, 7, 14, 28, 56 and 90 days), with 3 specimens per mix–age combination.
- Predictors: curing age, PET replacement percentage and RHA replacement percentage.
- Group-aware evaluation: nested Leave-One-Mix-Out cross-validation.
- Learner: CatBoost regression.
- Hyperparameter search: custom Aquila Optimizer-inspired variant.
- Interpretation: cross-fitted SHAP.

## Important interpretation limits

The 180 specimen measurements are clustered within only 10 independent mix formulations. They must not be described as 180 independent mix designs. No external laboratory validation is available.

The fixed CatBoost baseline achieved pooled outer-fold MAE = 1.960 MPa, RMSE = 2.442 MPa and R² = 0.9646. The five-seed AO–CatBoost ensemble achieved MAE = 1.970 MPa, RMSE = 2.492 MPa and R² = 0.9632; it did not outperform the fixed baseline.

The optimizer is a custom AO-inspired implementation. Exact equivalence to the canonical Aquila Optimizer implementation has not been established.

## Planned repository contents

- data/: processed specimen-level dataset and data dictionary.
- src/: modelling and analysis source code.
- notebooks/: computational notebook(s).
- results/: prediction outputs, metric tables and figures.
- docs/: workflow and reproducibility notes.

Files will be added after review for public release. The full manuscript draft is intentionally not included in this public repository.

## Reproducibility

The reported results should be treated as the results documented in the accompanying research files. Reproduction requires the exact dataset, source code, package versions, random seeds and execution environment. Do not infer that the repository is fully reproducible until the workflow has been rerun from a clean environment.

## Citation

If this repository is used, cite the associated research article after publication and include the repository URL:

https://github.com/pradeeppololy-spec/AO-CatBoost-Concrete-Strength-Prediction
