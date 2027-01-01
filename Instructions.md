# ai-from-scratch 使用说明

在项目根目录运行命令。需要 Python 3.11 或更高版本，当前项目使用 Python 3.14。

## 安装依赖

首次使用时，若没有 .venv，先运行 `python3 -m venv .venv`。然后执行

```bash
source .venv/bin/activate
python -m pip install -e .
```

项目从 requirements.txt 读取依赖，修改后重新执行安装命令。可编辑安装只打包 commonlibs，其他示例在源码目录运行。部分模型训练和数据分析脚本需要另装相关库。

## 启动 Web 示例

```bash
python -m uvicorn web.main:app --host 127.0.0.1 --port 8000
```

打开 http://127.0.0.1:8000/docs 测试接口，或访问 http://127.0.0.1:8000/api/photos 查看照片列表。按 Ctrl+C 停止服务。
