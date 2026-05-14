<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version">
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License">
  <img src="https://img.shields.io/badge/code%20style-black-black.svg" alt="Code Style">
</p>

<p align="center">
  <a href="#-english">English</a> • 
  <a href="#-简体中文">简体中文</a> • 
  <a href="#-繁體中文">繁體中文</a>
</p>

---

# 🇬🇧 English

## 🎉 Project Introduction

**CodeShrink** is an intelligent code compression CLI tool designed to reduce token usage before sending code to LLMs (Large Language Models). 

### The Problem
When working with AI coding assistants like Claude, GPT-4, or Copilot, you often need to share large codebases. This consumes expensive tokens and can hit context limits quickly.

### Our Solution
CodeShrink intelligently removes comments, blank lines, and unnecessary whitespace while preserving code semantics - reducing token usage by **30-70%** on average!

### 🌟 Key Features

- 🗜️ **Smart Compression** - Multiple compression levels (Light, Standard, Aggressive, Maximum)
- 📊 **Token Statistics** - Accurate token counting using tiktoken
- 🌐 **Multi-Language Support** - Python, JavaScript, TypeScript, Java, Go, Rust, C/C++, Ruby, PHP, and more
- ⚡ **Fast & Lightweight** - Pure Python, no external dependencies required
- 🎯 **Semantic Preservation** - Code remains functional and readable
- 📁 **Batch Processing** - Compress entire directories at once
- 💻 **Rich CLI** - Beautiful terminal output with detailed statistics

## 🚀 Quick Start

### Requirements
- Python 3.8 or higher
- pip package manager

### Installation

```bash
# Install from PyPI (recommended)
pip install codeshrink

# Or install from source
git clone https://github.com/gitstq/codeshrink.git
cd codeshrink
pip install -e .
```

### Basic Usage

```bash
# Compress a single file
codeshrink compress my_script.py

# Compress with specific level
codeshrink compress my_script.py --level aggressive

# Save compressed output
codeshrink compress my_script.py --output compressed.py

# Compress entire directory
codeshrink batch ./src --output ./compressed_src

# Count tokens in a file
codeshrink count my_script.py

# Run interactive demo
codeshrink demo
```

## 📖 Detailed Usage Guide

### Compression Levels

| Level | Description | Typical Reduction |
|-------|-------------|-------------------|
| `light` | Removes comments only | 10-20% |
| `standard` | Comments + blank lines + whitespace | 30-50% |
| `aggressive` | Maximum whitespace reduction | 50-70% |
| `maximum` | All optimizations for token-critical scenarios | 60-80% |

### CLI Commands

```bash
# Show help
codeshrink --help

# Compress command options
codeshrink compress --help

# List supported languages
codeshrink languages

# List tokenizer encodings
codeshrink encodings
```

### Python API

```python
from codeshrink import CodeCompressor, CompressionLevel

# Create compressor
compressor = CodeCompressor(level=CompressionLevel.STANDARD)

# Compress code
result = compressor.compress("""
# This is a comment
def hello():
    '''Docstring'''
    print("Hello, World!")
    return True
""", language="python")

# Get statistics
print(f"Original tokens: {result.original_tokens}")
print(f"Compressed tokens: {result.compressed_tokens}")
print(f"Reduction: {result.reduction_percentage:.1f}%")
```

## 💡 Design Philosophy

### Why CodeShrink?

1. **Cost Reduction** - Lower API costs by reducing token usage
2. **Context Efficiency** - Fit more code within context windows
3. **Privacy** - Remove comments that might contain sensitive information
4. **Focus** - Strip away non-essential code elements

### Technical Approach

- **Language-aware parsing** - Different comment styles for each language
- **Token-accurate counting** - Uses the same tokenizers as LLMs
- **Semantic preservation** - Never modifies code logic

### Future Roadmap

- [ ] Variable name shortening (optional)
- [ ] Import optimization
- [ ] Dead code elimination
- [ ] Custom compression rules
- [ ] IDE extensions

## 📦 Build & Deploy

### Build from Source

```bash
# Install build tools
pip install build

# Build package
python -m build

# The distribution files will be in dist/
```

