# Methods and provenance notes

## Source provenance
Specimen strengths were transcribed from MAIN DATA.docx, Tables 3–8, corresponding to 3, 7, 14, 28, 56 and 90 days. Mix proportions were transcribed from the source mix-design table. The 180 specimen-level strength values were checked against the Actual_CS_MPa values in the corrected analysis workbook in row order and matched exactly.

## Model input and target
Predictors: Age_Days, PET_pct, RHA_pct. Target: Compressive_Strength_MPa (MPa). Mix_ID is used only as the group label for validation. Specimen number is an identifier/replicate index and is not a predictor.

## Validation
Outer Leave-One-Mix-Out validation holds out all 18 observations from one formulation. For AO tuning, an inner Leave-One-Mix-Out loop is run within the nine outer-training formulations. This avoids using the held-out outer mix for hyperparameter selection.

## Optimizer qualification
The uploaded code implements a custom Aquila Optimizer-inspired search. It should not be described as an exact reproduction of the canonical AO implementation without equation-by-equation verification.

## Metric interpretation
The fixed baseline CatBoost pooled outer-fold metrics are MAE 1.960 MPa, RMSE 2.442 MPa and R² 0.9646. The five-seed ensemble metrics are MAE 1.970 MPa, RMSE 2.492 MPa and R² 0.9632. Thus, the ensemble did not improve pooled performance over the fixed baseline.

## Audit checks
- 180 specimen records; 10 unique mix IDs; six curing ages.
- Three specimens per mix-age combination.
- 180 unique Observation_ID values; no missing values or duplicate keys.
- All 180 source strengths match the corrected workbook actual-strength column.
