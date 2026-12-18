BU7154 Group 15 | Foundations of Business Analytics
What drives Airbnb review activity in Edinburgh and Istanbul?

Run on GitHub
-------------
The notebook viewer is read-only. With GitHub Actions enabled, open Actions >
BU7154 Group 15 analysis > Run workflow on the default branch. Leave the
optional full-text setting off for the main analysis. When the run completes,
download BU7154-Group-15-results for the executed notebooks, figures and
aggregate model tables. Starting a workflow requires repository write access.

Run locally
-----------
From a fresh Python 3.12 environment in the project directory:

    python -m pip install -r requirements.txt
    python run.py

The runner starts separate Jupyter kernels. For interactive use, select a
kernel with the same packages, open the files from the repository root and
run all cells in this order:

1. Airbnb_Project_Guided_Edinburgh.ipynb
2. Airbnb_Project_Guided_Istanbul.ipynb

The last Istanbul cells use Edinburgh's H4 amenity results, theme definitions,
listing-level data and model data. Keep the two data directories together.
To repeat only the second notebook after Edinburgh, run python run.py --city Istanbul.

Sources and scope
-----------------
Adapted from Group 15's 16 December 2026 analysis notebooks. No Colab mount,
Google Drive access or private files are required. The first run needs internet
access for the NLTK VADER lexicon and the detailed listings and reviews from
Inside Airbnb (https://insideairbnb.com/get-the-data/):

    Edinburgh   19 September 2026    6,342 listings    714,112 reviews
    Istanbul    25 September 2026   27,232 listings    624,804 reviews

The project's original download date was 28 October 2026. snapshots.py records
the exact URLs and SHA-256 digests. If a URL expires, place the identical
listings.csv.gz and reviews.csv.gz files in data/Edinburgh or data/Istanbul.
Do not substitute a different snapshot or the uncompressed summary tables.

The standard run cleans and aggregates all reviews, preserves zero-review
listings, builds features, fits models A/B/C, and covers H1-H6. It includes
description scoring and readability. For the slower exploratory guest language
and English-only sentiment analysis run:

    python run.py --full-text

No guest text is translated. Guest language and sentiment are not used as
predictors in the regression models. The H5 linear comparator accompanies the
grouped and quadratic specifications. Reviews are an imperfect proxy for
booking activity; fitted associations should not be interpreted as causal.

Generated files
---------------
outputs/ holds executed notebooks. data/<city>/ holds downloaded inputs,
intermediate data, model tables and figures. Both directories are excluded
from source control. Do not upload raw reviews, listing data or personal
submission documents. The group report and presentation are separate artefacts.

Selected outputs | Standard run, 17 December 2026
-------------------------------------------------
                                                Edinburgh     Istanbul
H1  Superhost IRR, Model A                          1.850        2.171
H2  Log nightly price IRR per city SD, Model C      0.676        0.840
H3  Superhost x log price interaction IRR           0.899        0.679
H4  AIC, total amenities                        67285.50    177936.05
H4  AIC, eight amenity themes                    67006.88    176224.68
H5  Portfolio of 5-9 vs one listing, Model A IRR    0.648        2.433
H5  Squared portfolio term, p-value                 0.389       <0.001

H6: In pooled Model C, 10 of 13 city interactions had p < 0.05.
Compare AIC within each city on the same observations. An incidence rate
ratio (IRR) compares expected review counts, holding other predictors fixed.
