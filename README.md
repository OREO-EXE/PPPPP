# EdgeSight AI

**Edge-AI powered mini-drone and stationary vision system for real-time environmental perception and intelligent decision support.**

![PyPI - Python Version](https://img.shields.io/badge/python-3.9%2B-blue)
![Platform](https://img.shields.io/badge/platform-Raspberry%20Pi%204-red)
![Status](https://img.shields.io/badge/status-Alpha-yellow)

## 📖 Overview

EdgeSight AI is a comprehensive edge computing solution designed to run on resource-constrained devices like the Raspberry Pi 4. It combines lightweight computer vision (MobileNetV2) with a Small Language Model (Phi-4) to not only detect events (like fire, smoke, or obstacles) but also *reason* about them and provide explainable outputs.

**Key Features:**

* **Real-time Inference:** Optimized for ARM CPUS using TensorFlow Lite.
* **Edge Reasoning:** Uses quantized SLMs to provide context-aware decisions without cloud dependency.
* **Offline Capable:** Fully functional without internet access.
* **Dual Mode:** Supports both stationary monitoring and mini-drone deployment.

## 🚀 Getting Started

### Prerequisites

* **Hardware:**
  * Raspberry Pi 4 (4GB or 8GB RAM recommended)
  * Raspberry Pi Camera Module v2 or HQ Camera
  * MicroSD Card (32GB+ recommended)
* **OS:** Raspberry Pi OS (64-bit) or Ubuntu Server 20.04+ (ARM64)

### Installation

1. **Clone the Repository:**

    ```bash
    git clone <repository_url>
    cd blind-people-helper
    ```

2. **Set Up a Virtual Environment (Recommended):**

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3. **Install Dependencies:**

    ```bash
    pip install --upgrade pip
    pip install -r requirements.txt
    ```

### Configuration

Edit `config/settings.yaml` to configure your system preferences, camera settings, and model paths.

```yaml
vision:
  model_path: "data/models/mobilenet_v2.tflite"
  confidence_threshold: 0.6
```

## 📊 Data & Models

To build your own custom models for EdgeSight AI, you will need high-quality datasets. Below are recommended sources for the target use cases.

### 1. Fire & Smoke Detection

For training the vision module to detect hazardous events.

* **D-Fire Dataset (GitHub):** High-quality dataset with over 21,000 images of fire and smoke in YOLO format. [Link](https://github.com/gengyanlei/fire-detect-yolov4)
* **Fire & Smoke Dataset (Kaggle):** 7,000+ verified images from urban and rural scenes. [Link to Kaggle](https://www.kaggle.com/datasets/dataclusterlabs/fire-and-smoke-dataset)
* **FASDD:** Extensive dataset with over 122,000 samples including UAV perspectives. [Link](https://www.scidb.cn/en/detail?dataSetId=720626420536967168)

### 2. Indoor Obstacle Avoidance

For drone navigation and safety.

* **Obstacle Detection & Avoidance (ODA) Dataset:** specifically for MAVs in indoor environments. [Link to TU Delft](https://data.4tu.nl/articles/dataset/Obstacle_Detection_Avoidance_ODA_Dataset_for_Drones/12683453)
* **AirSim Drone Object Detection:** Synthetic dataset for safe training. [Link to Kaggle](https://www.kaggle.com/datasets/intelecai/droneflight-obs-avoidance)

### 3. Human Detection

* **INRIA Person Dataset:** Classic dataset for human detection. [Link](http://pascal.inrialpes.fr/data/human/)
* **COCO Dataset:** Use the 'person' class from the MS COCO dataset. [Link](https://cocodataset.org/)

### Model Preparation

* **Vision:** Convert your trained models to TensorFlow Lite (`.tflite`) format for optimal performance on Raspberry Pi.
* **Reasoning:** Use GGUF quantized versions of Phi-4 to fit within the RAM constraints of the Pi.

## 🏃 Usage

To start the main application loop:

```bash
python3 src/core/main.py
```

*Note: Ensure your `config/settings.yaml` points to valid model files in the `data/models/` directory.*

## 📂 Project Structure

* `config/`: Configuration files (YAML).
* `data/`: Directory for models, logs, and captured images.
* `src/`: Main source code.
  * `core/`: System orchestration.
  * `vision/`: Camera handling and TFLite inference.
  * `reasoning/`: Interfaces for the Phi-4 SLM.
  * `sensors/`: Hardware sensor integration code.
* `scripts/`: Helper scripts for setup and maintenance.
* `tests/`: Unit and integration tests.

## 🤝 Contributing

Contributions are welcome! Please examine the `implementation_plan.md` for the current roadmap and submit Pull Requests.

## 📜 License

[MIT License](LICENSE)
