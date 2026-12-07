# CIFAR-10 Image Classification

**Module:** PUSL3123 - AI and Machine Learning

**Coursework:** Assessment 1

## 1. Project Overview

This project explores deep learning techniques for image classification using the CIFAR-10 dataset and PyTorch. The main objective is to develop and compare Multi-Layer Perceptron (MLP) and Convolutional Neural Network (CNN) models. It also investigates the impact of regularisation techniques, including dropout and data augmentation, and evaluates how changes in model width and depth affect classification accuracy, generalisation and model complexity.

The project consists of four exercises:

- Exercise 1: Multi-Layer Perceptron (MLP)
- Exercise 2: Convolutional Neural Network (CNN)
- Exercise 3: Regularisation and Generalisation
- Exercise 4: Effect of Model Width and Depth

## 2. Dataset Description

| Property | Description |
|---|---|
| Dataset | CIFAR-10 |
| Total Images | 60,000 |
| Image Size | 32 x 32 pixels |
| Colour Channels | 3 (RGB) |
| Number of Classes | 10 |
| Training Samples | 45,000 |
| Validation Samples | 5,000 |
| Testing Samples | 10,000 |

## 3. Group Members and Contributions

| Group Member | Student ID | Role | Assigned Exercise |
|---|---|---|---|
| Alawala Jyarathna | 10965398 | Group Leader | Exercise 1 - MLP, Project Coordination and Final Integration |
| H.A.S.R. Habaragoda | 10965385 | Group Member | Exercise 2 - CNN |
| Amarasinghe Santhusa | 10965547 | Group Member | Exercise 3 - Regularisation |
| KGK Tharuka | 10965576 | Group Member | Exercise 4 - Width and Depth |

## 4. Project Structure

```text
AIML_Project/
├── Exercise_1_MLP.ipynb
├── Exercise_2_CNN.ipynb
├── Exercise_3_Regularisation.ipynb
├── Exercise_4_Width_Depth.ipynb
├── exercise4_comparison_plots.png
├── exercise4_training_curves.png
├── exercise4_width_depth_results.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. Technologies and Libraries

| Technology / Library | Purpose |
|---|---|
| Python 3.12 | Programming language |
| PyTorch | Neural network development and training |
| Torchvision | Dataset loading and image transformations |
| NumPy | Numerical operations |
| Pandas | Experimental results and tables |
| Matplotlib | Data visualisation and graphs |
| Jupyter Notebook | Interactive experiments |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control and collaboration |

## 6. Installation and Setup

> **Note:** If you are using the submitted ZIP file, extract it and open the project folder in Visual Studio Code. Skip Section 6.1 and proceed directly to Section 6.2. Cloning the GitHub repository is not required.

### 6.1 Clone the Repository

```bash
git clone https://github.com/eshh04/AIML_Project.git
cd AIML_Project
```

### 6.2 Create a Virtual Environment

```powershell
python -m venv .venv
```

### 6.3 Activate the Virtual Environment (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 6.4 Install Required Libraries

```powershell
python -m pip install -r requirements.txt
```

### 6.5 Configure Visual Studio Code

Install the following VS Code extensions:

- Python
- Jupyter

Select the Python interpreter from the `.venv` virtual environment.

## 7. How to Run the Notebooks

> **Note:** The CIFAR-10 dataset is automatically downloaded when a notebook is executed for the first time if the dataset is not already available locally. An active internet connection is required for the initial download.

1. Open the AIML_Project folder in Visual Studio Code.
2. Activate the virtual environment.
3. Open the required Jupyter Notebook.
4. Select the `.venv` Python kernel.
5. Restart the kernel and select Run All.
6. Wait until the training and evaluation are completed.
7. View the experimental results, tables and graphs.

### Recommended Execution Order

1. Exercise_1_MLP.ipynb
2. Exercise_2_CNN.ipynb
3. Exercise_3_Regularisation.ipynb
4. Exercise_4_Width_Depth.ipynb

## 8. Experimental Configuration

| Hyperparameter / Setting | Value |
|---|---|
| Random Seed | 42 |
| Batch Size | 64 |
| Number of Epochs | 15 |
| Learning Rate | 0.001 |
| Optimizer | Adam |
| Loss Function | CrossEntropyLoss |
| Baseline Preprocessing | ToTensor |
| Number of Classes | 10 |
| Training Samples | 45,000 |
| Validation Samples | 5,000 |
| Testing Samples | 10,000 |
| Training Shuffle | True |
| Validation Shuffle | False |
| Testing Shuffle | False |
| Number of Workers | 0 |

## 9. Experimental Results

### 9.1 Exercise 1 and Exercise 2 - Model Comparison

| Metric | MLP | CNN |
|---|---:|---:|
| Training Accuracy | 50.83% | 79.11% |
| Validation Accuracy | 47.56% | 70.04% |
| Test Accuracy | 48.63% | 69.42% |
| Training Loss | 1.3795 | 0.6021 |
| Validation Loss | 1.4675 | 0.9097 |
| Test Loss | 1.4627 | 0.9300 |
| Trainable Parameters | 402,250 | 60,362 |

### 9.2 Exercise 3 - Regularisation

| Model | Test Accuracy |
|---|---:|
| Baseline CNN | 69.63% |
| CNN with Dropout | 71.62% |
| CNN with Data Augmentation | 72.05% |

### 9.3 Exercise 4 - Width and Depth

| Model | Trainable Parameters | Best Validation Accuracy | Test Accuracy |
|---|---:|---:|---:|
| Width Narrow (16-32) | 268,650 | 69.58% | 68.22% |
| Width Baseline (32-64) | 545,098 | 69.92% | 69.61% |
| Width Wide (64-128) | 1,125,642 | 72.28% | 69.85% |
| Depth 2 Conv | 545,098 | 69.50% | 69.06% |
| Depth 3 Conv | 188,810 | 72.70% | 72.14% |
| Depth 4 Conv | 225,738 | 72.88% | 70.97% |

## 10. Conclusion

The experimental results demonstrate that CNN models perform better than MLP models in CIFAR-10 image classification. Regularisation techniques, particularly data augmentation and dropout, improved test accuracy and generalisation. The width and depth experiments showed that increasing model complexity does not always lead to better performance. Among the evaluated models, the three-convolutional-layer CNN achieved the highest test accuracy of 72.14%. Overall, these experiments highlight the importance of selecting an appropriate model architecture and regularisation techniques to balance classification performance and model complexity.

## 11. References

- [CIFAR-10 Dataset](https://www.cs.toronto.edu/~kriz/cifar.html)
- [PyTorch Documentation](https://pytorch.org/docs/stable/)
- [Torchvision Documentation](https://docs.pytorch.org/vision/stable/)
- PUSL3123 - AI and Machine Learning Lecture Materials.
- PUSL3123 - Lab_04_MNIST_MLP.ipynb.
- PUSL3123 - Lab_05_MNIST_CNN.ipynb. 