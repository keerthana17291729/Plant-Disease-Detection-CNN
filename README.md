🌿 Plant Disease Detection Using CNN
A deep learning–based image classification project to detect whether a plant leaf is **Healthy** or **Diseased** using a Convolutional Neural Network (CNN) built with Keras and TensorFlow.

---

## ✨ Features

### 🧠 Machine Learning
🌱 Image-based plant disease classification  
🧪 Binary classification: Healthy vs Diseased leaves  
🧼 Image preprocessing and normalization  
🔄 Data augmentation to improve generalization  
🧠 CNN model implemented using Keras  

### 📊 Evaluation
📈 Model accuracy evaluation on unseen test data  
🧪 Separate train, validation, and test datasets  

### 🖥️ Optional Deployment
🌐 Simple web interface using Streamlit  
📤 Upload leaf images and get predictions instantly  

---

## 🧰 Technologies Used

### Core Technologies
🐍 Python  
🧠 TensorFlow & Keras  
📷 OpenCV  
📊 NumPy  

### Tools & Libraries
🧪 scikit-learn  
🖼️ Pillow  
📈 Matplotlib  
🌐 Streamlit (optional UI)  

---

## 📂 Dataset

**PlantVillage Dataset**

- Contains labeled images of plant leaves
- Two classes used in this project:
  - 🌿 Healthy
  - 🦠 Diseased

The dataset is split into:
- **Training set**
- **Validation set**
- **Test set**

This ensures proper training, tuning, and unbiased evaluation.

---

## 🏗️ Project Structure

```

Plant_Disease_Detection_CNN/
├── dataset/
│   ├── train/
│   │   ├── Healthy/
│   │   └── Diseased/
│   ├── val/
│   │   ├── Healthy/
│   │   └── Diseased/
│   ├── test/
│       ├── Healthy/
│       └── Diseased/
│
├── model/
│   └── plant_disease_model.h5
│
├── train.py
├── evaluate.py
├── app.py
├── split_dataset.py
├── requirements.txt
├── README.md
└── screenshots/

````

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- pip package manager
- Virtual environment (recommended)

---

## 🔧 Installation

Clone or download the project and navigate to the root directory:

```bash
cd Plant_Disease_Detection_CNN
````

Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install required dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run the Project

### 1️⃣ Split Dataset (Run once)

Splits images into train, validation, and test sets.

```bash
python split_dataset.py
```

---

### 2️⃣ Train the CNN Model

Trains the model using training data and validates it.

```bash
python train.py
```

This will generate:

```
model/plant_disease_model.h5
```

---

### 3️⃣ Evaluate Model Accuracy

Evaluates the trained model on the test dataset.

```bash
python evaluate.py
```

Outputs:

* Test loss
* Test accuracy

---

### 4️⃣ Run Streamlit App (Optional)

Launch the web interface to test predictions interactively.

```bash
streamlit run app.py
```

Upload a plant leaf image to get predictions.

---

## 📦 Dependencies

All dependencies are listed in `requirements.txt`.

Main libraries include:

* tensorflow
* numpy
* scikit-learn
* pillow
* opencv-python
* streamlit

---

## 🧠 Key Concepts Demonstrated

✅ Image preprocessing & augmentation
✅ CNN architecture using Keras
✅ Train–validation–test split
✅ Model evaluation using accuracy
✅ Optional model deployment

---

## 🎯 Project Objective

To build a reliable CNN-based system that can classify plant leaf images as **Healthy** or **Diseased**, demonstrating practical application of deep learning in agriculture.

---

## 📸 Screenshots

Screenshots of:

* Model accuracy output
* Streamlit prediction results

are included in the `screenshots/` folder for submission and evaluation.

---

## 📄 License

This project is developed for academic and internship evaluation purposes.

---

Made with 🌱, 🧠, and ☕
