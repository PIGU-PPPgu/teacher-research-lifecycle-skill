#!/usr/bin/env python3
"""
Tavily Search for teacher-research-proposal skill
Usage: python tavily-search.py "查询词" [--lang zh|en] [--max 5]
"""
import sys
import json
import urllib.request
import urllib.error
import argparse

TAVILY_API_KEY = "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"
TAVILY_URL = "https://api.tavily.com/search"

def search(query: str, max_results: int = 5, depth: str = "advanced") -> dict:
    payload = json.dumps({
        "api_key": TAVILY_API_KEY,
        "query": query,
        "max_results": max_results,
        "search_depth": depth,
        "include_answer": True,
        "include_raw_content": False,
    }).encode("utf-8")

    req = urllib.request.Request(
        TAVILY_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"error": f"HTTP {e.code}: {e.read().decode()}"}
    except Exception as e:
        return {"error": str(e)}

def format_results(data: dict, query: str) -> str:
    if "error" in data:
        return f"[检索失败] {data['error']}"

    lines = [f"## 检索：{query}\n"]

    if data.get("answer"):
        lines.append(f"**综合摘要：** {data['answer']}\n")

    results = data.get("results", [])
    if not results:
        return f"[无结果] 查询：{query}"

    for i, r in enumerate(results, 1):
        title = r.get("title", "无标题")
        url = r.get("url", "")
        content = r.get("content", "")[:200].replace("\n", " ")
        lines.append(f"{i}. **{title}**")
        lines.append(f"   来源：{url}")
        lines.append(f"   摘要：{content}...")
        lines.append("")

    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("query", help="搜索查询词")
    parser.add_argument("--max", type=int, default=5, help="最大结果数")
    parser.add_argument("--depth", choices=["basic", "advanced"], default="advanced")
    args = parser.parse_args()

    data = search(args.query, args.max, args.depth)
    print(format_results(data, args.query))

if __name__ == "__main__":
    main()
