基于 RQAlpha 的 A 股量化交易策略回测框架。

## 📋 项目简介

本项目使用 RQAlpha 量化交易框架进行 A 股市场的策略研究与回测，支持多种交易策略的开发和测试。

## 🚀 快速开始

### 环境要求

- Python >= 3.11
- uv (Python 包管理工具)

### 安装步骤

1. **克隆项目**
```bash
git clone https://github.com/xxmuyou/rquant.git
cd rqalphas
```

2. **创建虚拟环境**
```bash
uv venv --python 3.11
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\Activate.ps1 # powershell
.venv\Scripts\activate.bat  # Windows CMD

```

3. **安装依赖**
```bash
uv sync
```

或手动安装：
```bash
uv pip install -r pyproject.toml
```

运行指令
```
uv run python main.py
```