import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

project_name = "mlproject"

list_of_files = [
    f"{project_name}/_init_.py",

    f"{project_name}/components/_init_.py",
    f"{project_name}/components/data_ingestion.py",
    f"{project_name}/components/data_validation.py",
    f"{project_name}/components/data_transformation.py",
    f"{project_name}/components/model_trainer.py",

    f"{project_name}/pipeline/_init_.py",
    f"{project_name}/pipeline/train_pipeline.py",
    f"{project_name}/pipeline/predict_pipeline.py",

    f"{project_name}/utils/_init_.py",
    f"{project_name}/utils/common.py",

    f"{project_name}/exception.py",
    f"{project_name}/logger.py",

    f"{project_name}/config/_init_.py",
    f"{project_name}/config/config.yaml",

    f"{project_name}/constants/_init_.py",

    "config/config.yaml",
    "params.yaml",
    "requirements.txt",
    "setup.py",
    "README.md",
    "main.py",
    "app.py",
    "Dockerfile"
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir} for file: {filename}")

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
            logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"{filename} already exists")