# 🐟 Marine Detect AI

**Marine Detect AI** is an open-source object detection system designed to identify marine species in underwater images and videos using YOLO-based deep learning models.

## 🚀 Overview

Marine Detect uses a multi-model inference pipeline to detect a variety of marine animals such as fish and megafauna. The system processes images or videos, applies orientation corrections using EXIF data, and runs predictions through multiple YOLO models. Results are visually combined and optionally saved with metadata.

## 📦 Key Features

- Multi-model YOLO inference (e.g., FishInv & MegaFauna)
- Support for both images and videos
- Image orientation correction via EXIF tags
- Annotated visual outputs + optional `.txt` metadata
- Modular and scalable design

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

## Link to our presentation
[FINAL PPT](https://pennstateoffice365-my.sharepoint.com/:p:/g/personal/acz5164_psu_edu/EcQAV6rGZRJJgMGvpOOszqcBtMzNcRhZ12X2ibeMEcvyzg?e=SPQo9b)
