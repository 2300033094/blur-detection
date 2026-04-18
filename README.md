# 🖼️ Image Quality Assessment System (Blur Detection)

A lightweight Computer Vision project that detects and filters blurred or out-of-focus images using classical image processing techniques. Designed as a preprocessing step for large-scale image pipelines and edge-device applications.

---

## 🚀 Overview

In many real-world applications (e.g., product authentication, mobile capture systems), low-quality images can significantly degrade model performance.
This project provides an automated way to identify and filter such images before they are used in downstream tasks.

---

## 🧠 Methodology

The system uses the **Variance of Laplacian** method to estimate image sharpness:

* Convert image to grayscale
* Apply Laplacian operator (edge detection)
* Compute variance of the result
* Low variance → blurry image
* High variance → clear image

---

## ⚙️ Features

* ✅ Detects blurred and clear images
* ✅ Threshold-based classification
* ✅ Batch processing of image folders
* ✅ Automatic sorting into:

  * `/output/clear`
  * `/output/blurred`
* ✅ Optimized for real-time preprocessing pipelines

---

## 📁 Project Structure

```
blur-detection/
│── main.py
│── utils.py
│── requirements.txt
│── README.md
│── sample_images/
│── output/
│   ├── clear/
│   └── blurred/
```

---

## ▶️ Getting Started

### 1. Clone the repository

```
git clone https://github.com/2300033094/blur-detection.git
cd blur-detection
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Add images

Place your images inside:

```
sample_images/
```

### 4. Run the project

```
python main.py
```

---

## 📊 Sample Output

```
image1.jpg -> Clear | Score: 4391.11
image2.jpg -> Blurry | Score: 0.70
```

---

## 📌 Use Cases

* Image quality filtering in ML pipelines
* Mobile/edge device image capture validation
* Dataset cleaning for Computer Vision models
* Preprocessing for authentication systems

---

## 🛠️ Tech Stack

* Python
* OpenCV
* NumPy

---

## 🔮 Future Improvements

* Web interface (Flask/FastAPI) for image upload
* Deep learning-based blur detection
* Adaptive threshold tuning
* Visualization dashboard for image quality metrics

---

## 👨‍💻 Author

**Chebrolu Chaithanya Kumar**
📧 [2300033094cseh1@gmail.com](mailto:2300033094cseh1@gmail.com)
🔗 GitHub: https://github.com/2300033094
🔗 LinkedIn: https://linkedin.com/in/chebrolu-chaithanya-kumar-155471355/

---

## ⭐ If you find this useful

Give this repo a star ⭐ and feel free to contribute!
