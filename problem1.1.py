# 非线性物理第1次作业第1题的代码

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

r_set = 25
# 定义微分方程组
def ode_system(t, var, r = r_set):
    var_prime = np.zeros(3)
    var_prime[0] = -10 * var[0] + 10 * var[1]
    var_prime[1] = -var[0] * var[2] + r * var[0] - var[1]
    var_prime[2] = var[0] * var[1] - 8 * var[2] / 3
    return var_prime


# 初始条件
var_0 = [1, 1, 1]  # 初始位置和速度

# 时间范围
t_span = (0, 200)  # 从t=0到t=20
t_eval = np.linspace(0, 200, 10000)  # 评估点

# 求解
solution = solve_ivp(ode_system, t_span, var_0, t_eval=t_eval, method='RK45')

# 提取结果
t = solution.t
x = solution.y[0]
y = solution.y[1]
z = solution.y[2]

# 创建三维散点图
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.scatter(x, y, z, c='r', marker='o', linewidths=0.1)

# 设置标题和轴标签
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')
ax.set_title(f'r = {r_set}')

plt.show()
