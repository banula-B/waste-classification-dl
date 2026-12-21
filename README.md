# Automated Waste Classification Using Deep Learning

This project compares a custom convolutional neural network (CNN) with a
MobileNetV2 transfer-learning model for classifying waste images. Both models
must use the same train, validation, and test splits so their results are
comparable.

## Team responsibilities

| Member | Workstream | Main deliverables | Branch |
| --- | --- | --- | --- |
| 1 | Dataset and preprocessing | `notebooks/01_data_exploration.ipynb`, `src/data_pipeline.py`, dataset/split documentation and EDA charts | `feature/data-preprocessing` |
| 2 | Custom CNN | `notebooks/02_custom_cnn.ipynb`, `src/custom_cnn.py`, saved model and training charts | `feature/custom-cnn` |
| 3 | Transfer learning | `notebooks/03_transfer_learning.ipynb`, `src/transfer_learning.py`, saved model and training charts | `feature/transfer-learning` |
| 4 | Evaluation and application | `notebooks/04_model_evaluation.ipynb`, `src/evaluation.py`, `app.py`, comparison charts | `feature/evaluation-app` |

The starter files and folders are in place, but the dataset and implementations
still need to be added.

## Recommended integration order

The work can be discussed and explored in parallel, but merge shared interfaces
in dependency order:

1. **Agree on the dataset and data contract.** Member 1 records the dataset
   source, license, class names, image size, split proportions, and random seed.
   The pipeline should expose the same input shape, label encoding, and
   preprocessing behavior to both training notebooks.
2. **Merge data preprocessing first.** Review and merge
   `feature/data-preprocessing` into `main`. Members 2 and 3 should then update
   their branches from `main` and train against the merged pipeline.
3. **Merge both model implementations.** Member 2 and Member 3 can develop in
   parallel once the data contract is agreed. Merge their pull requests into
   `main` after checking that both models save class labels and can be loaded.
4. **Complete evaluation and the app.** Member 4 should integrate after both
   models and the shared preprocessing contract are available. Evaluate only
   against the held-out test split; do not use test results to tune training.
5. **Run an end-to-end review.** Confirm a fresh checkout can follow the setup
   instructions, load both models, reproduce the evaluation, and start the app.

## Data and generated files

Keep downloaded images under `data/raw/` and generated splits under
`data/processed/` or `data/splits/`. These data directories and trained model
files are excluded by `.gitignore`; do not commit large datasets or model
weights. Commit a small data README or manifest with the source URL, license,
class names, split method/seed, and steps to obtain or recreate the data.
Distribution charts and evaluation outputs can be committed under `results/`.

## Quick start

Use Python 3.10 or later and create a virtual environment in the repository:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies after the team has agreed on and recorded the required
packages in `requirements.txt`:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Dataset preparation, model training, evaluation, and app run commands should be
added here as those scripts and interfaces are implemented.

## GitHub collaboration

Use the branch and pull-request workflow in
[docs/contributions.md](docs/contributions.md). Protect `main` from direct
pushes, use one pull request per workstream, and have another member review
each pull request before merging.
