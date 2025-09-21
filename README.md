# SecureVault 🔐 | 银行级文件加密工具

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Security](https://img.shields.io/badge/Security-AES--256-red.svg)]()
[![GUI](https://img.shields.io/badge/GUI-Tkinter-orange.svg)]()

**English** | [中文](#中文版本)

---

## 🛡️ Overview

**SecureVault** is a bank-grade file encryption tool that provides military-level security for your sensitive files. Built with Python and featuring an intuitive GUI, it uses AES-256-CBC encryption with PBKDF2-SHA256 key derivation to ensure maximum security.

### ✨ Key Features

- 🔒 **Bank-Grade Security**: AES-256-CBC encryption algorithm
- 🔑 **Advanced Key Derivation**: PBKDF2-SHA256 with random salt
- 🎯 **User-Friendly GUI**: Intuitive graphical interface built with Tkinter
- 🛡️ **Password Strength Validation**: Real-time password security assessment
- 📁 **Universal File Support**: Encrypt any file type
- 🔐 **Secure Random Generation**: Cryptographically secure salt and IV generation
- ⚡ **Fast Performance**: Optimized encryption/decryption process

## 🚀 Quick Start

### Prerequisites

```bash
python >= 3.7
pip install cryptography
```

### Installation

1. Clone the repository:
```bash
git clone https://github.com/xinbai/SecureVault.git
cd SecureVault
```

2. Install dependencies:
```bash
pip install cryptography
```

3. Run the application:
```bash
python gui_encryptor.py
```

## 📖 Usage

### GUI Mode (Recommended)

1. **Launch the application**: `python gui_encryptor.py`
2. **Select a file**: Click "Select File" button
3. **Enter password**: Input a strong password (8+ characters recommended)
4. **Encrypt/Decrypt**: Click the respective button
5. **Done**: Your file is now secured!

### Command Line Mode

```python
from file_encryptor import FileEncryptor

encryptor = FileEncryptor()

# Encrypt a file
result = encryptor.encrypt_file('document.pdf', 'your_strong_password')
if result['success']:
    print(f"File encrypted: {result['output_file']}")

# Decrypt a file
result = encryptor.decrypt_file('document.pdf.encrypted', 'your_strong_password')
if result['success']:
    print(f"File decrypted: {result['output_file']}")
```

## 🔧 Technical Specifications

| Component | Specification |
|-----------|---------------|
| **Encryption Algorithm** | AES-256-CBC |
| **Key Derivation** | PBKDF2-SHA256 (100,000 iterations) |
| **Salt Length** | 32 bytes (cryptographically random) |
| **IV Length** | 16 bytes (cryptographically random) |
| **Padding** | PKCS7 |
| **File Format** | JSON header + encrypted data |

## 🛡️ Security Features

- **Zero Knowledge**: Passwords are never stored or logged
- **Salt Protection**: Each encryption uses a unique random salt
- **IV Randomization**: Fresh initialization vector for every encryption
- **Memory Safety**: Sensitive data cleared from memory after use
- **Tamper Detection**: File integrity verification

## 📁 Project Structure

```
SecureVault/
├── file_encryptor.py    # Core encryption engine
├── gui_encryptor.py     # Graphical user interface
└── README.md           # This file
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**xinbai** - *Initial work* - September 31, 2025

## ⚠️ Disclaimer

- **Password Recovery**: Lost passwords cannot be recovered. Keep them safe!
- **Backup**: Always backup important files before encryption
- **Security**: Use strong, unique passwords for maximum security

---

# 中文版本

## 🛡️ 项目简介

**SecureVault（安全保险库）** 是一款银行级文件加密工具，为您的敏感文件提供军用级安全保护。采用Python开发，配备直观的图形界面，使用AES-256-CBC加密算法和PBKDF2-SHA256密钥派生函数，确保最高级别的安全性。

### ✨ 核心特性

- 🔒 **银行级安全**: AES-256-CBC加密算法
- 🔑 **高级密钥派生**: PBKDF2-SHA256随机盐值
- 🎯 **用户友好界面**: 基于Tkinter的直观图形界面
- 🛡️ **密码强度验证**: 实时密码安全性评估
- 📁 **通用文件支持**: 加密任意类型文件
- 🔐 **安全随机生成**: 密码学安全的盐值和IV生成
- ⚡ **高性能**: 优化的加密/解密过程

## 🚀 快速开始

### 系统要求

```bash
python >= 3.7
pip install cryptography
```

### 安装步骤

1. 克隆仓库:
```bash
git clone https://github.com/xinbai/SecureVault.git
cd SecureVault
```

2. 安装依赖:
```bash
pip install cryptography
```

3. 运行应用:
```bash
python gui_encryptor.py
```

## 📖 使用方法

### 图形界面模式（推荐）

1. **启动应用**: `python gui_encryptor.py`
2. **选择文件**: 点击"选择文件"按钮
3. **输入密码**: 输入强密码（建议8位以上）
4. **加密/解密**: 点击相应按钮
5. **完成**: 您的文件现在已安全加密！

### 命令行模式

```python
from file_encryptor import FileEncryptor

encryptor = FileEncryptor()

# 加密文件
result = encryptor.encrypt_file('document.pdf', 'your_strong_password')
if result['success']:
    print(f"文件已加密: {result['output_file']}")

# 解密文件
result = encryptor.decrypt_file('document.pdf.encrypted', 'your_strong_password')
if result['success']:
    print(f"文件已解密: {result['output_file']}")
```

## 🔧 技术规格

| 组件 | 规格 |
|------|------|
| **加密算法** | AES-256-CBC |
| **密钥派生** | PBKDF2-SHA256 (100,000次迭代) |
| **盐值长度** | 32字节（密码学随机） |
| **IV长度** | 16字节（密码学随机） |
| **填充方式** | PKCS7 |
| **文件格式** | JSON头部 + 加密数据 |

## 🛡️ 安全特性

- **零知识**: 密码永不存储或记录
- **盐值保护**: 每次加密使用唯一随机盐值
- **IV随机化**: 每次加密使用新的初始化向量
- **内存安全**: 使用后清除内存中的敏感数据
- **篡改检测**: 文件完整性验证

## 📁 项目结构

```
SecureVault/
├── file_encryptor.py    # 核心加密引擎
├── gui_encryptor.py     # 图形用户界面
└── README.md           # 说明文档
```

## 🤝 贡献

欢迎贡献代码！请随时提交Pull Request。

## 📄 许可证

本项目采用MIT许可证 - 详见[LICENSE](LICENSE)文件。

## 👨‍💻 作者

**xinbai** - *初始开发* - 2025年9月31日

## ⚠️ 免责声明

- **密码恢复**: 丢失的密码无法恢复，请妥善保管！
- **备份**: 加密前请务必备份重要文件
- **安全**: 使用强密码以获得最大安全性

---

*Built with ❤️ by xinbai*