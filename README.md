# 股票新闻分析系统

基于 DeepSeek 大模型的 A 股新闻分析工具，自动爬取东方财富新闻并进行 AI 分析。

## 功能

- 从东方财富自动爬取指定股票的新闻资讯
- 调用 DeepSeek 进行情感分析（利好/利空/中性）
- 提取关键信息摘要
- 生成短期和中期投资建议
- 结果保存为 JSON 文件

## 环境要求

- Python 3.8+
- pip

## 安装

```bash
# 1. 克隆仓库
git clone https://github.com/yxyusage/stock-news-analyzer.git
cd stock-news-analyzer

# 2. 安装依赖
pip install akshare openai

# 3. 配置 API Key
cp .env.example .env
# 编辑 .env 文件，填入你的 DeepSeek API Key
# 申请地址: https://platform.deepseek.com/api_keys
```

或者在终端直接设置环境变量：

```bash
# Windows PowerShell
$env:DEEPSEEK_API_KEY="sk-your-api-key-here"

# macOS / Linux
export DEEPSEEK_API_KEY="sk-your-api-key-here"
```

## 使用

```bash
python main.py
```

### 修改目标股票

编辑 `main.py` 中的配置：

```python
STOCK_CODE = "600519"   # 股票代码
STOCK_NAME = "贵州茅台"   # 股票名称
```

## 项目结构

```
├── main.py              # 主入口，配置和流程调度
├── spider.py            # 东方财富新闻爬虫模块
├── analyzer.py          # DeepSeek 分析模块
├── .env.example         # 环境变量模板
├── .gitignore
└── README.md
```

## 输出示例

```
=== 股票新闻分析系统 ===
目标股票: 贵州茅台(600519)
分析模型: DeepSeek

==================================================
  情感分析
==================================================
  方向: 📈 利好
  置信度: 85%
  理由: 茅台宣布飞天提价，直接提升盈利预期

==================================================
  关键信息
==================================================
  1. 贵州茅台宣布上调飞天茅台零售价至1639元/瓶
  2. 提价消息公布后股价盘中大涨超5%
  ...

==================================================
  投资建议
==================================================
  短期(1-2周): 持有或逢低加仓，警惕获利回吐
  中期(1-3月): 继续看好，提价增厚利润
  风险提示: 宏观经济下行影响高端消费、批价回落超预期

📁 完整结果已保存至: analysis_600519_20260722_130959.json
```

## 免责声明

本工具仅供学习和研究使用，不构成任何投资建议。股市有风险，投资需谨慎。
