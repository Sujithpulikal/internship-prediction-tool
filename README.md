# Internship Prediction Tool

A Flask web app that helps education and internship teams prioritize outreach, identify interns who may need support, and plan placement preparation.

## App preview

![Internship Prediction Tool homepage with links to the placement, lead conversion, and attrition forms](docs/images/home.png)

## When to use each form

| Form | Route | Inputs | How the prediction helps |
| --- | --- | --- | --- |
| Lead conversion | `/lead` | Course interest, lead source, website activity, and recent interactions | Estimates whether a prospective student will convert so staff can prioritize follow-ups. |
| Internship attrition | `/attrition` | Attendance, performance, engagement, mentorship, and job satisfaction | Estimates whether an intern will complete the program so coordinators can identify who may benefit from a check-in. |
| Internship placement | `/placement` | Internship performance, completed projects, technical and soft skills, and recommendation score | Estimates whether an intern will be placed so mentors can focus placement preparation and coaching. |

Use the predictions as one input alongside staff judgment.

## How it works

1. Choose a form from the homepage, enter the requested details, and submit it.
2. Flask validates the submission and uses the saved encoders to convert choices such as department or course into the values the model expects.
3. The corresponding trained scikit-learn classifier returns a prediction. The result page shows the predicted outcome and a summary of the submitted details.

## Run locally

From the repository root, create a virtual environment and install the dependencies. Use Python 3.10–3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install Flask "numpy<2" "scikit-learn==1.5.1"
python app.py
```

On Windows PowerShell, use `python -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`.

Open <http://127.0.0.1:5000> to use the app. The scikit-learn pin matches the version recorded in the bundled model files.

## Models and training notebooks

The web app loads the bundled models and categorical encoders at startup. The training CSVs are needed only to rerun the notebooks and are not included in this repository. To rerun a notebook, make its CSV available in the notebook's working directory.

| Notebook | Training CSV | Bundled model and encoders |
| --- | --- | --- |
| [Lead conversion](models/lead_conversion.ipynb) | `lead_conversion_dataset.csv` | `model1.pkl`, `encoder.pkl` |
| [Internship attrition](models/intern_attrition.ipynb) | `intern_attrition_dataset.csv` | `attrition.pkl`, `encoderatt.pkl` |
| [Internship placement](models/Model_building_final.ipynb) | `intern_placement_dataset.csv` | `model2.pkl`, `label_encoders1.pkl` |
