# -*- coding: utf-8 -*-
import os
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain_openai import OpenAI  # 新的 OpenAI 导入
from langchain.agents import create_react_agent, AgentExecutor  # 新的代理创建工具
from langchain import hub  # 用于获取提示词模板
def get_serpapi_results(query):
    params = {
        "q": query,
        "hl": "en", # 语言设置（英文）
        "gl": "us",  # 国家设置（美国）
        "num": 10   # 返回结果数量
    }


# def use_serpapi():
#     os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
#     os.environ['SERPAPI_API_KEY'] = 'd53342c700aedfcf95db69b9d412e41f21b36a4b8e7d4605881e29490740bc47'
#
#     llm = OpenAI(temperature=0, max_tokens=2048)
#
#     # 加载 serpapi 工具
#     tools = load_tools(["serpapi"])
#     # 如果搜索完想再计算一下可以这么写
#     # tools = load_tools(['serpapi','llm-math'],llm=llm)
#
#     # 如果搜索完想再让他再用python的print做点简单的计算，可以这样写
#     agent = initialize_agent(tools,llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True)
#
#     agent.run("What's the date today? What great events have taken place today in history")

def use_serpapi():
    # 配置密钥（确保已正确设置）
    os.environ["OPENAI_API_KEY"] = "你的OpenAI密钥"
    os.environ["SERPAPI_API_KEY"] = "你的SerpAPI密钥"

    # 初始化LLM
    llm = OpenAI(temperature=0, max_tokens=2048)

    # 加载serpapi工具
    tools = load_tools(["serpapi"])

    # 加载默认的ReAct提示词模板
    prompt = hub.pull("hwchase17/react")

    # 创建代理
    agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)

    # 创建代理执行器
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

    # 执行查询（用invoke替代run）
    agent_executor.invoke({
        "input": "What's the date today? What great events have taken place today in history"
    })

def test_env_vars():
    # 检查OpenAI API密钥
    openai_key = os.getenv("OPENAI_API_KEY")
    print(f"OPENAI_API_KEY 是否存在: {bool(openai_key)}")  # 输出True表示存在
    if openai_key:
        print(f"密钥前5位: {openai_key[:5]}")  # 只打印前5位，避免泄露完整密钥
if __name__ == '__main__':
    use_serpapi()