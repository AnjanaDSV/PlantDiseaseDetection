# Plant Disease Detection

A CNN-based tomato leaf disease detection system that classifies leaf images into four categories: Healthy, Bacterial Spot, Yellow Leaf Curl Virus, and Late Blight.

## Project Structure

```
PlantDiseaseDetection/
├── src/
│   ├── train.py        # CNN model training script
│   └── app.py          # Tkinter GUI for disease detection
├── train/
│   └── train/          # Training images (h_*, b_*, v_*, l_* prefixes)
├── test/
│   └── test/           # Test images (h_*, b_*, v_*, l_* prefixes)
├── models/             # Saved model weights and processed data
├── testpicture/        # Temporary folder for GUI image analysis
├── requirements.txt
└── README.md
```

## Dataset

Images sourced from the [PlantVillage Dataset](https://github.com/spMohanty/PlantVillage-Dataset), organized into four tomato disease classes:

| Prefix | Class | Images (Train / Test) |
|--------|-------|----------------------|
| `h_`   | Healthy | 1272 / 160 |
| `b_`   | Bacterial Spot | 1701 / 214 |
| `v_`   | Yellow Leaf Curl Virus | 2566 / 322 |
| `l_`   | Late Blight | 1527 / 192 |

## Setup

```bash
pip install -r requirements.txt
```

> **Note:** Requires Python 3.6–3.7 for TFLearn/TensorFlow 1.x compatibility.

## Usage

### Train the Model

Run from the project root:

```bash
python src/train.py
```

The trained model will be saved to `models/`.

### Run the GUI App

```bash
python src/app.py
```

Select a leaf image when prompted. The app will display the disease classification and recommended remedies.

## Disease Classes & Remedies

- **Healthy** — No action needed
- **Bacterial Spot** — Discard infected plants, rotate crops, apply copper fungicides
- **Yellow Leaf Curl Virus** — Use sticky yellow traps, apply insecticides at seedling stage
- **Late Blight** — Remove infected leaves, apply copper spray or chlorothalonil fungicide

## Model Architecture

Five convolutional layers (32→64→128→32→64 filters) with max pooling, followed by a fully connected layer (1024 units, dropout 0.8) and softmax output over 4 classes. Trained with Adam optimizer at learning rate 1e-3.
