"""
EDA and Data Analysis for PlantVillage Dataset
- Summarize class distribution
- Visualize sample images
- Prepare for image classification script
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
from collections import defaultdict
from PIL import Image

DATA_ROOT = 'data/plantvillage dataset/color'

# 1. Count images per class
def count_images_per_class(data_root):
    class_counts = {}
    for class_dir in os.listdir(data_root):
        class_path = os.path.join(data_root, class_dir)
        if os.path.isdir(class_path):
            n_images = len([f for f in os.listdir(class_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
            class_counts[class_dir] = n_images
    return class_counts

# 2. Visualize class distribution
def plot_class_distribution(class_counts):
    df = pd.DataFrame(list(class_counts.items()), columns=['Class', 'Count'])
    df = df.sort_values('Count', ascending=False)
    plt.figure(figsize=(12,6))
    plt.bar(df['Class'], df['Count'])
    plt.xticks(rotation=90)
    plt.title('Image Count per Class')
    plt.tight_layout()
    plt.show()

# 3. Show sample images
def show_sample_images(data_root, n=3):
    fig, axes = plt.subplots(nrows=3, ncols=n, figsize=(n*3,9))
    for i, class_dir in enumerate(sorted(os.listdir(data_root))[:3]):
        class_path = os.path.join(data_root, class_dir)
        images = [f for f in os.listdir(class_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))][:n]
        for j, img_name in enumerate(images):
            img_path = os.path.join(class_path, img_name)
            img = Image.open(img_path)
            axes[i, j].imshow(img)
            axes[i, j].set_title(f'{class_dir}')
            axes[i, j].axis('off')
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    counts = count_images_per_class(DATA_ROOT)
    print('Class distribution:', counts)
    plot_class_distribution(counts)
    show_sample_images(DATA_ROOT)
