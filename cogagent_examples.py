#!/usr/bin/env python3
"""
CogAgent 多模态交互示例
演示各种使用场景和最佳实践
"""

from vllm_cogagent_client import VLLMCogAgentClient
from pathlib import Path
import time


class CogAgentExamples:
    """CogAgent使用示例集合"""
    
    def __init__(self, base_url: str = "http://localhost:8000", model_name: str = "cogagent"):
        """初始化示例类"""
        self.client = VLLMCogAgentClient(base_url, model_name)
        
    def example_text_chat(self):
        """示例1: 基础文本对话"""
        print("🔤 示例1: 基础文本对话")
        print("-" * 50)
        
        questions = [
            "你好，你是什么模型？",
            "请解释一下什么是人工智能？",
            "用简单的话解释量子计算的基本概念。",
            "推荐3本适合初学者的编程书籍。"
        ]
        
        for i, question in enumerate(questions, 1):
            print(f"\n问题 {i}: {question}")
            try:
                start_time = time.time()
                response = self.client.simple_chat(question, temperature=0.7)
                end_time = time.time()
                
                print(f"回答: {response}")
                print(f"⏱️  耗时: {end_time - start_time:.2f}秒")
            except Exception as e:
                print(f"❌ 错误: {e}")
    
    def example_image_analysis(self, image_path: str):
        """示例2: 图片分析"""
        print("\n🖼️  示例2: 图片分析")
        print("-" * 50)
        
        if not Path(image_path).exists():
            print(f"❌ 图片文件不存在: {image_path}")
            return
            
        analysis_tasks = [
            "请详细描述这张图片的内容。",
            "图片中有哪些物体？请列出来。",
            "分析图片的构图和色彩搭配。",
            "如果图片中有文字，请识别并提取出来。",
            "这张图片可能是在什么场景下拍摄的？"
        ]
        
        for i, task in enumerate(analysis_tasks, 1):
            print(f"\n分析任务 {i}: {task}")
            try:
                start_time = time.time()
                response = self.client.analyze_image(image_path, task)
                end_time = time.time()
                
                print(f"分析结果: {response}")
                print(f"⏱️  耗时: {end_time - start_time:.2f}秒")
            except Exception as e:
                print(f"❌ 错误: {e}")
    
    def example_ocr_tasks(self, image_path: str):
        """示例3: OCR文字识别任务"""
        print("\n📝 示例3: OCR文字识别")
        print("-" * 50)
        
        if not Path(image_path).exists():
            print(f"❌ 图片文件不存在: {image_path}")
            return
            
        ocr_prompts = [
            "请识别并提取图片中的所有文字内容。",
            "图片中的文字是什么语言？请翻译成中文。",
            "分析图片中文字的字体和排版风格。",
            "如果是表格或表单，请整理成结构化的格式。"
        ]
        
        for i, prompt in enumerate(ocr_prompts, 1):
            print(f"\nOCR任务 {i}: {prompt}")
            try:
                response = self.client.analyze_image(image_path, prompt)
                print(f"识别结果: {response}")
            except Exception as e:
                print(f"❌ 错误: {e}")
    
    def example_creative_tasks(self, image_path: str):
        """示例4: 创意任务"""
        print("\n🎨 示例4: 创意任务")
        print("-" * 50)
        
        if not Path(image_path).exists():
            print(f"❌ 图片文件不存在: {image_path}")
            return
            
        creative_prompts = [
            "基于这张图片，写一个简短的故事。",
            "如果你是一名摄影师，你会如何评价这张照片？",
            "描述看到这张图片时的情感感受。",
            "想象这张图片的前后5分钟发生了什么。",
            "如果要为这张图片配一首诗，你会写什么？"
        ]
        
        for i, prompt in enumerate(creative_prompts, 1):
            print(f"\n创意任务 {i}: {prompt}")
            try:
                response = self.client.analyze_image(image_path, prompt)
                print(f"创意回答: {response}")
            except Exception as e:
                print(f"❌ 错误: {e}")
    
    def example_stream_chat(self):
        """示例5: 流式对话"""
        print("\n🌊 示例5: 流式对话")
        print("-" * 50)
        
        prompts = [
            "请写一篇关于人工智能发展历程的短文。",
            "解释机器学习的主要算法类型。"
        ]
        
        for i, prompt in enumerate(prompts, 1):
            print(f"\n流式任务 {i}: {prompt}")
            print("流式输出:")
            print("-" * 30)
            
            try:
                stream_response = self.client.chat_with_image(
                    prompt, 
                    stream=True,
                    temperature=0.7
                )
                
                for chunk in stream_response:
                    if 'choices' in chunk and chunk['choices']:
                        delta = chunk['choices'][0].get('delta', {})
                        if 'content' in delta:
                            print(delta['content'], end='', flush=True)
                print("\n" + "-" * 30)
                
            except Exception as e:
                print(f"❌ 流式输出错误: {e}")
    
    def example_batch_processing(self, image_dir: str):
        """示例6: 批量处理图片"""
        print("\n📁 示例6: 批量处理图片")
        print("-" * 50)
        
        image_dir_path = Path(image_dir)
        if not image_dir_path.exists():
            print(f"❌ 目录不存在: {image_dir}")
            return
            
        # 支持的图片格式
        supported_formats = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}
        image_files = [
            f for f in image_dir_path.iterdir() 
            if f.suffix.lower() in supported_formats
        ]
        
        if not image_files:
            print(f"❌ 在目录 {image_dir} 中没有找到支持的图片文件")
            return
            
        print(f"找到 {len(image_files)} 张图片，开始批量处理...")
        
        for i, image_file in enumerate(image_files, 1):
            print(f"\n处理第 {i}/{len(image_files)} 张图片: {image_file.name}")
            
            try:
                # 对每张图片进行基础分析
                response = self.client.analyze_image(
                    image_file, 
                    "请简要描述这张图片的主要内容（1-2句话）。"
                )
                print(f"📋 分析结果: {response}")
                
            except Exception as e:
                print(f"❌ 处理失败: {e}")
    
    def example_temperature_comparison(self):
        """示例7: 不同温度参数对比"""
        print("\n🌡️  示例7: 温度参数对比")
        print("-" * 50)
        
        prompt = "写一个关于机器人的简短故事。"
        temperatures = [0.1, 0.5, 0.9]
        
        for temp in temperatures:
            print(f"\n🌡️  温度 {temp}:")
            print("-" * 20)
            
            try:
                response = self.client.simple_chat(
                    prompt, 
                    temperature=temp,
                    max_tokens=200
                )
                print(response)
                
            except Exception as e:
                print(f"❌ 错误: {e}")
    
    def run_all_examples(self, image_path: str = None, image_dir: str = None):
        """运行所有示例"""
        print("🚀 CogAgent 多模态交互示例集")
        print("=" * 60)
        
        # 检查服务器连接
        if not self.client.check_health():
            print("❌ 无法连接到vLLM服务器")
            print("请确保：")
            print("1. vLLM服务正在运行")
            print("2. 服务器地址正确")
            print("3. 模型已正确加载")
            return
            
        print("✅ 连接到vLLM服务器成功\n")
        
        # 运行各种示例
        self.example_text_chat()
        
        if image_path:
            self.example_image_analysis(image_path)
            self.example_ocr_tasks(image_path)
            self.example_creative_tasks(image_path)
        
        self.example_stream_chat()
        self.example_temperature_comparison()
        
        if image_dir:
            self.example_batch_processing(image_dir)
        
        print("\n🎉 所有示例运行完成！")


def main():
    """主函数"""
    # 配置参数
    BASE_URL = "http://localhost:8000"  # 修改为你的vLLM服务器地址
    MODEL_NAME = "cogagent"  # 修改为你的模型名称
    IMAGE_PATH = "example.jpg"  # 修改为你的测试图片路径
    IMAGE_DIR = "images"  # 修改为你的图片目录
    
    # 创建示例实例
    examples = CogAgentExamples(BASE_URL, MODEL_NAME)
    
    print("CogAgent 交互示例")
    print("请确保以下配置正确：")
    print(f"- vLLM服务器地址: {BASE_URL}")
    print(f"- 模型名称: {MODEL_NAME}")
    print(f"- 测试图片: {IMAGE_PATH}")
    print(f"- 图片目录: {IMAGE_DIR}")
    print()
    
    # 运行示例
    examples.run_all_examples(
        image_path=IMAGE_PATH if Path(IMAGE_PATH).exists() else None,
        image_dir=IMAGE_DIR if Path(IMAGE_DIR).exists() else None
    )


if __name__ == "__main__":
    main()