"""
DeepSeek 大模型分析模块
对爬取的股票新闻进行情感分析、摘要提取和投资建议
"""
import json
from openai import OpenAI


def build_analysis_prompt(news_list: list[dict], stock_name: str, stock_code: str) -> str:
    """构建分析 prompt"""
    news_text = "\n\n".join([
        f"【{n['date']} | {n['source']}】{n['title']}\n{n['summary'][:300]}"
        for n in news_list
    ])

    prompt = f"""你是专业的A股分析师，请分析以下关于{stock_name}({stock_code})的新闻，以JSON格式输出分析结果。

分析要求：
1. 情感分析：判断整体舆论倾向（利好/利空/中性），给出置信度（0-1）和简要理由
2. 关键信息摘要：提炼3-5条最重要的信息点
3. 投资建议：给出短期（1-2周）和中期（1-3月）的投资建议，以及风险提示

新闻内容：
{news_text}

请严格按照以下JSON格式输出（不要包含markdown代码块标记）：
{{"sentiment":{{"direction":"利好/利空/中性","confidence":0.8,"reason":"简要理由"}},"key_points":["要点1","要点2","要点3"],"advice":{{"short_term":"短期建议","mid_term":"中期建议","risk_warning":"风险提示"}}}}"""

    return prompt


def analyze_news(news_list: list[dict], api_key: str,
                 stock_name: str = "贵州茅台", stock_code: str = "600519") -> dict:
    """
    使用 DeepSeek 分析股票新闻

    Args:
        news_list: 新闻列表
        api_key: DeepSeek API Key
        stock_name: 股票名称
        stock_code: 股票代码

    Returns:
        分析结果字典
    """
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com",
    )

    prompt = build_analysis_prompt(news_list, stock_name, stock_code)

    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {
                    "role": "system",
                    "content": "你是专业的股票分析师，擅长分析财经新闻对股价的影响。请始终以JSON格式输出分析结果，不要包含markdown代码块标记。",
                },
                {"role": "user", "content": prompt},
            ],
            response_format={"type": "json_object"},
            temperature=0.3,
            max_tokens=2000,
        )

        result_text = response.choices[0].message.content
        return json.loads(result_text)

    except json.JSONDecodeError as e:
        raise ValueError(f"DeepSeek 返回的JSON解析失败: {e}\n原始内容: {result_text}")
    except Exception as e:
        raise RuntimeError(f"DeepSeek API 调用失败: {e}")


if __name__ == "__main__":
    # 快速测试（需要有效的 API Key）
    test_news = [
        {
            "title": "贵州茅台2024年净利润同比增长15%",
            "summary": "贵州茅台发布年报，2024年实现净利润约860亿元，同比增长15%。",
            "date": "2025-03-30",
            "source": "东方财富",
        },
        {
            "title": "茅台批价企稳回升，渠道信心恢复",
            "summary": "近期茅台酒批价有所回升，经销商信心逐步恢复。",
            "date": "2025-03-29",
            "source": "证券时报",
        },
    ]
    # 设置环境变量 DEEPSEEK_API_KEY 后测试
    import os
    api_key = os.environ.get("DEEPSEEK_API_KEY", "")
    if not api_key:
        print("请先设置环境变量 DEEPSEEK_API_KEY")
    else:
        result = analyze_news(test_news, api_key)
    print(json.dumps(result, ensure_ascii=False, indent=2))