import numpy as np
import matplotlib.pyplot as plt

class INT8Quantizer:
    """INT8 量化器演示类"""
    
    def __init__(self):
        self.scale = None
        self.zero_point = None
    
    def symmetric_quantize(self, x):
        """对称量化：零点固定为0"""
        print("=== 对称量化过程 ===")
        
        # 1. 计算量化范围
        x_max = np.max(np.abs(x))
        print(f"输入数据范围: [{np.min(x):.4f}, {np.max(x):.4f}]")
        print(f"对称范围的最大绝对值: {x_max:.4f}")
        
        # 2. 计算缩放因子 (scale)
        # INT8 范围: -128 到 127
        int8_max = 127
        self.scale = x_max / int8_max
        self.zero_point = 0  # 对称量化零点为0
        
        print(f"缩放因子 (scale): {self.scale:.6f}")
        print(f"零点 (zero_point): {self.zero_point}")
        
        # 3. 量化公式: q = round(x / scale) + zero_point
        x_quantized = np.round(x / self.scale) + self.zero_point
        
        # 4. 裁剪到INT8范围
        x_quantized = np.clip(x_quantized, -128, 127).astype(np.int8)
        
        print(f"量化后范围: [{np.min(x_quantized)}, {np.max(x_quantized)}]")
        
        return x_quantized
    
    def asymmetric_quantize(self, x):
        """非对称量化：零点可调"""
        print("\n=== 非对称量化过程 ===")
        
        # 1. 计算输入范围
        x_min, x_max = np.min(x), np.max(x)
        print(f"输入数据范围: [{x_min:.4f}, {x_max:.4f}]")
        
        # 2. 计算缩放因子和零点
        # INT8 范围: -128 到 127 (256个值)
        qmin, qmax = -128, 127
        
        # 缩放因子
        self.scale = (x_max - x_min) / (qmax - qmin)
        
        # 零点计算
        zero_point_real = qmin - x_min / self.scale
        self.zero_point = int(np.round(zero_point_real))
        self.zero_point = np.clip(self.zero_point, qmin, qmax)
        
        print(f"缩放因子 (scale): {self.scale:.6f}")
        print(f"零点 (zero_point): {self.zero_point}")
        
        # 3. 量化
        x_quantized = np.round(x / self.scale) + self.zero_point
        x_quantized = np.clip(x_quantized, qmin, qmax).astype(np.int8)
        
        print(f"量化后范围: [{np.min(x_quantized)}, {np.max(x_quantized)}]")
        
        return x_quantized
    
    def dequantize(self, x_quantized):
        """反量化过程"""
        print("\n=== 反量化过程 ===")
        print(f"反量化公式: x_dequant = (x_quantized - zero_point) * scale")
        print(f"使用参数: scale={self.scale:.6f}, zero_point={self.zero_point}")
        
        # 反量化公式: x = (q - zero_point) * scale
        x_dequantized = (x_quantized.astype(np.float32) - self.zero_point) * self.scale
        
        return x_dequantized
    
    def calculate_error(self, original, dequantized):
        """计算量化误差"""
        mae = np.mean(np.abs(original - dequantized))
        mse = np.mean((original - dequantized) ** 2)
        max_error = np.max(np.abs(original - dequantized))
        
        print(f"\n=== 量化误差分析 ===")
        print(f"平均绝对误差 (MAE): {mae:.6f}")
        print(f"均方误差 (MSE): {mse:.6f}")
        print(f"最大误差: {max_error:.6f}")
        
        return mae, mse, max_error

def demonstrate_quantization():
    """演示量化过程"""
    
    # 生成测试数据
    np.random.seed(42)
    
    # 示例1: 正态分布数据
    print("=" * 60)
    print("演示1: 正态分布数据的量化")
    print("=" * 60)
    
    x1 = np.random.normal(0, 1, 1000).astype(np.float32)
    
    quantizer = INT8Quantizer()
    
    # 对称量化
    x1_sym_quant = quantizer.symmetric_quantize(x1)
    x1_sym_dequant = quantizer.dequantize(x1_sym_quant)
    quantizer.calculate_error(x1, x1_sym_dequant)
    
    # 非对称量化
    x1_asym_quant = quantizer.asymmetric_quantize(x1)
    x1_asym_dequant = quantizer.dequantize(x1_asym_quant)
    quantizer.calculate_error(x1, x1_asym_dequant)
    
    # 示例2: 偏斜数据
    print("\n" + "=" * 60)
    print("演示2: 偏斜数据的量化 (范围: [0.1, 5.0])")
    print("=" * 60)
    
    x2 = np.random.uniform(0.1, 5.0, 1000).astype(np.float32)
    
    quantizer2 = INT8Quantizer()
    
    # 对称量化
    x2_sym_quant = quantizer2.symmetric_quantize(x2)
    x2_sym_dequant = quantizer2.dequantize(x2_sym_quant)
    quantizer2.calculate_error(x2, x2_sym_dequant)
    
    # 非对称量化
    x2_asym_quant = quantizer2.asymmetric_quantize(x2)
    x2_asym_dequant = quantizer2.dequantize(x2_asym_quant)
    quantizer2.calculate_error(x2, x2_asym_dequant)
    
    return x1, x1_sym_dequant, x1_asym_dequant, x2, x2_sym_dequant, x2_asym_dequant

