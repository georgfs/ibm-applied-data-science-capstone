# IBM Applied Data Science Capstone

**Winning Space Race with Data Science**  
Georg Farias Silva | 16 December 2026

This capstone investigates historical SpaceX Falcon 9 launches and predicts the first-stage landing outcome. It follows the IBM Skills Network Applied Data Science Capstone labs, with completed notebooks, original comments and saved outputs retained.

## Final report

- [Data Science Capstone Project Report (PDF)](reports/Data%20Science%20Capstone%20Project%20Report.pdf)
- [Editable PowerPoint report](reports/Data%20Science%20Capstone%20Project%20Report.pptx)

## Notebooks and application

| Stage | Artifact |
|---|---|
| Data collection with the SpaceX API | [01_data_collection_api.ipynb](01_data_collection_api.ipynb) |
| Wikipedia web scraping | [02_web_scraping.ipynb](02_web_scraping.ipynb) |
| Data wrangling | [03_data_wrangling.ipynb](03_data_wrangling.ipynb) |
| Exploratory data visualization | [04_eda_visualization.ipynb](04_eda_visualization.ipynb) |
| Exploratory SQL analysis | [05_eda_sql.ipynb](05_eda_sql.ipynb) |
| Interactive launch site maps | [06_folium_launch_sites.ipynb](06_folium_launch_sites.ipynb) |
| Machine learning prediction | [07_machine_learning_prediction.ipynb](07_machine_learning_prediction.ipynb) |
| Interactive dashboard | [spacex-dash-app.py](spacex-dash-app.py) |

## Data and evidence

| File | Role |
|---|---|
| dataset_part_2.csv | Cleaned launch data (90 rows), landing Class |
| dataset_part_3.csv | Locally engineered features (90 rows, 80 columns) |
| spacex_web_scraped.csv | Historical Wikipedia extraction (121 rows) |
| spacex_launch_dash.csv | Dashboard dataset (56 rows) |
| my_data1.db | SQLite lab database (101 launch records) |
| evidence/ | Saved EDA plots, model confusion matrices, Folium and Dash screenshots |

The course uses separate frozen snapshots for different labs. The machine learning notebook downloads the original course feature snapshot, which has 83 columns; the locally generated CSV has 80 because the boolean feature treatment differs. The report preserves the results and denominators of each separate exercise. Mission success is distinct from first-stage landing success.

## Run the work

The notebooks were completed in the IBM Skills Network lab environments. Use the corresponding Jupyter/JupyterLite environment; notebooks with `from js import fetch` require the Pyodide kernel, while the SQL lab uses SQLite and SQL magic. Some cells retrieve historical course assets or the SpaceX API. Rerunning requires network access and available dependencies. The saved outputs are included for review.

To avoid a direct Wikimedia page error, the web scraping notebook retrieves the historical revision using the MediaWiki API and parses the returned HTML with BeautifulSoup. The final proximity screenshot was captured after resetting the map and redrawing the Task 3 lines and distance markers; it uses the same distance calculation as the notebook. The saved input coordinates (latitude, longitude) are railway (28.561522, -80.654170), highway (28.40924, -80.63202), city (28.4058366, -80.6047732) and coastline (28.56367, -80.57163). The four EDA files with the _report suffix are readability re-renders using the same local dataset and variables; original notebook plot outputs are also included. To reproduce the presentation re-renders, install pandas, matplotlib and seaborn and run `python evidence/recreate_eda_plots.py`.

To run the dashboard locally, from this repository's root:

```bash
python -m pip install -r requirements-dash.txt
python spacex-dash-app.py
```

Open http://127.0.0.1:8050 and use the launch-site dropdown and payload range slider.

## Main findings

- The API cohort has 60 positive landing classes out of 90 launches (66.7%).
- In the Dash snapshot, KSC LC-39A contributes 10 of 24 successes and has a 76.9% site-specific success rate (10 of 13).
- All four tuned classifiers achieve 83.33% test accuracy (15 of 18); the decision tree has the highest mean 10-fold validation accuracy (87.68%).
- The decision-tree confusion matrix has 3 true negatives, 3 false positives, 0 false negatives and 12 true positives.
- The lab standardizes the features before splitting. For production work, fit preprocessing within cross-validation, use a chronological split, and validate against new launches. Small group sizes limit conclusions.

## Attribution

Course starter notebooks, historical datasets and presentation template: IBM Skills Network / IBM Applied Data Science Capstone. Completed lab work and evidence: Georg Farias Silva. The course assets retain their original notices and comments.
