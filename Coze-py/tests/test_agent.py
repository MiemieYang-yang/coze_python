import pytest

from src.core.agent import AgentConfig, CozeAgent


@pytest.fixture
def sample_agent():
    config = AgentConfig(name="TestAgent")
    return CozeAgent(config)

@pytest.mark.asyncio
async def test_agent_execution(sample_agent):
    result = await sample_agent.execute({"input":"test"})
    assert result["status"] == "success"
