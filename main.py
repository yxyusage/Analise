"""
股票新闻分析系统 - 主入口
1. 从东方财富爬取指定股票的新闻
2. 调用 DeepSeek 大模型进行分析（情感/摘要/投资建议）
3. 输出结果并保存到文件
"""
import json
import os
from datetime import datetime

from spider import fetch_stock_news
from analyzer import analyze_news

# ==================== 配置区 ====================
# DeepSeek API Key（从环境变量读取，避免泄露）
API_KEY = os.environ.get("DEEPSEEK_API_KEY", "your-api-key-here")
STOCK_CODE = "600519"
STOCK_NAME = "贵州茅台"
NEWS_PAGES = 2        # 爬取页数
NEWS_PAGE_SIZE = 10   # 每页条数
# ===============================================


def print_separator(title: str):
    """打印分隔标题"""
    print(f"\n{'=' * 50}")
    print(f"  {title}")
    print("=" * 50)


def main():
    print(f"=== 股票新闻分析系统 ===\n")
    print(f"目标股票: {STOCK_NAME}({STOCK_CODE})")
    print(f"分析模型: DeepSeek")

    # ----- 第一步：爬取新闻 -----
    print_separator("Step 1: 爬取新闻")
    print(f"正在从东方财富获取 {STOCK_NAME} 的相关新闻...")
    news = fetch_stock_news(STOCK_CODE, pages=NEWS_PAGES, page_size=NEWS_PAGE_SIZE)
    print(f"\n共获取 {len(news)} 条新闻")

    if not news:
        print("未获取到新闻，请检查网络连接或股票代码是否正确。")
        return

    # 显示新闻标题预览
    print("\n--- 新闻标题预览 ---")
    for i, n in enumerate(news[:10], 1):
        print(f"  {i}. [{n['date']}] {n['title'][:50]}{'...' if len(n['title']) > 50 else ''}")
    if len(news) > 10:
        print(f"  ... 共 {len(news)} 条")

    # ----- 第二步：AI 分析 -----
    print_separator("Step 2: DeepSeek AI 分析")
    print("正在调用 DeepSeek 进行分析，请稍候...")
    try:
        result = analyze_news(news, API_KEY, STOCK_NAME, STOCK_CODE)
    except Exception as e:
        print(f"分析失败: {e}")
        return

    # ----- 第三步：输出结果 -----
    print_separator("情感分析")
    sentiment = result["sentiment"]
    emoji = {"利好": "📈", "利空": "📉", "中性": "➡️"}.get(sentiment["direction"], "")
    print(f"  方向: {emoji} {sentiment['direction']}")
    print(f"  置信度: {sentiment['confidence']:.0%}")
    print(f"  理由: {sentiment['reason']}")

    print_separator("关键信息")
    for i, point in enumerate(result["key_points"], 1):
        print(f"  {i}. {point}")

    print_separator("投资建议")
    advice = result["advice"]
    print(f"  短期(1-2周): {advice['short_term']}")
    print(f"  中期(1-3月): {advice['mid_term']}")
    print(f"  风险提示: {advice['risk_warning']}")

    # ----- 第四步：保存结果 -----
    filename = f"analysis_{STOCK_CODE}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    output = {
        "stock_code": STOCK_CODE,
        "stock_name": STOCK_NAME,
        "analyze_time": datetime.now().isoformat(),
        "news_count": len(news),
        "news": news,
        "analysis": result,
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(f"\n📁 完整结果已保存至: {filename}")


if __name__ == "__main__":
    main()