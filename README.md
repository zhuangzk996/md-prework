# MD 课前预习实验室

把一块 NiAl 单晶沿一个方向拉长 12%，从原子图上能看出什么？要知道它承受了多大的拉应力，还要查哪一行数据？这是《MD 与 LAMMPS 原理与实践》的课前预习。六个互动实验从原子坐标、受力和温度讲起，经过轨迹保存与采样，最后用同一次拉伸模拟的四帧构型和日志检验你的判断。

[进入课程](https://zhuangzk996.github.io/md-prework/) · [直接运行 Python 实验](https://zhuangzk996.github.io/md-prework/lite/lab/index.html?path=md-prework.ipynb) · [参考资料与延伸学习](https://zhuangzk996.github.io/md-prework/#resources)

## 学员使用

- **阅读和操作图形**　打开课程首页即可开始。试试在轨迹实验里把保存间隔从 20 步改成 1 步，看看原子在两张照片之间是否折返过。下载或解压项目后，也可以双击 `index.html` 离线操作六幅图。
- **在浏览器里改代码**　从在线首页点“运行 Python”，首次打开需联网加载 Python 环境。在 JupyterLab 选择 **Run → Run All Cells**。第一节中，把 `atom_2` 的 x 坐标从 5.0 改成 2.0，按 **Shift + Enter**，看看距离是否从 5 Å 变成 4 Å。改动保存在自己的浏览器中，可以通过 **File → Download** 下载个人副本。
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

## 发布到 GitHub Pages

1. 将课程源文件放在仓库根目录，保留 [`.github/workflows/pages.yml`](.github/workflows/pages.yml)。
2. 在仓库 **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions**。
3. 将更新推送到 `main` 或 `master`，或在 **Actions → Publish MD prework → Run workflow** 手动运行。
4. 工作流会生成并发布 `_site/`。等 `deploy` 成功后，打开 **Settings → Pages → Visit site**，即可取得发给学员的课程首页链接。
