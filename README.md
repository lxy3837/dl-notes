# dl-notes

深度学习学习笔记与实践代码仓库

## 📚 项目介绍

本仓库是我的深度学习学习笔记和实践代码集合，旨在记录学习过程中的知识点、实践经验和代码示例。通过整理和分享这些内容，希望能够帮助自己巩固知识，同时也为其他学习深度学习的同学提供参考。

## 📁 项目结构

```
dl-notes/
├── src/                 # 源码目录
│   ├── 1.data_preprocessing/    # 数据预处理相关文件
│   │   ├── data_preprocessing.py    # 数据预处理脚本
│   │   └── data_preprocessing.md    # 脚本说明文档
│   └── 2.tensor_basics/            # Tensor基础操作相关文件
│       ├── tensor_basics.py        # Tensor基础操作脚本
│       └── tensor_basics.md        # 脚本说明文档
├── data/                # 数据目录
├── pytorch/             # PyTorch学习资料
├── tensorflow/          # TensorFlow学习资料
├── mxnet/               # MXNet学习资料
├── paddle/              # PaddlePaddle学习资料
└── README.md            # 项目说明
```

## ✨ 主要内容

### 1. 数据预处理 (data_preprocessing)
- 数据读取和展示
- 缺失值处理方法（均值填充、中位数填充、众数填充等）
- 分类型数据处理（独热编码）
- 数据类型转换
- 将数据转换为PyTorch Tensor

### 2. Tensor基础操作 (tensor_basics)
- 创建标量Tensor和一维Tensor序列
- Tensor基本数学运算（加减乘除、幂运算）
- Tensor的索引和切片
- Tensor的形状操作

## 🛠️ 技术栈

- Python 3.x
- PyTorch
- Pandas
- NumPy

## 🚀 快速开始

1. 克隆仓库：
   ```bash
   git clone https://github.com/lxy3837/dl-notes.git
   cd dl-notes
   ```

2. 安装依赖：
   ```bash
   pip install pandas torch numpy
   ```

3. 运行示例脚本：
   ```bash
   # 运行数据预处理脚本
   python src/1.data_preprocessing/data_preprocessing.py
   
   # 运行Tensor基础操作脚本
   python src/2.tensor_basics/tensor_basics.py
   ```

## 📖 学习路径

1. **数据预处理**：学习如何处理和准备数据
2. **Tensor基础**：掌握PyTorch的基本数据结构
3. **神经网络**：学习构建和训练神经网络
4. **高级技术**：探索深度学习的高级概念和技术

## 📝 笔记说明

每个脚本都配有详细的说明文档（.md文件），包含：
- 代码详细解释
- 函数工作原理深度解析
- 常见问题解答
- 实战案例和扩展应用
- 专业名词解释

## 🤝 贡献

欢迎提出问题和建议！如果你有任何改进意见或想要分享学习经验，欢迎提交Issue或Pull Request。

## 📄 许可证

本项目采用 MIT 许可证。

## 🌟 致谢

感谢《动手学深度学习》（Dive into Deep Learning）课程提供的学习资源和示例代码。