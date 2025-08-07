# vLLM CogAgent 多模态交互客户端

本项目提供了与通过vLLM部署的CogAgent多模态模型进行交互的Python客户端代码。

## 📋 功能特性

- ✅ **文本对话**: 支持纯文本的AI对话
- ✅ **图片分析**: 上传图片进行内容分析和描述
- ✅ **OCR识别**: 识别和提取图片中的文字内容
- ✅ **流式输出**: 支持实时流式响应
- ✅ **批量处理**: 批量处理多张图片
- ✅ **多种参数**: 支持温度、最大token数等参数调节
- ✅ **错误处理**: 完善的异常处理和日志记录

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动vLLM服务器

确保你的CogAgent模型已经通过vLLM部署并运行：

```bash
# 示例启动命令（根据你的实际情况调整）
vllm serve your_cogagent_model_path \
    --host 0.0.0.0 \
    --port 8000 \
    --served-model-name cogagent
```

### 3. 基础使用

```python
from vllm_cogagent_client import VLLMCogAgentClient

# 创建客户端
client = VLLMCogAgentClient(
    base_url="http://localhost:8000",
    model_name="cogagent"
)

# 文本对话
response = client.simple_chat("你好，请介绍一下你自己。")
print(response)

# 图片分析
result = client.analyze_image("example.jpg", "请描述这张图片的内容。")
print(result)
```

## 📖 详细使用说明

### VLLMCogAgentClient 类

主要的客户端类，提供了与CogAgent模型交互的所有功能。

#### 初始化参数

```python
client = VLLMCogAgentClient(
    base_url="http://localhost:8000",  # vLLM服务器地址
    model_name="cogagent"              # 模型名称
)
```

#### 主要方法

##### 1. `simple_chat(text_prompt, **kwargs)`

进行简单的文本对话。

```python
response = client.simple_chat(
    "解释什么是人工智能",
    temperature=0.7,
    max_tokens=512
)
```

##### 2. `analyze_image(image_path, question)`

分析图片内容。

```python
result = client.analyze_image(
    "photo.jpg",
    "图片中有哪些物体？"
)
```

##### 3. `chat_with_image(text_prompt, image_path, **kwargs)`

进行多模态对话（文本+图片）。

```python
response = client.chat_with_image(
    "分析这张图片中的文字内容",
    image_path="document.png",
    temperature=0.3,
    max_tokens=1024
)
```

##### 4. 流式对话

```python
stream_response = client.chat_with_image(
    "写一首诗",
    stream=True
)

for chunk in stream_response:
    if 'choices' in chunk and chunk['choices']:
        delta = chunk['choices'][0].get('delta', {})
        if 'content' in delta:
            print(delta['content'], end='', flush=True)
```

#### 参数说明

- `temperature`: 控制输出的随机性 (0.0-1.0)
  - 0.0: 确定性输出
  - 1.0: 最大随机性
- `max_tokens`: 最大输出token数
- `stream`: 是否使用流式输出

### 支持的图片格式

- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)
- WebP (.webp)

## 🔧 配置说明

### 服务器配置

在使用客户端之前，请确保：

1. **vLLM服务正在运行**
2. **端口配置正确** (默认8000)
3. **模型已正确加载**
4. **防火墙允许访问**

### 客户端配置

修改以下配置以适应你的环境：

```python
# 在 vllm_cogagent_client.py 或使用时配置
BASE_URL = "http://your-server:8000"  # 你的vLLM服务器地址
MODEL_NAME = "your-model-name"        # 你的模型名称
```

## 📝 使用示例

### 示例1: 基础文本对话

```python
from vllm_cogagent_client import VLLMCogAgentClient

client = VLLMCogAgentClient()

questions = [
    "你是什么模型？",
    "请解释量子计算",
    "推荐3本编程书籍"
]

for question in questions:
    response = client.simple_chat(question)
    print(f"Q: {question}")
    print(f"A: {response}\n")
```

### 示例2: 图片内容分析

```python
# 分析单张图片
result = client.analyze_image(
    "photo.jpg",
    "请详细描述这张图片，包括场景、物体和颜色。"
)
print(result)

# OCR文字识别
text = client.analyze_image(
    "document.png",
    "请识别并提取图片中的所有文字内容。"
)
print(text)
```

### 示例3: 批量处理

```python
from pathlib import Path

image_dir = Path("images")
for image_file in image_dir.glob("*.jpg"):
    result = client.analyze_image(
        image_file,
        "简要描述图片内容（1-2句话）"
    )
    print(f"{image_file.name}: {result}")
```

### 示例4: 运行完整示例

```bash
# 运行基础示例
python vllm_cogagent_client.py

# 运行完整示例集
python cogagent_examples.py
```

## 🔍 故障排除

### 常见问题

#### 1. 连接失败

**错误**: `无法连接到vLLM服务器`

**解决方案**:
- 检查vLLM服务是否正在运行
- 验证服务器地址和端口
- 检查防火墙设置
- 确认模型已正确加载

#### 2. 图片处理失败

**错误**: `编码图片失败`

**解决方案**:
- 确认图片文件存在
- 检查图片格式是否支持
- 验证文件权限
- 尝试使用绝对路径

#### 3. 响应格式异常

**错误**: `响应格式异常`

**解决方案**:
- 检查模型名称是否正确
- 验证vLLM服务器版本兼容性
- 查看服务器日志

### 日志配置

启用详细日志以便调试：

```python
import logging

logging.basicConfig(level=logging.DEBUG)
```

## 🛠️ 高级用法

### 自定义请求头

```python
import requests

# 如果需要自定义请求头或认证
headers = {
    "Authorization": "Bearer your-token",
    "Custom-Header": "value"
}

# 可以修改客户端代码以支持自定义headers
```

### 异步操作

虽然当前实现是同步的，但你可以使用线程池来实现并发：

```python
from concurrent.futures import ThreadPoolExecutor

def process_image(image_path):
    return client.analyze_image(image_path, "描述图片")

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(process_image, image_paths))
```

## 📚 API参考

### 完整的方法列表

| 方法 | 描述 | 参数 |
|------|------|------|
| `simple_chat()` | 文本对话 | text_prompt, **kwargs |
| `analyze_image()` | 图片分析 | image_path, question |
| `chat_with_image()` | 多模态对话 | text_prompt, image_path, **kwargs |
| `encode_image_to_base64()` | 图片编码 | image_path |
| `check_health()` | 健康检查 | 无 |

### 响应格式

标准响应格式：
```json
{
    "choices": [
        {
            "message": {
                "content": "模型回复的内容"
            }
        }
    ],
    "usage": {
        "prompt_tokens": 123,
        "completion_tokens": 456
    }
}
```

## 🤝 贡献

欢迎提交问题和改进建议！

## 📄 许可证

本项目采用 MIT 许可证。

## 🔗 相关链接

- [vLLM官方文档](https://vllm.readthedocs.io/)
- [CogAgent模型介绍](https://github.com/THUDM/CogVLM)
- [OpenAI API兼容性文档](https://platform.openai.com/docs/api-reference)

---

**注意**: 请确保你的vLLM服务器已正确配置CogAgent模型，并且服务器地址可访问。如有问题，请查看vLLM服务器日志获取更多信息。