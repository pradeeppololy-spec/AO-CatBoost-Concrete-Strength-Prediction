# Data dictionary

Each row in PET_RHA_specimen_level_dataset.csv is one tested concrete cube (180 rows: 10 mixes × 6 curing ages × 3 specimens).

| Field | Meaning | Unit / values |
|---|---|---|
| Observation_ID | Unique specimen key | Mix_ID + age + specimen |
| Mix_ID | Experimental mix grouping key | M0–M9 |
| Age_Days | Curing age | days: 3, 7, 14, 28, 56, 90 |
| Specimen | Specimen replicate | 1, 2, 3 |
| Compressive_Strength_MPa | Measured cube strength | MPa |
| PET_pct | PET replacement of cement | % |
| RHA_pct | RHA replacement of fine aggregate | % |
| Cement_kg_m3 | Cement content | kg/m³ |
| PET_kg_m3 | PET content | kg/m³ |
| Fine_Agg_kg_m3 | Fine aggregate content | kg/m³ |
| RHA_kg_m3 | RHA content | kg/m³ |
| Coarse_Agg_kg_m3 | Coarse aggregate content | kg/m³ |
| Water_kg_m3 | Water content | kg/m³ |
| SP_kg_m3 | Superplasticizer content | kg/m³ |

PET replaces cement; RHA replaces fine aggregate. The mix design is incomplete factorial: M0 is the only zero-PET/zero-RHA control.
