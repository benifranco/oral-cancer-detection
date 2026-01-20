# Oral Cancer Detection (University of Guadalajara project)

Base repository for a real CNN-based project to detect/classify oral cancer. Goal: train a reliable model and deploy it as a FastAPI web app so a user can upload an image and get a simple prediction. **This is not a clinical diagnostic tool; medical validation is required.**

## Roadmap (3 phases)
- **Phase A:** prepare the dataset and a simple baseline (small CNN / transfer learning).
- **Phase B:** train, save weights, and run batch or single-image predictions.
- **Phase C:** FastAPI web app that reuses the prediction logic for “upload image -> see result.”

## Repository structure
- `data/`: place your dataset here (do not upload images). See `data/README.md`.
- `output/`: local results (figures, text). Kept empty in git via `.gitkeep`.
- `weights/`: local weights/checkpoints. Kept empty in git via `.gitkeep`.
- `src/`: main code (`config.py`, `train.py`, `predict.py`, `utils.py`).
- `app/`: FastAPI web app (`main.py`, `templates/`, `static/`).
- `examples/`: empty folder (with `.gitkeep`) where the student will upload her notebooks/experiments.
- `requirements.txt`: base dependencies.
- `.gitignore`: keeps data, weights, and temp files out of git.

## Prerequisites
- Python 3.10+ and `pip`.
- GPU optional (speeds up training).

## Setup and local environment
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuration (`src/config.py`)
Central place for paths and hyperparameters:
```python
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
WEIGHTS_DIR = BASE_DIR / "weights"
MODEL_NAME = "oral_cancer_cnn.pt"
CLASS_NAMES_FILE = "class_names.json"
IMG_SIZE = (224, 224)
BATCH_SIZE = 16
LR = 1e-3
EPOCHS = 5
SEED = 42
```
Adjust values if you change folders, image size, or hyperparameters.

## Data preparation (do not upload images)
1) Download your dataset locally.  
2) Suggested layout (ImageFolder):
```
data/
 ├─ train/
 │   ├─ class_a/*.jpg
 │   └─ class_b/*.jpg
 └─ val/
     ├─ class_a/*.jpg
     └─ class_b/*.jpg
```
3) Keep `data/` out of git (already in `.gitignore`).

## Training
Train and save weights in `weights/`:
```bash
python src/train.py --epochs 5 --batch-size 16 --lr 1e-3
```
- If a GPU is available, PyTorch will use it.
- Detected classes are stored in `weights/class_names.json`.
- Weights are saved by default to `weights/oral_cancer_cnn.pt`.

## Local prediction
Use saved weights to predict one image or a folder:
```bash
python src/predict.py --input path/to/an_image.jpg --weights weights/oral_cancer_cnn.pt --output-dir output/
```
- Creates a `*_pred.txt` file in `output/` with label and probability.
- If you pass a folder, it processes all supported images.

## Web app (FastAPI, Phase C)
Start the FastAPI server reusing `src/predict.py` logic:
```bash
uvicorn app.main:app --reload
```
- Open `http://127.0.0.1:8000`.
- If no weights are found in `weights/`, the app will warn and skip prediction.
- Uploaded files are stored in `output/` along with prediction text files.

## Outputs and weights
- Results (figures, text, annotated images) go to `output/`.
- Weights/checkpoints and class names go to `weights/`.
- Both folders stay empty in git via `.gitkeep` and `.gitignore`.

## Privacy, ethics, and good practice
- Do not upload medical images or sensitive data to the repo.
- Real research project, but not a clinical diagnostic tool.
- Document dataset provenance and respect licenses.
- Check for bias: class balance, image quality, representativeness.
- Before sharing results, state limitations and assumptions.

## Initialize the repository (if starting from scratch)
```bash
git init
git add .
git commit -m "chore: setup base for oral cancer detection"
# (Optional) connect your remote:
# git remote add origin <repo-URL>
# git push -u origin main
```

## How to add your files (e.g., notebooks in `examples/`)
1) Copy your notebooks or scripts into `examples/` (folder is empty except for `.gitkeep`).  
2) Check status: `git status`.  
3) Add files: `git add examples/your_notebook.ipynb`.  
4) Commit locally: `git commit -m "feat: add initial experiment notebook"`.  
5) (Optional) Push to remote: `git push`.  

## Quick references
- Train: `python src/train.py --epochs 5`
- Predict: `python src/predict.py --input data/val/example.jpg`
- Web app: `uvicorn app.main:app --reload` then open `http://127.0.0.1:8000`
