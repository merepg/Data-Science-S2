# SpaceX Capstone Results Summary
## Data Wrangling
- Launch records in dataset_part_1: 90
- Overall success rate after labeling: 0.667
- Launch counts by site: {'CCAFS SLC 40': 55, 'KSC LC 39A': 22, 'VAFB SLC 4E': 13}
- Landing outcomes treated as unsuccessful: ['False ASDS', 'False Ocean', 'False RTLS', 'None ASDS', 'None None']

## EDA
- Highest success-rate launch site in dataset_part_2: KSC LC 39A (0.773)
- Orbits with perfect observed success rate: ['ES-L1', 'GEO', 'HEO', 'SSO']
- Yearly success trend starts at 0.000 in 2010 and reaches 0.842 in 2020.
- One-hot feature matrix shape: (90, 80)

## SQL
- Total NASA CRS payload mass: 48213
- F9 v1.1 average payload mass: 2928.4
- First successful ground-pad landing: 2015-12-22

## Folium
- KSC LC-39A selected coastline distance: 7.43 km
- Interactive map saved as spacex_launch_site_map.html

## Dash Dataset
- Site with largest number of successful launches: KSC LC-39A (10 successes)
- Site with highest success rate: KSC LC-39A (0.769)
- Booster category with highest success rate: B5 (1.000)

## Machine Learning
- Logistic Regression: CV accuracy 0.846, test accuracy 0.833, best params {'C': 0.01, 'penalty': 'l2', 'solver': 'lbfgs'}
- SVM: CV accuracy 0.848, test accuracy 0.833, best params {'C': np.float64(1.0), 'gamma': np.float64(0.03162277660168379), 'kernel': 'sigmoid'}
- Decision Tree: CV accuracy 0.877, test accuracy 0.833, best params {'criterion': 'gini', 'max_depth': 8, 'max_features': 'sqrt', 'min_samples_leaf': 2, 'min_samples_split': 10, 'splitter': 'best'}
- KNN: CV accuracy 0.848, test accuracy 0.833, best params {'algorithm': 'auto', 'n_neighbors': 10, 'p': 1}
- Best test performer: Logistic Regression (0.833)
