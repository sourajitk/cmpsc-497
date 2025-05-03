# 🐟 Marine Detect AI

## Samuel Baxter, Adithi Gollakota, Sourajit Karmakar, Ann Zezyus​

**Marine Detect AI** is an open-source object detection system designed to identify marine species in underwater images and videos using YOLO-based deep learning models.

## 🚀 Overview

Marine Detect uses a multi-model inference pipeline to detect a variety of marine animals such as fish and megafauna. The system processes images or videos, applies orientation corrections using EXIF data, and runs predictions through multiple YOLO models. Results are visually combined and optionally saved with metadata.

## 📦 Key Features

- Multi-model YOLO inference (e.g., FishInv & MegaFauna)
- Support for both images and videos
- Image orientation correction via EXIF tags
- Annotated visual outputs + optional `.txt` metadata
- Modular and scalable design

## Project Structure

```
marine-detect/
├── models/                  # Pre-trained YOLOv8 models
│   └── FishInv.pt           # Fish and Invertebrates model
├── notebooks/               # Jupyter notebooks for exploration and visualization (Will appear after extracting dataset from marine-detect README)
│   └── datasets/            # Test datasets and augmented versions
├── output/                  # Output directory for results
│   ├── fishinv_results/     # Annotated images with detections
│   └── fishinv_reports/     # Detection summary reports
├── src/                     # Source code for the Marine-Detect system
│   └── marine_detect/       # Core model code
│
├── image_alteration.py      # Script for creating augmented test images
├── test_fishinv.py          # Script for running inference and generating reports
├── summarize_detection.py   # Script for compiling results across test runs
└── README.md                
```

## 📊 Dataset Summary

| Model      | Train + Val         | Test Set      |
|------------|---------------------|---------------|
| FishInv    | 12,243 images (80/20) | 499 images     |
| MegaFauna  | 8,130 images (80/20)  | 253 images     |

## 🛠 Usage

```bash
# Predict on image folder
python predict.py --input /path/to/images --models fish.pt mega.pt

# Predict on video
python predict_video.py --input video.mp4 --models fish.pt mega.pt
```


## Core Scripts

### 1. Image Alteration Script (`image_alteration.py`)

This script transforms test images with various alterations to simulate real-world underwater conditions.

**Features:**
- Applies multiple types of image alterations:
  - Gaussian blur at different kernel sizes (3×3, 5×5, 7×7)
  - Random noise addition (σ=10, 20, 30)
  - Brightness adjustments (dimming and brightening)
  - Contrast modifications (0.5×, 1.5×)
  - Color filters (grayscale, sepia, blue tint)
  - JPEG compression (quality levels 10, 30, 50)
- Organizes altered images into structured output directories
- Skips already processed alterations for efficiency

**Usage:**
```bash
python scripts/image_alteration.py
```

### 2. Testing Script (`test_fishinv.py`)

This script runs the Marine-Detect model on image datasets and generates detailed detection reports.

**Features:**
- Processes images with the FishInv YOLOv8 model
- Generates annotated images with bounding boxes for detected species
- Creates comprehensive detection reports with:
  - Overall detection statistics
  - Species-by-species counts
  - Lists of images with and without detections
- Timestamps all outputs for tracking experiment history

**Usage:**
```bash
python scripts/test_fishinv.py
```

### 3. Analysis Summary Script (`summarize_detection.py`)

This script compiles results from multiple test runs into consolidated CSV files for analysis.

**Features:**
- Parses all detection reports in the output directory
- Generates two CSV files:
  - `summary_metrics.csv`: Overall detection statistics for each test run
  - `species_totals.csv`: Matrix of species counts across all test conditions
- Enables easy comparison of model performance across different image alterations

**Usage:**
```bash
python scripts/summarize_detection.py
```

## Link to our submission assets
[FINAL PPT](https://pennstateoffice365-my.sharepoint.com/:p:/g/personal/acz5164_psu_edu/EcQAV6rGZRJJgMGvpOOszqcBtMzNcRhZ12X2ibeMEcvyzg?e=SPQo9b)
</br>[FINAL REPORT](https://github.com/Dancy-PSU-Courses/cmpsc-497-spring-2025-final-project-environment-1/blob/main/docs/ResearchReport.pdf)
</br>[SOCIAL ARTIFACT](https://www.canva.com/design/DAGjhjDa47A/6pMbXY21lofXGwjH20gKLw/view?utm_content=DAGjhjDa47A&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h9789b77920)
