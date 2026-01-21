# IMX500 Sunglasses Detection — Source Code

This repository contains the source code used to prepare the dataset, train a YOLO-based
object detection model, export it to the Sony IMX500 format, and deploy it on
Raspberry Pi with the IMX500 Intelligent Vision Sensor.

This repository focuses on code and configuration only.
Deployment artifacts (e.g., network.rpk, labels.txt) are provided in a separate
deployment repository.

---

## Repository Structure

data_preparation/
  prepare_training_data.py   # Split dataset into train/val and generate YOLO YAML
  poly_to_bbox.py            # Convert polygon annotations to YOLO bounding boxes
  yolo_config.yaml           # YOLO dataset configuration
training/
  train.py                   # YOLO training script
export/
  yolo_export.py             # Export trained model to IMX format
env/
  pyproject.toml             # uv environment configuration
  uv.lock                    # Locked dependencies

---

## Environment Setup

This project uses uv for Python dependency management.

cd env
uv sync

---

## 1. Data Preparation

Convert polygon labels to bounding boxes:

python data_preparation/poly_to_bbox.py

Split dataset and generate YAML:

Edit the dataset paths inside prepare_training_data.py, then run:

python data_preparation/prepare_training_data.py

This creates a directory structure like:

data/
  train/images
  train/labels
  val/images
  val/labels

---

## 2. Training

Run the training script:

python training/train.py

Training outputs are written to:

runs/detect/

The best model is saved as best.pt.

---

## 3. Export to Sony IMX500 Format

Export the trained model using:

python export/yolo_export.py   --init_model runs/detect/<TRAIN_RUN>/weights/best.pt   --export_format imx   --export_only   --int8_weights   --export_config data_preparation/yolo_config.yaml

This generates:
- packerOut.zip
- labels.txt

---

## Notes

- The model is quantized to INT8 for efficient execution on the IMX500 sensor.
- Accuracy depends on dataset size and class balance.
- This repository excludes datasets and trained weights.

---

## License

This project is provided for academic and educational purposes.
