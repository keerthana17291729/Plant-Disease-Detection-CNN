# Evaluation script placeholder
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# Path to test dataset
TEST_DIR = "dataset/test"

# Image preprocessing (same as training normalization)
test_datagen = ImageDataGenerator(rescale=1./255)

test_data = test_datagen.flow_from_directory(
    TEST_DIR,
    target_size=(224, 224),
    batch_size=32,
    class_mode="binary",
    shuffle=False
)

# Load trained model
model = tf.keras.models.load_model("model/plant_disease_model.h5")

# Evaluate model on test data
loss, accuracy = model.evaluate(test_data)

print("Test Loss:", loss)
print("Test Accuracy:", accuracy)
