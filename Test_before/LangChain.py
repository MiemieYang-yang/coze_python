import os

from openai import OpenAI

# 配置通义前文的OpenAI兼容客户端
DASHSCOPE_API_KEY = os.getenv("ALI_API_KEY")
client = OpenAI(api_key=DASHSCOPE_API_KEY, base_url="https://dashscope.aliyuncs.com/compatible-mode/v1")

# 封装一个LLM类，便于复用
class TongyiLLM:
    def __init__(self, model_name="qwen-plus", temperature=0.7):
        self.model_name = model_name    # 模型名称
        self.temperature = temperature  # 控制输出随机，0-1之间
        self.client = client    # 使用已配置的客户端
        self.chat_history = []  # 用于存储对话历史

    def generate(self, prompt):
        """单轮对话生成"""
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages = [{"role": "user" , "content": prompt}],
            temperature=self.temperature,
            max_tokens=1024
        )
        return response.choices[0].message.content
    def chat(self, user_input):
        """多轮对话，维护对话历史"""
        # 将用户的输入添加到对话历史
        self.chat_history.append({"role": "user", "content": user_input})

        # 调用模型生成回复
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=self.chat_history,
            temperature=self.temperature,
            max_tokens=1024
        )

        # 获取并存储助手回复
        assistant_reply = response.choices[0].message.content
        self.chat_history.append({"role": "assistant", "content": assistant_reply})
        return assistant_reply

    def clear_history(self):
        self.chat_history = []
# def load_tools_test():
#     llm =

if __name__ == "__main__":
    # 创建LLM实例，可指定模型和参数
    llm = TongyiLLM(model_name="qwen-plus", temperature=0.5)
    # 单轮对话
    print("单轮对话：")
    print(llm.generate("请简单介绍下Python"))

    # 多轮对话
    print("\n多轮对话示例")
    print(llm.chat("什么是机器学习？"))
    print(llm.chat("他和人工智能有什么区别？"))
    print(llm.chat("能举一个实际应用的例子吗？"))

    # 查看对话历史
    print("\n对话历史： ")
    for msg in llm.chat_history:
        print(f"{msg['role']}:{msg['content'][:50]}...")
