# Supporting results summary

## Pooled outer-fold comparison

| Model/run | MAE (MPa) | RMSE (MPa) | R² |
|---|---:|---:|---:|
| Fixed baseline CatBoost | 1.960 | 2.442 | 0.9646 |
| AO seed 11 | 2.121 | 2.620 | 0.9593 |
| AO seed 22 | 2.107 | 2.687 | 0.9572 |
| AO seed 33 | 1.947 | 2.467 | 0.9639 |
| AO seed 44 | 1.874 | 2.366 | 0.9668 |
| AO seed 55 | 2.008 | 2.471 | 0.9638 |
| Five-seed ensemble | 1.970 | 2.492 | 0.9632 |

The ensemble is not superior to the fixed baseline on pooled MAE, RMSE or R². Seed 44 is the strongest individual run numerically, but post hoc selection of the best of five seeds should not be presented as unbiased evidence of optimizer superiority.

## Age-wise ensemble error

| Age (days) | n | MAE (MPa) | RMSE (MPa) |
|---:|---:|---:|---:|
| 3 | 30 | 1.491 | 1.938 |
| 7 | 30 | 1.610 | 1.986 |
| 14 | 30 | 1.584 | 1.799 |
| 28 | 30 | 2.004 | 2.457 |
| 56 | 30 | 2.430 | 2.967 |
| 90 | 30 | 2.697 | 3.389 |

Error increases at later curing ages in this dataset. This is descriptive and does not establish a causal mechanism.

## Mix-wise error

See `tables/Mix_Stability.csv`. Performance varies across the ten held-out formulations; the predictor should be described as dataset-specific pending broader external validation.

## SHAP attribution

| Predictor | Mean absolute SHAP |
|---|---:|
| Age_Days | 10.387 |
| RHA_pct | 2.726 |
| PET_pct | 0.951 |

These are model attributions and must not be interpreted as causal effects.

## Statistical caution

The specimen-level and mix-level bias tests are exploratory. Repeated specimens within a mix are dependent, and outer-fold training sets overlap. Their p-values should not be treated as independent confirmatory evidence.