### Run Tests

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run with coverage
pytest --cov=codeshrink
```

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Commit Convention

We use [Conventional Commits](https://www.conventionalcommits.org/):
- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation updates
- `refactor:` Code refactoring
- `test:` Test additions/changes

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

# 🇨🇳 简体中文

## 🎉 项目介绍

**CodeShrink** 是一款智能代码压缩CLI工具，专为在将代码发送给大语言模型（LLM）之前减少Token使用量而设计。

### 解决的问题
在使用Claude、GPT-4或Copilot等AI编程助手时，经常需要分享大型代码库。这会消耗昂贵的Token，并可能快速达到上下文限制。

### 我们的解决方案
CodeShrink智能地移除注释、空行和不必要的空白字符，同时保持代码语义——平均可减少**30-70%**的Token使用量！

### 🌟 核心特性

- 🗜️ **智能压缩** - 多种压缩级别（轻度、标准、激进、最大）
- 📊 **Token统计** - 使用tiktoken精确计算Token数量
- 🌐 **多语言支持** - Python、JavaScript、TypeScript、Java、Go、Rust、C/C++、Ruby、PHP等
- ⚡ **快速轻量** - 纯Python实现，无需外部依赖
- 🎯 **语义保留** - 代码保持功能性和可读性
- 📁 **批量处理** - 一次性压缩整个目录
- 💻 **精美CLI** - 美观的终端输出和详细统计

## 🚀 快速开始

### 环境要求
- Python 3.8 或更高版本
- pip 包管理器

### 安装方式

```bash
# 从PyPI安装（推荐）
pip install codeshrink

# 或从源码安装
git clone https://github.com/gitstq/codeshrink.git
cd codeshrink
pip install -e .
```

### 基本用法

```bash
# 压缩单个文件
codeshrink compress my_script.py

# 使用指定级别压缩
codeshrink compress my_script.py --level aggressive

# 保存压缩输出
codeshrink compress my_script.py --output compressed.py

# 压缩整个目录
codeshrink batch ./src --output ./compressed_src

# 统计文件Token数
codeshrink count my_script.py

# 运行交互式演示
codeshrink demo
```

## 📖 详细使用指南

### 压缩级别说明

| 级别 | 描述 | 典型压缩率 |
|------|------|-----------|
| `light` | 仅移除注释 | 10-20% |
| `standard` | 注释 + 空行 + 空白字符 | 30-50% |
| `aggressive` | 最大程度减少空白 | 50-70% |
| `maximum` | 所有优化，适用于Token关键场景 | 60-80% |

### CLI命令

```bash
# 显示帮助
codeshrink --help

# 压缩命令选项
codeshrink compress --help

# 列出支持的语言
codeshrink languages

# 列出分词器编码
codeshrink encodings
```

### Python API

```python
from codeshrink import CodeCompressor, CompressionLevel

# 创建压缩器
compressor = CodeCompressor(level=CompressionLevel.STANDARD)

# 压缩代码
result = compressor.compress("""
# 这是一个注释
def hello():
    '''文档字符串'''
    print("Hello, World!")
    return True
""", language="python")

# 获取统计信息
print(f"原始Token数: {result.original_tokens}")
print(f"压缩后Token数: {result.compressed_tokens}")
print(f"压缩率: {result.reduction_percentage:.1f}%")
```

## 💡 设计思路

### 为什么选择CodeShrink？

1. **降低成本** - 通过减少Token使用量降低API调用成本
2. **提高效率** - 在上下文窗口中容纳更多代码
3. **隐私保护** - 移除可能包含敏感信息的注释
4. **聚焦核心** - 剥离非必要的代码元素

### 技术方案

- **语言感知解析** - 针对每种语言的不同注释风格
- **精确Token计算** - 使用与LLM相同的分词器
- **语义保留** - 永不修改代码逻辑

### 后续规划

- [ ] 变量名缩短（可选）
- [ ] 导入语句优化
- [ ] 死代码消除
- [ ] 自定义压缩规则
- [ ] IDE扩展插件

## 📦 打包与部署

### 从源码构建

```bash
# 安装构建工具
pip install build

# 构建包
python -m build