def visualize_quantization():
    """可视化量化效果"""
    print("\n" + "=" * 60)
    print("生成量化效果可视化图表...")
    print("=" * 60)
    
    # 生成简单的测试数据用于可视化
    x = np.linspace(-2, 2, 100)
    
    # 对称量化
    quantizer = INT8Quantizer()
    x_sym_quant = quantizer.symmetric_quantize(x)
    x_sym_dequant = quantizer.dequantize(x_sym_quant)
    
    # 非对称量化
    x_asym_quant = quantizer.asymmetric_quantize(x)
    x_asym_dequant = quantizer.dequantize(x_asym_quant)
    
    # 绘图
    plt.figure(figsize=(15, 5))
    
    # 子图1: 对称量化
    plt.subplot(1, 3, 1)
    plt.plot(x, x, 'b-', label='原始数据', linewidth=2)
    plt.plot(x, x_sym_dequant, 'r--', label='对称量化后', linewidth=2)
    plt.xlabel('输入值')
    plt.ylabel('输出值')
    plt.title('对称量化效果')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # 子图2: 非对称量化
    plt.subplot(1, 3, 2)
    plt.plot(x, x, 'b-', label='原始数据', linewidth=2)
    plt.plot(x, x_asym_dequant, 'g--', label='非对称量化后', linewidth=2)
    plt.xlabel('输入值')
    plt.ylabel('输出值')
    plt.title('非对称量化效果')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # 子图3: 误差对比
    plt.subplot(1, 3, 3)
    sym_error = np.abs(x - x_sym_dequant)
    asym_error = np.abs(x - x_asym_dequant)
    plt.plot(x, sym_error, 'r-', label='对称量化误差', linewidth=2)
    plt.plot(x, asym_error, 'g-', label='非对称量化误差', linewidth=2)
    plt.xlabel('输入值')
    plt.ylabel('绝对误差')
    plt.title('量化误差对比')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('/workspace/quantization_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("图表已保存为: quantization_comparison.png")

def show_step_by_step_example():
    """逐步展示量化计算过程"""
    print("\n" + "=" * 60)
    print("逐步计算示例")
    print("=" * 60)
    
    # 简单的示例数据
    x = np.array([1.2, -0.8, 2.5, -1.1, 0.0], dtype=np.float32)
    print(f"原始数据: {x}")
    
    print("\n--- 对称量化步骤 ---")
    print("步骤1: 计算最大绝对值")
    x_max = np.max(np.abs(x))
    print(f"max(|x|) = {x_max}")
    
    print("\nstepper2: 计算缩放因子")
    scale = x_max / 127
    print(f"scale = {x_max} / 127 = {scale:.6f}")
    
    print("\n步骤3: 量化")
    print("量化公式: q = round(x / scale)")
    for i, val in enumerate(x):
        q_val = round(val / scale)
        print(f"x[{i}] = {val:5.1f} -> q = round({val:5.1f} / {scale:.6f}) = {q_val:4d}")
    
    x_quantized = np.round(x / scale).astype(np.int8)
    print(f"量化结果: {x_quantized}")
    
    print("\n步骤4: 反量化")
    print("反量化公式: x_dequant = q * scale")
    x_dequantized = x_quantized.astype(np.float32) * scale
    for i, (q_val, dequant_val) in enumerate(zip(x_quantized, x_dequantized)):
        print(f"q[{i}] = {q_val:4d} -> x_dequant = {q_val:4d} * {scale:.6f} = {dequant_val:7.4f}")
    
    print(f"反量化结果: {x_dequantized}")
    print(f"量化误差: {np.abs(x - x_dequantized)}")

if __name__ == "__main__":
    print("INT8 量化和反量化演示程序")
    print("=" * 60)
    
    # 1. 逐步示例
    show_step_by_step_example()
    
    # 2. 完整演示
    demonstrate_quantization()
    
    # 3. 可视化
    try:
        visualize_quantization()
    except ImportError:
        print("注意: matplotlib 未安装，跳过可视化部分")
        print("如需可视化，请运行: pip install matplotlib")