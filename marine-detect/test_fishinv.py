from src.marine_detect.predict import predict_on_images
import os

# Model path
fishinv_model_path = "models/FishInv.pt"

# Optimal confidence threshold from README
fishinv_conf = 0.522

# Path to test images from the dataset
# Adjust this path based on the actual structure of your extracted dataset
test_images_path = "notebooks/datasets/FishInvSplit/test/images"

# Create output directory
output_path = "output/fishinv_results"
os.makedirs(output_path, exist_ok=True)

# Run prediction
print(f"Running inference on images in {test_images_path}")
print(f"Results will be saved to {output_path}")

predict_on_images(
    model_paths=[fishinv_model_path],
    confs_threshold=[fishinv_conf],
    images_input_folder_path=test_images_path,
    images_output_folder_path=output_path,
)

print("Inference complete! Check the output directory for results.")