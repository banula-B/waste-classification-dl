# GitHub contribution workflow

## One-time repository setup

The repository is `banula-B/waste-classification-dl`. Each member should:

1. Accept the GitHub repository invitation and install Git.
2. Clone the repository and enter the project directory:

   ```powershell
   git clone https://github.com/banula-B/waste-classification-dl.git
   cd waste-classification-dl
   ```
3. Check that `main` is current before creating a work branch:

   ```powershell
   git switch main
   git pull origin main
   ```
4. Create only their assigned branch, using the branch names in the README.

## Working on a branch

Before starting work or resuming after time away:

```powershell
git switch main
git pull origin main
git switch feature/your-branch-name
git merge main
```

Replace `feature/your-branch-name` with your assigned branch. Resolve any
conflicts locally, run the relevant checks, and commit related changes in small,
descriptive commits:

```powershell
git status
git add path/to/changed-file
git commit -m "Add shared image data pipeline"
git push -u origin feature/your-branch-name
```

For later pushes, use `git push`. Do not commit raw datasets, virtual
environments, secrets, or trained model weights. Check `git status` before
committing and use `.gitignore` for generated files that should stay local.

## Pull requests and integration

1. Open a pull request on GitHub from your feature branch into `main`.
2. Explain what changed, how to run or inspect it, and any known limitations.
   Link related issues and include charts or screenshots when useful.
3. Request review from another member. Address feedback with additional commits
   on the same branch.
4. Merge only after the reviewer approves and relevant checks pass. Use a
   consistent merge method for the repository; do not force-push shared
   branches.
5. After merge, update local `main` and the feature branch before continuing.

Do not push directly to `main`. Enable a GitHub branch protection rule for
`main` that requires pull requests and at least one approval if repository
settings allow it.

## Workstream coordination

The data pipeline is the shared dependency. Before Members 2 and 3 train, agree
with Member 1 on:

- The dataset source, usage license, classes, and class-to-index mapping.
- How the dataset is represented on disk and how train/validation/test splits
  are shared.
- Input dimensions, label format, normalization, and augmentation behavior.
- A fixed random seed and a split strategy that prevents image or subject
  leakage between splits.

Merge the data pipeline before model branches rely on it. Members 2 and 3 can
then merge independently. Member 4 should integrate once both models expose
consistent loading and prediction interfaces. Keep the test split untouched
until final evaluation.

If two branches need to change the same shared file, coordinate first and have
one pull request establish the shared interface before the other branch builds
on it. Prefer adding workstream-specific code to the assigned module rather
than editing another member's files.

## Suggested GitHub issues

Create one issue for each member's workstream, plus shared coordination issues
for selecting the dataset, agreeing on the data contract, and end-to-end testing.
Each issue should list concrete acceptance criteria, for example:

- **Data:** reproducible splits and documented class counts; no corrupted
  images; both models can consume the same pipeline.
- **Custom CNN:** model builds, trains, saves, and reloads with the agreed class
  mapping.
- **Transfer learning:** MobileNetV2 trains and saves with the same class
  mapping and documented preprocessing.
- **Evaluation/app:** metrics and confusion matrices use the held-out test set;
  app can load either model and display a prediction.

## Useful commands

```powershell
git status
git branch --show-current
git branch -a
git log --oneline --graph --decorate -10
```
