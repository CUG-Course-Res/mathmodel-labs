# 数学建模第二次上机作业

三道题分别为装货优化、车间比赛安排和旅行商问题。报告包含建模分析、符号、公式、算法伪代码、实际终端截图及完整代码附录。

## 阅读与复现

- [原始题目](docs/assignment/数学建模第二次上机题目.docx) 与 [建模笔记](docs/solution_notes.md)：各题的假设、公式和求解结果。
- [报告 PDF](docs/latex/main.pdf) 与 [LaTeX 主稿](docs/latex/main.tex)：仓库内的报告可直接阅读。主稿从 [src/](src/) 引用程序。
- [运行记录](results/logs/) 与 [终端截图](results/screenshots/)：保留实际运行证据；`results/figures/` 中的示意图可另行生成。

## 本地提交文件

- `submission/数学建模第二次上机报告.pdf`：重新编译生成的报告。
- `submission/project-02_提交材料.zip`：PDF、源程序、报告主稿、题目、运行记录和复现脚本，以及本地已有的结果示意图。

打包时优先使用上述短文件名；如果只有一份以“数学建模第二次上机报告_”开头的旧版 PDF，脚本会将它按短名写入 ZIP，不会修改原 PDF。旧文件名中的编号与封面不一致，以封面为准。如需保留历史提交包，请在独立副本里重新打包，避免覆盖原 ZIP。

## 运行程序

需要 Python 3.10 或更高版本。在项目根目录执行：

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt

python3 src/solve_problem1.py
python3 src/check_global_limit.py
python3 src/solve_problem2.py
python3 src/solve_problem3.py
```

第一题两种限制口径的最大装载厚度分别为 2040.0 cm 和 2039.4 cm；第二题最高得分为 309.8；第三题最短回路为 77。第二题计算期间可能暂时没有输出，请等待完成。

完整约束校验与旅行商穷举复核：

```bash
python3 src/verify_results.py
```

该校验会重新求解并检查 362880 条固定起点的旅行商路线，可能需要较长时间。需要中止前台程序时按 `Control+C`。

## 报告源文件

`docs/latex/main.tex` 直接引用 `src/` 中的程序生成代码附录，不再维护重复代码副本。请保留两个目录的相对位置。

编译需要 XeLaTeX、latexmk、ctex、algorithm2e 等 TeX 依赖，以及 Songti SC、Heiti SC、Times New Roman、Arial、Menlo 字体。当前版式使用 macOS 字体；其他系统需安装相应字体或修改字体配置。

```bash
bash scripts/build_report.sh
```

该命令在临时目录编译并更新 `submission/` 中的 PDF，不会把编译缓存写进项目目录，也不会自动运行求解程序。完成编辑或重新编译后，使用下列命令更新提交包：

```bash
python3 scripts/package_submission.py
```

可选：`python3 scripts/make_materials.py` 会重新求解并更新 `results/figures/` 下的结果示意图，不会替换报告中的实际运行截图。

## Git 管理

本项目由上一级的 `mathmodel-labs` 仓库统一管理。Git 保留题目、源码、建模笔记、报告主稿及图片、报告 PDF、真实截图和运行日志。`submission/`、`results/figures/`、虚拟环境和编译缓存不随仓库分发。重新编译只写入 `submission/`，不会替换 `docs/latex/main.pdf`。
