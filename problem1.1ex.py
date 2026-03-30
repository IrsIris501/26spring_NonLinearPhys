# 补充代码，用来生成流场图帮助分析

import numpy as np
import matplotlib.pyplot as plt

r = 25
# 创建三维网格
x, y, z = np.meshgrid(np.arange(-20, 20, 5),
                      np.arange(-20, 20, 5),
                      np.arange(-20, 20, 10))

# 定义流场向量函数
# 这里使用一个简单的旋转流场作为示例
u = -10 * x + 10 * y  # x方向分量
v = -x * z + r * x - y   # y方向分量
w = x * y - 8 * z / 3 # z方向分量（较小值，使可视化更清晰）

# 创建图形
fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='3d')

# 绘制三维向量场
ax.quiver(x, y, z, u, v, w, length=2, normalize=True, color='blue', alpha=0.7)

# 设置坐标轴标签
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')

# 设置视角
ax.view_init(elev=20, azim=45)

plt.tight_layout()
plt.show()