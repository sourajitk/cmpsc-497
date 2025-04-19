from src.marine_detect.predict import predict_on_images
import os
import sys
import torch
from pathlib import Path
from collections import Counter, defaultdict
import glob
from datetime import datetime

# Override the torch load function to use weights_only=False
original_load = torch.load
torch.load = lambda f, **kwargs: original_load(f, map_location='cpu', weights_only=False)

# Import after modifying the torch.load function
from ultralytics import YOLO

# Model path
fishinv_model_path = "models/FishInv.pt"

# Optimal confidence threshold from README
fishinv_conf = 0.522

# Path to test images from the dataset
test_images_path = "notebooks/datasets/FishInvSplit/test/augmented_images/brightness/brightness_+2"

# Create output directories
output_path = "output/fishinv_results"  # For images with bounding boxes
reports_path = "output/fishinv_reports"  # New directory for text reports
os.makedirs(output_path, exist_ok=True)
os.makedirs(reports_path, exist_ok=True)

# Create a descriptive summary filename based on the folder being tested
tested_folder_name = os.path.basename(os.path.normpath(test_images_path))
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
summary_file = os.path.join(reports_path, f"detection_summary_{tested_folder_name}_{timestamp}.txt")

print(f"Loading model from {fishinv_model_path}")
model = YOLO(fishinv_model_path)

# Get class names from the model
class_names = model.names

# Initialize counters
species_counts = defaultdict(int)
total_images = 0
images_with_no_detections = 0
images_with_detections = []
images_without_detections = []

# Get list of all image files
image_files = glob.glob(f"{test_images_path}/*.jpg") + glob.glob(f"{test_images_path}/*.jpeg") + glob.glob(f"{test_images_path}/*.png")

print(f"Running inference on {len(image_files)} images in {test_images_path}")
print(f"Annotated images will be saved to {output_path}")
print(f"Detection summary will be written to {summary_file}")

# Process each image
for img_path in image_files:
    total_images += 1
    img_name = os.path.basename(img_path)
    
    # Run prediction on this image
    results = model.predict(
        source=img_path,
        conf=fishinv_conf,
        save=True,
        project="output",
        name="fishinv_results",
        exist_ok=True
    )
    
    # Get detections for this image
    if len(results) > 0 and len(results[0].boxes) > 0:
        # Count species in this image
        detections_in_image = 0
        for box in results[0].boxes:
            class_id = int(box.cls.item())
            species_name = class_names[class_id]
            species_counts[species_name] += 1
            detections_in_image += 1
        images_with_detections.append((img_name, detections_in_image))
    else:
        images_with_no_detections += 1
        images_without_detections.append(img_name)

# Write summary to file
with open(summary_file, 'w') as f:
    f.write("=== Marine Species Detection Summary ===\n")
    f.write(f"Date/Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write(f"Model: {fishinv_model_path}\n")
    f.write(f"Confidence Threshold: {fishinv_conf}\n")
    f.write(f"Images Directory: {test_images_path}\n\n")
    
    f.write("--- Statistics ---\n")
    f.write(f"Total images processed: {total_images}\n")
    f.write(f"Images with detections: {total_images - images_with_no_detections} ({(total_images - images_with_no_detections)/total_images*100:.1f}%)\n")
    f.write(f"Images with no detections: {images_with_no_detections} ({images_with_no_detections/total_images*100:.1f}%)\n\n")
    
    f.write("--- Species Detected (sorted by frequency) ---\n")
    total_detections = sum(species_counts.values())
    f.write(f"Total detections across all images: {total_detections}\n\n")
    
    # Sort species by count (most frequent first)
    for species, count in sorted(species_counts.items(), key=lambda x: x[1], reverse=True):
        f.write(f"{species}: {count} ({count/total_detections*100:.1f}%)\n")
    
    f.write("\n--- Images Without Detections ---\n")
    for img in sorted(images_without_detections):
        f.write(f"{img}\n")
    
    f.write("\n--- Images With Detections (sorted by detection count) ---\n")
    for img, count in sorted(images_with_detections, key=lambda x: x[1], reverse=True):
        f.write(f"{img}: {count} detections\n")

print(f"Inference complete!")
print(f"Annotated images saved to {output_path}")
print(f"Detection statistics saved to {summary_file}")