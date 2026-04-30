# 终端流式智能对话

这是一个使用 Python 调用 DeepSeek API 实现的终端流式对话程序。

## 运行方式

1. 创建并激活虚拟环境

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. 安装依赖

```bash
pip install -r requirements.txt
```

3. 配置 API Key

```bash
$env:DEEPSEEK_API_KEY="你的key"
```

或创建 `.env` 文件（参考 `.env.example`）。

4. 运行程序

```bash
python main.py
```

输入 `exit`、`quit` 或 `q` 可退出程序。
