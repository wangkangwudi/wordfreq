# wordfreq

`wordfreq` 是一个纯 Python 标准库实现的命令行文本统计工具。它读取一个文本文件（或标准输入），输出字符数、单词数、唯一词数、非空行数等基础统计信息，并列出出现频率最高的若干个单词。

## 核心功能

- 统计字符数（含/不含空白）、单词数、唯一词数、非空行数；
- 按词频降序输出 Top N 单词，频次相同时按字母序排列，结果确定；
- 支持读取文本文件或从标准输入读取；
- 不依赖任何第三方包，仅使用 Python 标准库。

## 技术栈

- 语言：Python 3（兼容 3.10 及以上）
- 运行依赖：无第三方依赖（标准库 `argparse`、`collections`、`re`、`sys`、`typing`）
- 测试框架：标准库 `unittest`
- 许可证：MIT License

## 目录结构

```
wordfreq/
├── wordfreq/
│   ├── __init__.py    # 包元信息与版本号
│   ├── stats.py        # 分词、计数、汇总与 Top N 排序
│   └── cli.py         # 命令行参数解析与报告输出
├── tests/
│   └── test_stats.py  # 单元测试
├── .github/
│   └── workflows/
│       └── ci.yml     # GitHub Actions 持续集成
├── sample.txt         # 示例文本
├── requirements.txt   # 依赖说明（无第三方依赖）
├── CONTRIBUTING.md    # 贡献指南
└── LICENSE            # MIT 许可证
```

## 安装

无需安装第三方依赖。克隆仓库后，在项目根目录下即可直接运行：

```bash
git clone <repository-url>
cd wordfreq
```

要求本地已安装 Python 3.10 或更高版本。

## 运行方式

统计指定文本文件，并显示词频前 10 的单词：

```bash
python -m wordfreq.cli sample.txt
```

指定显示词频前 5 的单词：

```bash
python -m wordfreq.cli sample.txt -n 5
```

从标准输入读取文本：

```bash
echo "hello world hello" | python -m wordfreq.cli
```

## 运行测试

在项目根目录执行全部单元测试：

```bash
python -m unittest discover -s tests -v
```

## 使用示例

对 `sample.txt` 运行 `python -m wordfreq.cli sample.txt -n 5`，程序会先输出文本汇总，再列出词频最高的 5 个单词及出现次数。

## 许可证

本项目基于 [MIT License](LICENSE) 开源，详见 `LICENSE` 文件。
