"""Project-wide configuration: rutas, hiperparámetros y nombres de archivo."""
from pathlib import Path

# Rutas base
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
WEIGHTS_DIR = BASE_DIR / "weights"

# Archivos de salida
MODEL_NAME = "oral_cancer_cnn.pt"
CLASS_NAMES_FILE = "class_names.json"

# Hiperparámetros
IMG_SIZE = (224, 224)
BATCH_SIZE = 16
LR = 1e-3
EPOCHS = 5
NUM_WORKERS = 2
SEED = 42

# Clases por defecto si no hay metadata guardada
DEFAULT_CLASSES = ["benigno", "maligno"]


def ensure_dirs() -> None:
    """Crea carpetas necesarias si no existen."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    WEIGHTS_DIR.mkdir(parents=True, exist_ok=True)
