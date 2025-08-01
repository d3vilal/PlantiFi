"""
Plant Disease Classification Training Pipeline for PlantVillage Dataset
- EfficientNetB0 transfer learning
- Handles class imbalance, data augmentation, weighted loss
- Mixed precision, early stopping, learning rate scheduling
- Exports .h5 and .tflite models
- Comprehensive evaluation and visualization
"""
import os
import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.preprocessing import image_dataset_from_directory
from sklearn.utils.class_weight import compute_class_weight
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import logging

# Enable mixed precision
from tensorflow.keras import mixed_precision
mixed_precision.set_global_policy('mixed_float16')

# Logging setup
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

DATA_DIR = 'data/plantvillage dataset/color'
BATCH_SIZE = 32
IMG_SIZE = (224, 224)
EPOCHS = 50
MODEL_PATH = 'plant_disease_model.h5'
TFLITE_PATH = 'plant_disease_model.tflite'

# Farmer-friendly class mapping (example)
FARMER_CLASS_NAMES = {
    'Apple___Apple_scab': 'Apple - Scab',
    'Apple___Black_rot': 'Apple - Black Rot',
    # ... add all 39 classes ...
}

def data_preprocessing():
    logging.info('Loading dataset...')
    train_ds = image_dataset_from_directory(
        DATA_DIR,
        validation_split=0.2,
        subset="training",
        seed=42,
        image_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        label_mode='categorical'
    )
    val_ds = image_dataset_from_directory(
        DATA_DIR,
        validation_split=0.2,
        subset="validation",
        seed=42,
        image_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        label_mode='categorical'
    )
    class_names = train_ds.class_names
    # Data augmentation
    aug = keras.Sequential([
        layers.RandomFlip('horizontal'),
        layers.RandomRotation(0.2),
        layers.RandomZoom(0.2),
        layers.RandomBrightness(0.2)
    ])
    def preprocess(x, y):
        x = tf.cast(x, tf.float32) / 255.0
        x = aug(x)
        return x, y
    train_ds = train_ds.map(preprocess, num_parallel_calls=tf.data.AUTOTUNE)
    val_ds = val_ds.map(lambda x, y: (tf.cast(x, tf.float32) / 255.0, y), num_parallel_calls=tf.data.AUTOTUNE)
    # Prefetch
    train_ds = train_ds.prefetch(tf.data.AUTOTUNE)
    val_ds = val_ds.prefetch(tf.data.AUTOTUNE)
    # Compute class weights
    labels = []
    for _, y in train_ds.unbatch():
        labels.append(np.argmax(y.numpy()))
    class_weights = compute_class_weight('balanced', classes=np.arange(len(class_names)), y=labels)
    class_weights = dict(enumerate(class_weights))
    return train_ds, val_ds, class_names, class_weights

def build_model(num_classes):
    base = EfficientNetB0(include_top=False, input_shape=IMG_SIZE + (3,), weights='imagenet', pooling='avg')
    base.trainable = False
    inputs = keras.Input(shape=IMG_SIZE + (3,))
    x = base(inputs, training=False)
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(128, activation='relu')(x)
    x = layers.Dense(num_classes, activation='softmax', dtype='float32')(x)
    model = keras.Model(inputs, x)
    return model

def compile_model(model):
    opt = keras.optimizers.Adam(learning_rate=1e-3)
    model.compile(
        optimizer=opt,
        loss='categorical_crossentropy',
        metrics=['accuracy', keras.metrics.Precision(), keras.metrics.Recall()]
    )
    return model

def train_model(model, train_ds, val_ds, class_weights):
    callbacks = [
        keras.callbacks.EarlyStopping(patience=5, restore_best_weights=True),
        keras.callbacks.ReduceLROnPlateau(factor=0.5, patience=2),
        keras.callbacks.ModelCheckpoint(MODEL_PATH, save_best_only=True)
    ]
    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=EPOCHS,
        class_weight=class_weights,
        callbacks=callbacks
    )
    return history

def evaluate_model(model, val_ds, class_names):
    y_true, y_pred = [], []
    for x, y in val_ds:
        preds = model.predict(x)
        y_true.extend(np.argmax(y, axis=1))
        y_pred.extend(np.argmax(preds, axis=1))
    report = classification_report(y_true, y_pred, target_names=class_names, digits=3)
    cm = confusion_matrix(y_true, y_pred)
    return report, cm

def save_model(model):
    model.save(MODEL_PATH)
    # Convert to TFLite
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    tflite_model = converter.convert()
    with open(TFLITE_PATH, 'wb') as f:
        f.write(tflite_model)
    logging.info(f'Model saved as {MODEL_PATH} and {TFLITE_PATH}')

def visualize_results(history, cm, class_names):
    # Plot training curves
    plt.figure(figsize=(12,5))
    plt.subplot(1,2,1)
    plt.plot(history.history['accuracy'], label='Train Acc')
    plt.plot(history.history['val_accuracy'], label='Val Acc')
    plt.legend()
    plt.title('Accuracy')
    plt.subplot(1,2,2)
    plt.plot(history.history['loss'], label='Train Loss')
    plt.plot(history.history['val_loss'], label='Val Loss')
    plt.legend()
    plt.title('Loss')
    plt.tight_layout()
    plt.show()
    # Confusion matrix
    plt.figure(figsize=(16,12))
    sns.heatmap(cm, annot=False, fmt='d', cmap='Blues', xticklabels=class_names, yticklabels=class_names)
    plt.title('Confusion Matrix')
    plt.xlabel('Predicted')
    plt.ylabel('True')
    plt.tight_layout()
    plt.show()

def main():
    train_ds, val_ds, class_names, class_weights = data_preprocessing()
    model = build_model(len(class_names))
    model = compile_model(model)
    history = train_model(model, train_ds, val_ds, class_weights)
    report, cm = evaluate_model(model, val_ds, class_names)
    print(report)
    save_model(model)
    visualize_results(history, cm, class_names)

if __name__ == '__main__':
    main()
