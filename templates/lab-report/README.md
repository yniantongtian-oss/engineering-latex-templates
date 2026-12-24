# 实验报告模板

适合一次课程实验的短报告。它不是任何学校的官方实验报告格式。姓名、学号、仪器型号和采样点都是虚构的。

## 编译

```bash
cd templates/lab-report
make
```

需要 TeX Live 2023 或更新版本中的 XeLaTeX、latexmk、biber 和 pgfplots。Overleaf 上传整个目录后选择 XeLaTeX。

复制一份新报告：

```bash
python scripts/new_document.py --template lab-report --name rc-step
```

## 修改入口

- `config/metadata.tex`：题目、课程、姓名、学号、教师和实验日期
- `config/style.tex`：页边距、页眉和文献样式
- `main.tex`：原理、数据表和曲线
- `references.bib`：GB/T 7714—2015 文献库

## 让数据表和散点图使用同一份 CSV

`samples.csv` 中的四行是虚构示例。数据表和图里的采样点都从这个文件读取。模型列与蓝色曲线共用 `main.tex` 中的 `\stepvolts` 和 `\tauinseconds`，初值分别为 5 V 和 0.1 s。

1. 保留原始波形，另存一份取样数据。使用 UTF-8 纯文本，首行固定为 `time_s,voltage_V`，后续每行只填以秒、伏特为单位的数值，按时间递增。只导入可信的 CSV，TeX 会解析其中的内容。
2. 用新数据替换 `samples.csv`。表格保留两位小数，默认坐标范围为 0–0.5 s 和 0–5.4 V。若时间间隔更细、范围不同或样本很多，请相应修改精度、坐标范围或选取代表点。
3. 参数改变时同步修改正文、图注和不确定度说明。重新编译后核对第一行和末行，检查采样点是否落在图内。

可用 [RC 阶跃仿真](https://github.com/yniantongtian-oss/physics-circuit-simulation-resources) 生成同格式的理论值，再用 [电赛波形对比工具](https://github.com/yniantongtian-oss/ti-cup-resources) 核对残差。理论值与示例点都不能作为实测证据。
