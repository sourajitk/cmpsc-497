import os
import cv2
import numpy as np
from pathlib import Path

# Parameters
blur_levels = [(3, 3), (5, 5), (7, 7)]
noise_levels = [10, 20, 30]
brightness_levels = [1.3, 1.5, 0.7]  # 1.0 is original
contrast_levels = [1.5, 0.5]  # >1 is high contrast, <1 is low
color_filters = ['grayscale', 'sepia', 'blue']
jpeg_qualities = [90, 70, 50]
rotations = [-30, -15, 15, 30, 90]
crops = [0.1, 0.2]  # fraction to crop
resize_ratios = [0.5]

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def apply_sepia(image):
    sepia = np.array([[0.272, 0.534, 0.131],
                      [0.349, 0.686, 0.168],
                      [0.393, 0.769, 0.189]])
    return cv2.transform(image, sepia)

def apply_filter(image, filter_name):
    if filter_name == 'grayscale':
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    elif filter_name == 'sepia':
        return np.clip(apply_sepia(image), 0, 255).astype(np.uint8)
    elif filter_name == 'blue':
        b, g, r = cv2.split(image)
        b = cv2.add(b, 50)
        return cv2.merge([b, g, r])
    return image

def process_images(input_dir, output_dir):
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    image_paths = list(input_dir.glob("*.[jp][pn]g"))  # jpg, jpeg, png

    for img_path in image_paths:
        image = cv2.imread(str(img_path))
        fname = img_path.name

        # 1. Blur
        for k in blur_levels:
            out_dir = output_dir / 'blur' / f'blur_{k}'
            ensure_dir(out_dir)
            blurred = cv2.GaussianBlur(image, k, 0)
            cv2.imwrite(str(out_dir / fname), blurred)

        # 2. Noise
        for std in noise_levels:
            out_dir = output_dir / 'noise' / f'noise_{std}'
            ensure_dir(out_dir)
            noise = np.random.normal(0, std, image.shape).astype(np.uint8)
            noisy_img = cv2.add(image, noise)
            cv2.imwrite(str(out_dir / fname), noisy_img)

        # 3. Brightness
        for factor in brightness_levels:
            out_dir = output_dir / 'brightness' / f'brightness_{factor:+.0f}'
            ensure_dir(out_dir)
            bright = np.clip(image * factor, 0, 255).astype(np.uint8)
            cv2.imwrite(str(out_dir / fname), bright)

        # 4. Contrast
        for factor in contrast_levels:
            out_dir = output_dir / 'contrast' / f'contrast_{factor:.1f}'
            ensure_dir(out_dir)
            contrast = cv2.convertScaleAbs(image, alpha=factor, beta=0)
            cv2.imwrite(str(out_dir / fname), contrast)

        # 5. Color Filters
        for filter_name in color_filters:
            out_dir = output_dir / 'filters' / filter_name
            ensure_dir(out_dir)
            filtered = apply_filter(image.copy(), filter_name)
            if len(filtered.shape) == 2:
                filtered = cv2.cvtColor(filtered, cv2.COLOR_GRAY2BGR)
            cv2.imwrite(str(out_dir / fname), filtered)

        # 6. Compression
        for quality in jpeg_qualities:
            out_dir = output_dir / 'compression' / f'jpeg_{quality}'
            ensure_dir(out_dir)
            cv2.imwrite(str(out_dir / fname), image, [cv2.IMWRITE_JPEG_QUALITY, quality])

        # 7. Rotation
        h, w = image.shape[:2]
        center = (w // 2, h // 2)
        for angle in rotations:
            out_dir = output_dir / 'rotation' / f'rot_{angle}'
            ensure_dir(out_dir)
            matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
            rotated = cv2.warpAffine(image, matrix, (w, h))
            cv2.imwrite(str(out_dir / fname), rotated)

        # 8. Cropping
        for crop in crops:
            out_dir = output_dir / 'crop' / f'crop_{int(crop*100)}'
            ensure_dir(out_dir)
            ch, cw = int(h * crop), int(w * crop)
            cropped = image[ch:h-ch, cw:w-cw]
            cv2.imwrite(str(out_dir / fname), cropped)

        # 9. Resize
        for r in resize_ratios:
            out_dir = output_dir / 'resize' / f'resize_{int(r*100)}'
            ensure_dir(out_dir)
            down = cv2.resize(image, (0, 0), fx=r, fy=r)
            up = cv2.resize(down, (w, h))
            cv2.imwrite(str(out_dir / fname), up)

if __name__ == "__main__":
    input_directory = "notebooks/datasets/FishInvSplit/test/images"      # <-- Replace with your input folder
    output_directory = "augmented_images/"
    process_images(input_directory, output_directory)
