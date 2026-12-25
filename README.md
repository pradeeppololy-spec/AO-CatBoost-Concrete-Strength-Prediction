# AO-CatBoost-Concrete-Strength-Prediction

Public research-data repository for group-aware prediction of compressive strength in PET–RHA concrete.

## Available files

- `data/processed/PET_RHA_specimen_level_dataset.csv`: 180 source-derived specimen measurements with mix design fields.
- `data/processed/PET_RHA_mix_design.csv`: ten mix formulations and constituent quantities.
- `data/dictionaries/DATA_DICTIONARY.md`: variable definitions and units.
- `results/tables/Model_Comparison.csv`: fixed CatBoost, five AO-seeded runs and ensemble metrics.
- `results/tables/Five_Seed_Metrics.csv`: metrics for each AO seed.
- `results/tables/Age_Stability.csv` and `Mix_Stability.csv`: stratified prediction errors and seed dispersion.
- `results/tables/SHAP_Importance.csv`: cross-fitted mean absolute SHAP values.
- `docs/METHODS_AND_PROVENANCE.md`: source mapping, modelling design and audit checks.

## Dataset and experimental design

The dataset contains 180 cube-strength measurements from ten formulations (M0–M9), six curing ages (3, 7, 14, 28, 56 and 90 days), and three specimens per mix–age combination. PET replaces cement; RHA replaces fine aggregate. Each cube is retained as a separate observation.

There are only ten independent mix formulations. The 180 measurements are clustered within those formulations and must not be described as 180 independent mix designs. The mix matrix is incomplete factorial: M0 is the only zero-PET/zero-RHA control. Replacement effects should be interpreted conditionally within the tested combinations.

## Reported model performance

| Model/run | MAE (MPa) | RMSE (MPa) | R² |
|---|---:|---:|---:|
| Fixed baseline CatBoost | 1.960 | 2.442 | 0.9646 |
| Five-seed AO–CatBoost ensemble | 1.970 | 2.492 | 0.9632 |

The five-seed ensemble did **not** outperform the fixed baseline on pooled outer-fold metrics. Do not claim a general optimisation advantage. Seed 44 had the best numerical result among the five runs, but selecting the best seed after examining all five is post hoc.

Cross-fitted mean absolute SHAP values ranked Age_Days (10.387), RHA_pct (2.726), and PET_pct (0.951). SHAP values are model attributions, not causal effects.

## Validation and limitations

The documented evaluation uses outer Leave-One-Mix-Out validation. AO hyperparameter selection is nested within each outer training partition. This is internal group-aware cross-validation, not external validation on new batches or laboratories.

The AO routine is a custom Aquila Optimizer-inspired variant; exact equivalence to the canonical AO implementation has not been established. The detailed mix table uses PET levels 0%, 5%, 7.5% and 10%; the source manuscript abstract reportedly gives a conflicting PET level list. This discrepancy must be checked against original laboratory records before submission.

The repository currently publishes the source-derived dataset and supporting summary tables. The full manuscript draft is intentionally excluded. Do not claim full computational reproducibility until the modelling code and environment have been reviewed and a clean rerun reproduces the published outputs.

## Citation

Cite the associated article after publication and this repository URL:

https://github.com/pradeeppololy-spec/AO-CatBoost-Concrete-Strength-Prediction
