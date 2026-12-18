# Real-Time Weapon Detection

A computer-vision term project for detecting weapon-like objects in a webcam feed using **YOLO11n**, **Ultralytics**, **PyTorch**, and **OpenCV**. The application draws bounding boxes, displays the predicted class and confidence, assigns a preliminary category-based risk label, and plays a sound alert when a detection occurs.

> **Important:** This is an academic prototype, not a certified security or threat-assessment system. It can produce false positives and false negatives. A detected object does not establish intent or immediate danger. Do not use this model as the sole basis for security or emergency decisions.

## Features

- Real-time detection from the laptop webcam.
- Four trained classes: **Handgun, Knife, Rifle, Shotgun**.
- Bounding boxes, class labels, and confidence scores.
- Preliminary risk labels:
  - Handgun — HIGH
  - Rifle — HIGH
  - Shotgun — HIGH
  - Knife — CONTEXT-DEPENDENT
- On-screen detection status and a sound alert with a 3-second cooldown.
- GPU inference when a compatible CUDA-enabled PyTorch installation is available.

**Current implementation scope:** The checked-in `live_detect.py` uses the laptop webcam (camera index `1`). CCTV stream URLs and prerecorded video-file input are not yet implemented in that script.

## Tech stack

- Python
- YOLO11n via Ultralytics
- PyTorch
- OpenCV
- Roboflow dataset

## Repository structure

```text
real-time-weapon-detection/
├── .gitignore
├── camera_check.py
├── camera_preview.py
├── create_validation.py
├── data.yaml
├── download_dataset.py
├── live_detect.py
├── train.py
├── webcam_test.py
└── yolo_camera_test.py
```

The dataset, virtual environment, training runs, and model weights are excluded from Git. Download or prepare the dataset and train the model locally before running live detection.

## Dataset

The project was trained with a Roboflow dataset containing these four classes:

| Class ID | Class |
|---:|---|
| 0 | Handgun |
| 1 | Knife |
| 2 | Rifle |
| 3 | Shotgun |

The training script expects the dataset configuration at:

```text
Weapon-1/data.yaml
```

The downloaded dataset should contain `train`, `valid`, and `test` folders, each with corresponding `images` and `labels` directories. Make sure the paths and class names in `Weapon-1/data.yaml` match your local dataset.

The root-level `data.yaml` is not the configuration referenced by the current `train.py`; the training script uses `Weapon-1/data.yaml`.

Dataset access and use are subject to the dataset publisher's license and terms.

## Setup

The commands below are for Windows PowerShell.

### 1. Clone the repository

```powershell
git clone https://github.com/Suman903/real-time-weapon-detection.git
cd real-time-weapon-detection
```

### 2. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use a permitted activation method for your system or run the commands from Command Prompt.

### 3. Install dependencies

Install a PyTorch build compatible with your system and CUDA version by following the official PyTorch installation selector: https://pytorch.org/get-started/locally/

Then install the project packages:

```powershell
python -m pip install --upgrade pip
python -m pip install ultralytics opencv-python
```

Check GPU availability:

```powershell
python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU')"
```

The training script is configured with `device=0`, so a working CUDA-enabled PyTorch installation and NVIDIA GPU are required for the current training configuration. Adjust the script if you intend to train on CPU.

## Download / prepare the dataset

The dataset is not stored in this repository. Download it from the authorized Roboflow project and place it in the project directory as `Weapon-1`.

If you use `download_dataset.py`, provide your Roboflow API key through an environment variable instead of hardcoding it:

```powershell
$env:ROBOFLOW_API_KEY = "YOUR_ROBOFLOW_API_KEY"
python download_dataset.py
```

Do not commit API keys, tokens, private dataset credentials, or local `.env` files.

Before training, verify that `Weapon-1/data.yaml` points to the correct dataset directory and lists the four classes above.

## Train the model

The checked-in `train.py` uses these settings:

| Setting | Value |
|---|---:|
| Model | YOLO11n |
| Epochs | 80 |
| Image size | 416 |
| Batch size | 4 |
| Device | CUDA GPU 0 |
| Workers | 0 |
| Early-stopping patience | 20 |

Run:

```powershell
python train.py
```

The best checkpoint from the completed training run was saved locally at:

```text
runs/detect/runs/weapon_yolo11n-2/weights/best.pt
```

Model weights are excluded from this Git repository because of their size. You must train the model or obtain the checkpoint separately before running `live_detect.py`. If your training run creates a different output folder, update the model path at the top of `live_detect.py`.

## Run real-time webcam detection

The current script opens webcam index `1` using the DirectShow backend. Ensure the trained checkpoint exists at the path configured in `live_detect.py`, then run:

```powershell
python live_detect.py
```

Press **Q** in the video window to stop.

If your webcam uses a different index, change the value in:

```python
cv2.VideoCapture(1, cv2.CAP_DSHOW)
```

The script currently uses a confidence threshold of `0.45` and plays a beep when an object is detected, with a 3-second alert cooldown.

## Model evaluation

Recorded evaluation results from this project:

| Evaluation split | Precision | Recall | mAP@0.50 | mAP@0.50:0.95 |
|---|---:|---:|---:|---:|
| Validation | 58.5% | 62.2% | 62.6% | 45.8% |
| Test | 77.5% | 53.3% | 63.3% | 45.6% |

Class-wise mAP@0.50:

| Class | Validation | Test |
|---|---:|---:|
| Handgun | 79.1% | 76.5% |
| Knife | 73.9% | 76.4% |
| Rifle | 71.8% | 71.9% |
| Shotgun | 25.6% | 28.5% |

Shotgun performance is substantially weaker than the other classes. The evaluation set also contained relatively few shotgun instances, so these results should be interpreted cautiously. Performance can vary with camera angle, lighting, distance, occlusion, image quality, and objects not represented in the training data.

## Limitations and future work

- Improve and expand the dataset, especially for the Shotgun class.
- Test on more diverse environments and independent video sources.
- Add CCTV/RTSP stream and prerecorded-video input support.
- Add configurable alert thresholds and alert logging.
- Evaluate false-positive and false-negative rates in realistic conditions.
- Consider human review and established safety procedures for any real-world deployment.

## Responsible use

This project is intended for learning and experimentation in computer vision. The model identifies visual patterns resembling its training classes; it does not determine whether an object is real, whether a person intends harm, or whether a situation is dangerous. Always require human verification and follow applicable laws, privacy requirements, and institutional policies.

## Author

**Suman903**

GitHub: https://github.com/Suman903
