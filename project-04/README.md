# 第四次上机：网络流与工程关键路径

原始题目保存在 `docs/assignment/第四次上机.docx`。两张网络图直接取自原件；第三题的作业代号和前序关系是嵌入公式对象，不能只按 Word 纯文本读取。

| 题目 | 结果 | 独立校验 |
|---|---|---|
| 最大流 | 20 | 128 个割的最小容量为 20；逐弧检查容量，逐点检查守恒 |
| 最大流最小费 | 按（容量，单位费用）得 11、55；反序得 3、49 | 枚举四条自由弧，按守恒补全其余三弧，比较全部整数可行解 |
| 关键路径 | B→G→K，51 天 | 枚举全部 12 条起终路径，并以最长前后缀校验每项 ES、LS |

## 从项目根目录运行

本次使用 Python 3.13 和 `requirements.txt` 中的 NetworkX。任选虚拟环境或 uv。请勿用 `python -O`，该模式会关闭断言校验。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
for q in 1 2 3; do python src/solve.py "$q"; done
```

已安装 uv 时也可逐题执行，如 `uv run --with-requirements requirements.txt python src/solve.py 2`。`flows` 按输入顺序列出“起点>终点:流量”；`slack` 为总时差。开工按第 0 天计。第二题不把反序解与主解混用。

## 文件与交付

- `src/solve.py`：三题求解与独立校验；附录直接引用该文件。
- `results/input.json`：两组弧表及作业表。作业记录为 `[工期, 前序代号串]`，空串表示无前序。
- `results/q1.log` 至 `q3.log`：本次标准输出；同名 PNG 是再次运行相同求解器时，连接本地交互式 shell 的 xterm.js 窗口实截，保留命令与输出。编译使用已保存截图，不重新生成证据。
- `docs/report.tex`：建模、伪代码、方案表、验证与附录；`docs/assets/` 保存校徽与原题图片。
- `submission/第四次上机报告.pdf`、`submission/第四次上机提交材料.zip`：报告与完整复现包。

需要 Bash、带中文支持的 TeX Live（XeLaTeX、latexmk、ctex、Fandol、algorithm2e、newtx、listings），打包另需 zip、unzip。

```bash
bash scripts/build.sh    # 仅编译 PDF
bash scripts/package.sh  # 编译后按固定文件清单打包并检测压缩包
```

解压后仍在含本 README 的目录执行上述命令。编译中间文件在临时目录，脚本结束时自动清理。脚本不更新既有运行记录；修改输入或求解器后，应重新核对正文、表格并采集对应的实跑记录，再制作提交包。
