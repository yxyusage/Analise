"""
东方财富新闻爬虫模块
通过 akshare 库获取指定股票的新闻资讯
"""
import akshare as ak


def fetch_stock_news(stock_code: str, pages: int = 2, page_size: int = 10) -> list[dict]:
    """
    从东方财富获取股票相关新闻

    Args:
        stock_code: 股票代码，如 '600519'
        pages: 保留参数，akshare 一次返回最多100条
        page_size: 保留参数

    Returns:
        新闻列表，每条包含 title, summary, date, url, source
    """
    try:
        # akshare 东方财富个股新闻，最多返回 100 条
        df = ak.stock_news_em(symbol=stock_code)
    except Exception as e:
        print(f"  akshare 获取新闻失败: {e}")
        return []

    if df is None or df.empty:
        print("  未获取到新闻数据")
        return []

    all_news = []
    for _, row in df.iterrows():
        news = {
            "title": str(row.get("新闻标题", "")),
            "summary": str(row.get("新闻内容", "")),
            "date": str(row.get("发布时间", "")),
            "url": str(row.get("新闻链接", "")),
            "source": str(row.get("文章来源", "东方财富")),
        }
        all_news.append(news)

    print(f"  共获取 {len(all_news)} 条新闻")
    return all_news


if __name__ == "__main__":
    # 快速测试
    news = fetch_stock_news("600519")
    print(f"\n共获取 {len(news)} 条新闻")
    for n in news[:5]:
        print(f"  [{n['date']}] {n['title'][:50]}")