# 分发文件将在 dist/ 目录中
```

### 运行测试

```bash
# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 运行测试并生成覆盖率报告
pytest --cov=codeshrink
```

## 🤝 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. Fork本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建Pull Request

### 提交规范

我们使用[约定式提交](https://www.conventionalcommits.org/zh-hans/)：
- `feat:` 新功能
- `fix:` 错误修复
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关

## 📄 开源协议

本项目采用MIT协议开源 - 详见[LICENSE](LICENSE)文件。

---

# 🇹🇼 繁體中文

## 🎉 專案介紹

**CodeShrink** 是一款智慧程式碼壓縮CLI工具，專為在將程式碼發送給大型語言模型（LLM）之前減少Token使用量而設計。

### 解決的問題
在使用Claude、GPT-4或Copilot等AI程式設計助手時，經常需要分享大型程式庫。這會消耗昂貴的Token，並可能快速達到上下文限制。

### 我們的解決方案
CodeShrink智慧地移除註解、空行和不必要的空白字元，同時保持程式碼語義——平均可減少**30-70%**的Token使用量！

### 🌟 核心特性

- 🗜️ **智慧壓縮** - 多種壓縮級別（輕度、標準、激進、最大）
- 📊 **Token統計** - 使用tiktoken精確計算Token數量
- 🌐 **多語言支援** - Python、JavaScript、TypeScript、Java、Go、Rust、C/C++、Ruby、PHP等
- ⚡ **快速輕量** - 純Python實現，無需外部依賴
- 🎯 **語義保留** - 程式碼保持功能性和可讀性
- 📁 **批次處理** - 一次性壓縮整個目錄
- 💻 **精美CLI** - 美觀的終端輸出和詳細統計

## 🚀 快速開始

### 環境要求
- Python 3.8 或更高版本
- pip 套件管理器

### 安裝方式

```bash
# 從PyPI安裝（推薦）
pip install codeshrink

# 或從原始碼安裝
git clone https://github.com/gitstq/codeshrink.git
cd codeshrink
pip install -e .
```

### 基本用法

```bash
# 壓縮單一檔案
codeshrink compress my_script.py

# 使用指定級別壓縮
codeshrink compress my_script.py --level aggressive

# 儲存壓縮輸出
codeshrink compress my_script.py --output compressed.py

# 壓縮整個目錄
codeshrink batch ./src --output ./compressed_src

# 統計檔案Token數
codeshrink count my_script.py

# 執行互動式示範
codeshrink demo
```

## 📖 詳細使用指南

### 壓縮級別說明

| 級別 | 描述 | 典型壓縮率 |
|------|------|-----------|
| `light` | 僅移除註解 | 10-20% |
| `standard` | 註解 + 空行 + 空白字元 | 30-50% |
| `aggressive` | 最大程度減少空白 | 50-70% |
| `maximum` | 所有最佳化，適用於Token關鍵場景 | 60-80% |

### CLI命令

```bash
# 顯示說明
codeshrink --help

# 壓縮命令選項
codeshrink compress --help

# 列出支援的語言
codeshrink languages

# 列出分詞器編碼
codeshrink encodings
```

### Python API

```python
from codeshrink import CodeCompressor, CompressionLevel

# 建立壓縮器
compressor = CodeCompressor(level=CompressionLevel.STANDARD)

# 壓縮程式碼
result = compressor.compress("""
# 這是一個註解
def hello():
    '''文件字串'''
    print("Hello, World!")
    return True
""", language="python")

# 取得統計資訊
print(f"原始Token數: {result.original_tokens}")
print(f"壓縮後Token數: {result.compressed_tokens}")
print(f"壓縮率: {result.reduction_percentage:.1f}%")
```

## 💡 設計思路

### 為什麼選擇CodeShrink？

1. **降低成本** - 透過減少Token使用量降低API呼叫成本
2. **提高效率** - 在上下文視窗中容納更多程式碼
3. **隱私保護** - 移除可能包含敏感資訊的註解
4. **聚焦核心** - 剝離非必要的程式碼元素

### 技術方案

- **語言感知解析** - 針對每種語言的不同註解風格
- **精確Token計算** - 使用與LLM相同的分詞器
- **語義保留** - 永不修改程式碼邏輯

### 後續規劃

- [ ] 變數名縮短（可選）
- [ ] 匯入語句最佳化
- [ ] 死程式碼消除
- [ ] 自訂壓縮規則
- [ ] IDE擴充套件

## 📦 打包與部署

### 從原始碼建置

```bash
# 安裝建置工具
pip install build

# 建置套件
python -m build

# 分發檔案將在 dist/ 目錄中
```

### 執行測試

```bash
# 安裝開發依賴
pip install -e ".[dev]"

# 執行測試
pytest

# 執行測試並產生覆蓋率報告
pytest --cov=codeshrink
```

## 🤝 貢獻指南

歡迎貢獻程式碼！請遵循以下步驟：

1. Fork本儲存庫
2. 建立功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交變更 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 建立Pull Request

### 提交規範

我們使用[約定式提交](https://www.conventionalcommits.org/zh-hant/)：
- `feat:` 新功能
- `fix:` 錯誤修復
- `docs:` 文件更新
- `refactor:` 程式碼重構
- `test:` 測試相關

## 📄 開源授權

本專案採用MIT授權條款開源 - 詳見[LICENSE](LICENSE)檔案。

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
