# FastAPI路由
from fastapi import FastAPI
from src.core.agent import CozeAgent, AgentConfig

# 指定了 API 的标题，会显示在 Swagger UI/docs）和 OpenAPI 文档中
app = FastAPI(title="Coze Python API")

@app.on_event("startup")
async def startup_event():
    """初始化Agent实例"""
    config = AgentConfig(
        name="PythonCoze",
        description="Python implementation of Coze Agent"
                         )
    app.state.agent = CozeAgent(config)

@app.post("/v1/agent/execute")
async def execute_agent(input_data:dict):
    """执行Agent端点"""
    agent = app.state.agent
    return await agent.execute(input_data)