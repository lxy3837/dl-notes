# dl-notes

Deep Learning Notes and Practice Code Repository

## Project Introduction

This repository contains my deep learning learning notes and practice code. It aims to record knowledge points, practical experiences, and code examples during the learning process. By organizing and sharing these contents, I hope to consolidate my knowledge and provide references for other students learning deep learning.

## Project Structure

```
dl-notes/
├── src/                 # Source code directory
│   ├── 1.data_preprocessing/    # Data preprocessing related files
│   │   ├── data_preprocessing.py    # Data preprocessing script
│   │   └── data_preprocessing.md    # Script documentation
│   └── 2.tensor_basics/            # Tensor basic operations related files
│       ├── tensor_basics.py        # Tensor basic operations script
│       └── tensor_basics.md        # Script documentation
├── data/                # Data directory
├── pytorch/             # PyTorch learning materials
├── tensorflow/          # TensorFlow learning materials
├── mxnet/               # MXNet learning materials
├── paddle/              # PaddlePaddle learning materials
└── README.md            # Project description
```

## Main Contents

### 1. Data Preprocessing (data_preprocessing)
- Data reading and display
- Missing value handling methods (mean fill, median fill, mode fill, etc.)
- Categorical data processing (one-hot encoding)
- Data type conversion
- Convert data to PyTorch Tensor

### 2. Tensor Basic Operations (tensor_basics)
- Create scalar tensors and 1D tensor sequences
- Basic tensor mathematical operations (addition, subtraction, multiplication, division, power)
- Tensor indexing and slicing
- Tensor shape operations

## Technology Stack

- Python 3.x
- PyTorch
- Pandas
- NumPy

## Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com/lxy3837/dl-notes.git
   cd dl-notes
   ```

2. Install dependencies:
   ```bash
   pip install pandas torch numpy
   ```

3. Run example scripts:
   ```bash
   # Run data preprocessing script
   python src/1.data_preprocessing/data_preprocessing.py
   
   # Run tensor basics script
   python src/2.tensor_basics/tensor_basics.py
   ```

## Learning Path

1. **Data Preprocessing**: Learn how to process and prepare data
2. **Tensor Basics**: Master PyTorch's basic data structures
3. **Neural Networks**: Learn to build and train neural networks
4. **Advanced Techniques**: Explore advanced deep learning concepts and techniques

## Notes Description

Each script is accompanied by detailed documentation (.md files), including:
- Detailed code explanations
- Deep analysis of function working principles
- Frequently asked questions
- Practical cases and extended applications
- Professional terminology explanations

## Contribution

Welcome to ask questions and make suggestions! If you have any improvement suggestions or want to share learning experiences, please submit Issues or Pull Requests.

## License

This project is licensed under the MIT License.

## Acknowledgments

Thanks to the "Dive into Deep Learning" course for providing learning resources and example code.