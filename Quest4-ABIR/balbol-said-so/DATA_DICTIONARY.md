# Data Dictionary

The label column `approved` appears in `train.csv` only. Values were recorded by
the human reviewers who decided each case. **Heads up:** this is exported from
several legacy municipal systems, so the same quantity may appear in different
formats across rows (units, casing, date styles, thousands separators, and so on).
Normalizing is part of the job.

| Column | Description |
|---|---|
| `application_id` | Row identifier for this export. |
| `area_sqft` | Floor area of the proposed premises. Some rows carry units or separators. |
| `zoning_code` | Parcel zoning designation (residential R-tiers, commercial C-tiers, industrial I-tiers). Written a few different ways. |
| `neighborhood` | Boston neighborhood of the parcel. Casing and abbreviations vary. |
| `business_type` | Proposed business category (restaurant, retail, office, …). |
| `prior_violations` | Count of prior code violations on record for the applicant/parcel. |
| `completeness_score` | Intake clerk's 0–100 score for how complete the application packet was. |
| `reviewer_workload` | Number of active cases on the assigned reviewer's desk that week. |
| `num_employees` | Declared number of employees. |
| `parking_spaces` | Off-street parking spaces provided. |
| `floors` | Number of floors in the proposed premises. |
| `has_liquor_license` | Whether the applicant holds a liquor license. Booleans appear in several encodings. |
| `lot_frontage_ft` | Lot frontage. Recorded in feet on some rows, inches on others. |
| `application_fee` | Fee paid at filing. Dollar formats vary. |
| `submitted_date` | Date the application was filed. Multiple date formats appear. |
| `prior_permits` | Count of prior permits successfully obtained by the applicant. |
| `sprinkler_system` | Whether the premises has a sprinkler system. |
| `historic_district` | Whether the parcel sits in a designated historic district. |
| `reviewer_id` | Identifier of the assigned reviewer. |
| `intake_channel` | How the application arrived (online, mail, in person, kiosk). |
| `inspector_score` | A score logged by the intake inspector. |
| `submission_time_ms` | Millisecond-of-day timestamp of the electronic filing. |
| `fee_per_sqft` | `application_fee` divided by `area_sqft`. |
| `building_volume_est` | `area_sqft` times `floors`. |
| `approved` | **(train only)** 1 if the application was approved, 0 if denied. |
