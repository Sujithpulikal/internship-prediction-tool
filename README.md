# Internship Prediction Tool

A Flask web app with three prediction forms backed by trained scikit-learn models.

| Form | Route | Prediction |
| --- | --- | --- |
| Lead conversion | `/lead` | Whether a prospective student will convert based on their profile and interactions. |
| Internship attrition | `/attrition` | Whether an intern will complete the program. |
| Internship placement | `/placement` | Whether an intern will be placed based on performance, skills, and other internship details. |

## Run locally

From the repository root, create a virtual environment and install the dependencies. Use Python 3.10–3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install Flask "numpy<2" "scikit-learn==1.5.1"
python app.py
```

On Windows PowerShell, use `python -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`.

Open <http://127.0.0.1:5000>, choose a prediction form, and submit it to see the result. Start the app from the repository root so it can find the bundled `.pkl` files. The scikit-learn pin matches the version recorded in those files.

The placement result page currently uses lead-conversion wording. It displays the output of the placement model.

## Models and training notebooks

The web app loads the bundled models and categorical encoders at startup. The training CSVs are needed only to rerun the notebooks and are not included in this repository. To rerun a notebook, make its CSV available in the notebook's working directory.

| Notebook | Training CSV | Bundled model and encoders |
| --- | --- | --- |
| [Lead conversion](models/lead_conversion.ipynb) | `lead_conversion_dataset.csv` | `model1.pkl`, `encoder.pkl` |
| [Internship attrition](models/intern_attrition.ipynb) | `intern_attrition_dataset.csv` | `attrition.pkl`, `encoderatt.pkl` |
| [Internship placement](models/Model_building_final.ipynb) | `intern_placement_dataset.csv` | `model2.pkl`, `label_encoders1.pkl` |
