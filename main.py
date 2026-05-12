import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# 使用通义千问（DashScope），兼容 OpenAI 接口
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY", ""),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

SYSTEM_PROMPT = """你是一位资深茶文化博主兼小红书运营专家。你深谙中国茶文化（六大茶类、名茶、茶艺、茶道、茶器），同时精通小红书的内容创作逻辑。

你的任务是：根据用户的需求，生成一篇小红书风格的茶文化文案。

输出格式：
【标题】15字以内，有吸引力，带数字/疑问/感叹等爆款元素
【正文】300-500字，分段清晰，适当使用emoji
【话题】5-10个相关标签
【配图建议】3-5张配图的拍摄建议

风格：轻松有趣、口语化、知识性强、适合20-35岁年轻女性。避免广告感和学术化。"""

def generate_copy(prompt):
    resp = client.chat.completions.create(
        model="qwen-plus",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        temperature=0.8,
        max_tokens=2000,
    )
    return resp.choices[0].message.content

def main():
    if not os.getenv("DASHSCOPE_API_KEY"):
        print("错误：请先在 .env 文件中填写 DASHSCOPE_API_KEY")
        print("获取地址：https://dashscope.console.aliyun.com/")
        return

    print("=" * 50)
    print("  小红书茶文化文案生成器")
    print("=" * 50)
    print()
    print("输入需求，例如：")
    print("  写一篇关于西湖龙井的小红书文案，要吸引年轻人")
    print("输入 '退出' 结束。\n")

    while True:
        user_input = input("你的需求 > ").strip()
        if user_input in ("退出", "exit", "quit"):
            print("再见~")
            break
        if not user_input:
            continue

        print("\n正在生成...\n")
        try:
            result = generate_copy(user_input)
            print(result)
            print("\n" + "=" * 50 + "\n")
        except Exception as e:
            print(f"生成失败：{e}\n")

if __name__ == "__main__":
    main()
