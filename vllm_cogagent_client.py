#!/usr/bin/env python3
"""
vLLM CogAgent 多模态模型客户端
支持通过vLLM API与CogAgent模型进行文本和图片的交互
"""

import requests
import base64
import json
from typing import Optional, Union, Dict, Any
from pathlib import Path
import logging

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VLLMCogAgentClient:
    """vLLM CogAgent客户端"""
    
    def __init__(self, base_url: str = "http://localhost:8000", model_name: str = "cogagent"):
        """
        初始化客户端
        
        Args:
            base_url: vLLM服务器地址
            model_name: 模型名称
        """
        self.base_url = base_url.rstrip('/')
        self.model_name = model_name
        self.chat_completions_url = f"{self.base_url}/v1/chat/completions"
        
    def encode_image_to_base64(self, image_path: Union[str, Path]) -> str:
        """
        将图片编码为base64字符串
        
        Args:
            image_path: 图片路径
            
        Returns:
            base64编码的图片字符串
        """
        try:
            with open(image_path, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode('utf-8')
        except Exception as e:
            logger.error(f"编码图片失败: {e}")
            raise
    
    def create_image_url(self, image_path: Union[str, Path]) -> str:
        """
        创建图片的data URL
        
        Args:
            image_path: 图片路径
            
        Returns:
            data URL格式的图片
        """
        # 检测图片格式
        image_path = Path(image_path)
        mime_type = "image/jpeg"
        if image_path.suffix.lower() in ['.png']:
            mime_type = "image/png"
        elif image_path.suffix.lower() in ['.gif']:
            mime_type = "image/gif"
        elif image_path.suffix.lower() in ['.webp']:
            mime_type = "image/webp"
            
        base64_image = self.encode_image_to_base64(image_path)
        return f"data:{mime_type};base64,{base64_image}"
    
    def chat_with_image(
        self, 
        text_prompt: str, 
        image_path: Optional[Union[str, Path]] = None,
        max_tokens: int = 1024,
        temperature: float = 0.7,
        stream: bool = False
    ) -> Dict[str, Any]:
        """
        与CogAgent进行多模态对话
        
        Args:
            text_prompt: 文本提示
            image_path: 图片路径（可选）
            max_tokens: 最大输出token数
            temperature: 采样温度
            stream: 是否流式输出
            
        Returns:
            模型响应
        """
        try:
            # 构建消息
            message_content = [{"type": "text", "text": text_prompt}]
            
            # 如果有图片，添加图片内容
            if image_path:
                image_url = self.create_image_url(image_path)
                message_content.append({
                    "type": "image_url",
                    "image_url": {"url": image_url}
                })
            
            # 构建请求数据
            data = {
                "model": self.model_name,
                "messages": [
                    {
                        "role": "user",
                        "content": message_content
                    }
                ],
                "max_tokens": max_tokens,
                "temperature": temperature,
                "stream": stream
            }
            
            logger.info(f"发送请求到: {self.chat_completions_url}")
            logger.info(f"模型: {self.model_name}")
            logger.info(f"文本提示: {text_prompt}")
            if image_path:
                logger.info(f"图片路径: {image_path}")
            
            # 发送请求
            response = requests.post(
                self.chat_completions_url,
                json=data,
                headers={"Content-Type": "application/json"},
                stream=stream
            )
            
            response.raise_for_status()
            
            if stream:
                return self._handle_stream_response(response)
            else:
                return response.json()
                
        except requests.exceptions.RequestException as e:
            logger.error(f"请求失败: {e}")
            raise
        except Exception as e:
            logger.error(f"处理失败: {e}")
            raise
    
    def _handle_stream_response(self, response):
        """处理流式响应"""
        def stream_generator():
            for line in response.iter_lines():
                if line:
                    line = line.decode('utf-8')
                    if line.startswith('data: '):
                        line = line[6:]  # 移除 'data: ' 前缀
                        if line.strip() == '[DONE]':
                            break
                        try:
                            yield json.loads(line)
                        except json.JSONDecodeError:
                            continue
        return stream_generator()
    
    def simple_chat(self, text_prompt: str, **kwargs) -> str:
        """
        简单的文本对话
        
        Args:
            text_prompt: 文本提示
            **kwargs: 其他参数
            
        Returns:
            模型回复的文本
        """
        response = self.chat_with_image(text_prompt, **kwargs)
        
        if 'choices' in response and response['choices']:
            return response['choices'][0]['message']['content']
        else:
            raise ValueError("响应格式异常")
    
    def analyze_image(self, image_path: Union[str, Path], question: str = "请描述这张图片。") -> str:
        """
        分析图片内容
        
        Args:
            image_path: 图片路径
            question: 关于图片的问题
            
        Returns:
            分析结果
        """
        response = self.chat_with_image(question, image_path)
        
        if 'choices' in response and response['choices']:
            return response['choices'][0]['message']['content']
        else:
            raise ValueError("响应格式异常")
    
    def check_health(self) -> bool:
        """
        检查服务器健康状态
        
        Returns:
            服务器是否正常
        """
        try:
            health_url = f"{self.base_url}/health"
            response = requests.get(health_url, timeout=10)
            return response.status_code == 200
        except:
            return False


def main():
    """示例用法"""
    # 创建客户端实例
    client = VLLMCogAgentClient(
        base_url="http://localhost:8000",  # 替换为你的vLLM服务器地址
        model_name="cogagent"  # 替换为你的模型名称
    )
    
    # 检查服务器状态
    if not client.check_health():
        print("⚠️  警告: 无法连接到vLLM服务器，请检查服务器地址和状态")
        return
    
    print("✅ 连接到vLLM服务器成功")
    
    # 示例1: 纯文本对话
    print("\n=== 示例1: 纯文本对话 ===")
    try:
        response = client.simple_chat("你好，请介绍一下你自己。")
        print(f"模型回复: {response}")
    except Exception as e:
        print(f"文本对话失败: {e}")
    
    # 示例2: 图片分析（需要提供图片路径）
    print("\n=== 示例2: 图片分析 ===")
    image_path = "example.jpg"  # 替换为实际图片路径
    
    if Path(image_path).exists():
        try:
            response = client.analyze_image(
                image_path, 
                "请详细描述这张图片中的内容，包括物体、场景和任何文字信息。"
            )
            print(f"图片分析结果: {response}")
        except Exception as e:
            print(f"图片分析失败: {e}")
    else:
        print(f"图片文件不存在: {image_path}")
        print("请将图片文件放在脚本同目录下，或修改image_path变量")
    
    # 示例3: 流式输出
    print("\n=== 示例3: 流式输出 ===")
    try:
        stream_response = client.chat_with_image(
            "请写一首关于春天的短诗。", 
            stream=True
        )
        
        print("流式输出:")
        for chunk in stream_response:
            if 'choices' in chunk and chunk['choices']:
                delta = chunk['choices'][0].get('delta', {})
                if 'content' in delta:
                    print(delta['content'], end='', flush=True)
        print("\n")
    except Exception as e:
        print(f"流式输出失败: {e}")


if __name__ == "__main__":
    main()