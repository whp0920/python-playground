# ============================================
# Agent 最小示例 —— 跟 /chat 的区别不是工具调用，
# 而是 AI 会"思考 → 行动"两个阶段
# ============================================

import os, httpx
from fastapi import FastAPI
from pydantic import BaseModel

key = os.getenv("DEEPSEEK_KEY")

app = FastAPI()

# ============================================
# 模拟数据库 —— 你的学习记录
# ============================================
MY_RECORDS = """
- Redis 缓存：180 分钟，理解程度：能写
- JWT 认证：120 分钟，理解程度：能解释
- Spring Boot 分层架构：60 分钟，理解程度：能写
- Lambda 表达式：还未学习
- 多线程：还未学习
"""

# ============================================
# Agent：先让 AI 分析问题 → 再从知识库里找 → 综合回答
# ============================================
async def agent_run(user_input: str):
    async with httpx.AsyncClient() as client:

        # 阶段 1：思考 —— "用户想知道什么？"
        think_res = await client.post(
            "https://api.deepseek.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {key}"},
            json={
                "model": "deepseek-chat",
                "messages": [{
                    "role": "system",
                    "content": "分析用户的问题，提取关键词。只输出关键词，用逗号分隔。"
                }, {
                    "role": "user",
                    "content": user_input
                }]
            }
        )
        think_data = think_res.json()
        print("DEBUG 思考结果:", think_data)
        if "choices" not in think_data:
            return f"思考阶段 API 错误：{think_data}"

        keywords = think_data["choices"][0]["message"]["content"]
        print(f"AI 提取的关键词: {keywords}")

        # 阶段 2：行动 —— 拿着关键词查知识库，让 AI 综合回答
        chat_res = await client.post(
            "https://api.deepseek.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {key}"},
            json={
                "model": "deepseek-chat",
                "messages": [{
                    "role": "system",
                    "content": f"你是一个学习助手。用户的学习记录如下：\n{MY_RECORDS}\n\n根据这些记录回答用户的问题。如果用户问的东西不在记录里，诚实告诉他。"
                }, {
                    "role": "user",
                    "content": user_input
                }]
            }
        )
        chat_data = chat_res.json()
        print("DEBUG 回答结果:", chat_data)
        if "choices" not in chat_data:
            return f"回答阶段 API 错误：{chat_data}"

        return chat_data["choices"][0]["message"]["content"]


class AgentRequest(BaseModel):
    message: str

@app.post("/agent")
async def agent(req: AgentRequest):
    reply = await agent_run(req.message)
    return {"reply": reply}
