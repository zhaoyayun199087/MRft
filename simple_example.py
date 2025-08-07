#!/usr/bin/env python3
"""
CogAgent 简单使用示例
这是一个最基础的示例，展示如何与vLLM部署的CogAgent模型进行交互
"""

from vllm_cogagent_client import VLLMCogAgentClient
from pathlib import Path


def main():
    """简单使用示例"""
    print("🤖 CogAgent 简单使用示例")
    print("=" * 40)
    
    # 1. 创建客户端（请根据你的实际情况修改地址和模型名）
    client = VLLMCogAgentClient(
        base_url="http://localhost:8000",  # 你的vLLM服务器地址
        model_name="cogagent"              # 你的模型名称
    )
    
    # 2. 检查连接
    print("🔍 检查服务器连接...")
    if not client.check_health():
        print("❌ 无法连接到vLLM服务器")
        print("请检查：")
        print("- vLLM服务是否正在运行")
        print("- 服务器地址是否正确")
        print("- 防火墙设置")
        return
    
    print("✅ 连接成功！")
    
    # 3. 文本对话示例
    print("\n💬 文本对话示例:")
    print("-" * 30)
    
    try:
        response = client.simple_chat("你好！请简单介绍一下你自己。")
        print(f"模型回复: {response}")
    except Exception as e:
        print(f"❌ 文本对话失败: {e}")
    
    # 4. 图片分析示例（如果有图片的话）
    print("\n🖼️  图片分析示例:")
    print("-" * 30)
    
    # 检查是否有示例图片
    test_images = ["example.jpg", "test.png", "sample.jpeg"]
    image_found = None
    
    for img in test_images:
        if Path(img).exists():
            image_found = img
            break
    
    if image_found:
        try:
            result = client.analyze_image(
                image_found, 
                "请简单描述这张图片的内容。"
            )
            print(f"图片: {image_found}")
            print(f"分析结果: {result}")
        except Exception as e:
            print(f"❌ 图片分析失败: {e}")
    else:
        print("📝 没有找到测试图片文件")
        print("如需测试图片分析功能，请将图片文件放在脚本同目录下，")
        print("支持的文件名: example.jpg, test.png, sample.jpeg")
    
    # 5. 使用不同参数的示例
    print("\n⚙️  参数调节示例:")
    print("-" * 30)
    
    try:
        # 低温度 - 更确定性的回答
        response_low = client.simple_chat(
            "用一句话总结人工智能的核心概念。", 
            temperature=0.1,
            max_tokens=100
        )
        print(f"低温度 (0.1): {response_low}")
        
        # 高温度 - 更有创意的回答
        response_high = client.simple_chat(
            "用一句话总结人工智能的核心概念。", 
            temperature=0.9,
            max_tokens=100
        )
        print(f"高温度 (0.9): {response_high}")
        
    except Exception as e:
        print(f"❌ 参数测试失败: {e}")
    
    print("\n🎉 示例运行完成！")
    print("\n📖 更多使用方法请参考:")
    print("- COGAGENT_README.md - 详细文档")
    print("- cogagent_examples.py - 完整示例集")
    print("- vllm_cogagent_client.py - 客户端源码")


if __name__ == "__main__":
    main()