# MD 课前预习实验室

沿 [100] 方向继续拉伸 NiAl 单晶，轴向拉应力会怎样变化？先预测真实曲线的后半段，再从加载条件、原子间的力和数值积分追到日志里的压力张量。最后用同一次模拟的 1,201 条加载记录和四帧构型，判断曲线能支持什么材料结论。这是《MD 与 LAMMPS 原理与实践》面向相关专业本科生的课前预习。

[进入课程](https://zhuangzk996.github.io/md-prework/) · [直接运行 Python 实验](https://zhuangzk996.github.io/md-prework/lite/lab/index.html?path=md-prework.ipynb) · [参考资料与延伸学习](https://zhuangzk996.github.io/md-prework/#resources)

## 学员使用

- **阅读和操作图形**　打开课程首页，先选一个应力趋势，再揭开完整曲线。第 2 节可以拉伸一条弹簧链，同时观察中间粒子的合力和截面张力。下载项目后，也可以双击 `index.html` 离线操作互动图。
- **在浏览器里改代码**　从在线首页点“运行 Python”，首次打开需联网加载 Python 环境。在 JupyterLab 选择 **Run → Run All Cells**。试着在第 3 节的小实验里改变积分步长，按 **Shift + Enter** 重算，对照相同物理时刻的运动状态。改动保存在自己的浏览器中，可以通过 **File → Download** 下载个人副本。
- **在自己的 Jupyter 中练习**　从首页点击“下载 Notebook”，用 JupyterLab 或 Jupyter Notebook 打开 `md-prework.ipynb`，选择本机的 Python 3 内核并运行全部单元格。互动图和练习数据都在文件里。

## 本地构建

使用 Python 3.12，在项目根目录打开终端，激活虚拟环境后执行以下命令。

```sh
python -m pip install -r requirements.txt
python render_reader.py
python build_lite.py --site _site
python -m http.server 8768 --bind 127.0.0.1 --directory _site
```

打开[本地课程首页](http://127.0.0.1:8768/)，点击“运行 Python”即可进入本地 JupyterLite。双击磁盘上的 `index.html` 时，“运行 Python”也指向本机的 8768 端口。如果只想在线做实验，可以使用本页开头的运行链接。

修改课程时，编辑 `md-prework.ipynb`，运行全部单元格并保存，再运行上面的两个构建脚本。`render_reader.py` 从 Notebook 生成阅读页，`reader-template.html` 控制阅读页样式和导航。
