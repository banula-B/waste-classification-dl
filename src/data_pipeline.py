
import pandas as pd
import tensorflow as tf
from pathlib import Path

from tensorflow.keras import layers

# Configuration
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32
NUM_CLASSES = 6
SEED = 42

PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Shared class mapping
CLASS_NAMES = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash"
]

CLASS_TO_INDEX = {
    name: index
    for index, name in enumerate(CLASS_NAMES)
}


# Data augmentation
def create_augmentation():
    return tf.keras.Sequential([
        layers.RandomFlip("horizontal", seed=SEED),
        layers.RandomRotation(0.1, seed=SEED),
        layers.RandomZoom(0.1, seed=SEED),
        layers.RandomBrightness(0.1, seed=SEED)
    ])


# Load CSV split
def load_split(csv_path):
    csv_path = Path(csv_path)

    if not csv_path.is_absolute():
        csv_path = PROJECT_ROOT / csv_path

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    df = pd.read_csv(csv_path)

    required_columns = {"image_path", "label"}

    if not required_columns.issubset(df.columns):
        raise ValueError("CSV must contain image_path and label columns")

    if df.empty:
        raise ValueError("Dataset split is empty!")

    def resolve_path(path):
        path = Path(path)

        if not path.is_absolute():
            path = PROJECT_ROOT / path

        if not path.exists():
            raise FileNotFoundError(f"Image not found: {path}")

        return str(path.resolve())

    df["image_path"] = df["image_path"].apply(resolve_path)

    return df


# Load and preprocess image
def load_image(image_path, label):
    image = tf.io.read_file(image_path)

    image = tf.io.decode_image(
        image,
        channels=3,
        expand_animations=False
    )

    image.set_shape([None, None, 3])

    image = tf.image.resize(image, IMAGE_SIZE)

    image = tf.cast(image, tf.float32)

    return image, label


# Create TensorFlow dataset
def create_dataset(df, training=False):
    if df.empty:
        raise ValueError("Cannot create a dataset from an empty DataFrame!")

    image_paths = df["image_path"].values

    labels = df["label"].map(CLASS_TO_INDEX)

    if labels.isna().any():
        raise ValueError("Unknown class label found in dataset!")

    labels = labels.astype("int32").values

    dataset = tf.data.Dataset.from_tensor_slices(
        (image_paths, labels)
    )

    dataset = dataset.map(
        load_image,
        num_parallel_calls=tf.data.AUTOTUNE
    )

    if training:
        dataset = dataset.shuffle(
            buffer_size=len(df),
            seed=SEED,
            reshuffle_each_iteration=True
        )

    dataset = dataset.batch(BATCH_SIZE)

    if training:
        augmentation = create_augmentation()

        dataset = dataset.map(
            lambda images, labels: (
                augmentation(images, training=True),
                labels
            ),
            num_parallel_calls=tf.data.AUTOTUNE
        )

    dataset = dataset.prefetch(tf.data.AUTOTUNE)

    return dataset
