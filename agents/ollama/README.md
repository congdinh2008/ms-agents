# Ollama Chat Agent with Microsoft Agent Framework

Một AI Chat Agent tối ưu sử dụng **Microsoft Agent Framework** với **Ollama models** chạy trên local.

## 🌟 Tính năng

- ✅ **Chat thông minh** bằng tiếng Việt với Ollama Qwen3 model
- ✅ **Function Tools** - Agent có thể sử dụng các công cụ:
  - Lấy thời gian hiện tại theo múi giờ
  - Tính toán biểu thức toán học
- ✅ **Streaming Responses** - Nhận phản hồi theo thời gian thực
- ✅ **Thread Management** - Duy trì ngữ cảnh trong cuộc trò chuyện
- ✅ **DevUI Integration** - Tích hợp với Agent Framework DevUI

## 📋 Yêu cầu

- Python 3.11+
- Ollama đang chạy trên local (port 11434)
- Qwen3:30b model được cài đặt trong Ollama

## 🚀 Cài đặt

### 1. Cài đặt Ollama và Model

```bash
# Cài đặt Ollama (nếu chưa có)
# macOS: brew install ollama
# Linux: curl -fsSL https://ollama.com/install.sh | sh

# Khởi động Ollama service
ollama serve

# Pull Qwen3 model (trong terminal khác)
ollama pull qwen3:30b
```

### 2. Cài đặt Python Dependencies

```bash
# Cài đặt agent framework
pip install agent-framework agent-framework-openai

# Hoặc từ requirements.txt
pip install -r requirements.txt
```

### 3. Cấu hình Environment Variables

File `.env` đã được thiết lập với cấu hình mặc định:

```env
OLLAMA_ENDPOINT="http://localhost:11434/v1/"
OLLAMA_MODEL="qwen3:30b"
```

## 💻 Sử dụng

### Chạy trực tiếp

```bash
python agent.py
```

### Sử dụng với DevUI

```bash
# Khởi động DevUI server
devui ./agents --port 8080

# Truy cập: http://127.0.0.1:8080
```

### Sử dụng trong code

```python
from agents.ollama import agent

# Non-streaming
result = await agent.run("Xin chào!")
print(result)

# Streaming
async for chunk in agent.run_stream("Xin chào!"):
    if chunk.text:
        print(chunk.text, end="", flush=True)

# With thread (maintain context)
thread = agent.get_new_thread()
result1 = await agent.run("Tôi tên là Nam", thread=thread)
result2 = await agent.run("Tên tôi là gì?", thread=thread)  # Agent nhớ context
```

## 🛠️ Function Tools

Agent được trang bị 2 function tools:

### 1. get_current_time
Lấy thời gian hiện tại theo múi giờ.

**Ví dụ:**
```
User: Mấy giờ rồi ở Việt Nam?
Agent: [Sử dụng get_current_time("Asia/Ho_Chi_Minh")]
```

### 2. calculate
Tính toán biểu thức toán học an toàn.

**Ví dụ:**
```
User: Tính 15 * 24 + 100
Agent: [Sử dụng calculate("15 * 24 + 100")]
```

## 📚 Ví dụ sử dụng

### 1. Non-streaming Response
```python
async def example():
    result = await agent.run("Hãy tính cho tôi 15 * 24 + 100 là bao nhiêu?")
    print(result)
```

### 2. Streaming Response
```python
async def example():
    query = "Giờ hiện tại ở múi giờ Asia/Ho_Chi_Minh là mấy giờ?"
    async for chunk in agent.run_stream(query):
        if chunk.text:
            print(chunk.text, end="", flush=True)
```

### 3. Conversation with Context
```python
async def example():
    thread = agent.get_new_thread()
    
    result1 = await agent.run("Xin chào! Bạn là ai?", thread=thread)
    print(result1)
    
    result2 = await agent.run("Bạn có thể làm gì cho tôi?", thread=thread)
    print(result2)  # Agent nhớ cuộc hội thoại trước
```

## ⚙️ Cấu hình Agent

Agent được cấu hình với các best practices:

```python
agent = chat_client.create_agent(
    name="Qwen3 Vietnamese Assistant",
    instructions="Clear instructions about capabilities...",
    tools=[get_current_time, calculate],
    temperature=0.7,  # Balance creativity and consistency
    top_p=0.9,        # Nucleus sampling
)
```

## 🔧 Tùy chỉnh

### Thay đổi Model

```python
# Trong .env
OLLAMA_MODEL="llama3:8b"  # hoặc model khác
```

### Thêm Function Tools

```python
def your_custom_tool(param: Annotated[str, Field(description="...")]) -> str:
    """Your tool description."""
    # Your implementation
    return result

# Add to agent
agent = chat_client.create_agent(
    tools=[get_current_time, calculate, your_custom_tool]
)
```

### Điều chỉnh Temperature

```python
agent = chat_client.create_agent(
    temperature=0.5,  # More conservative (0.0-1.0)
    top_p=0.95,       # More diverse outputs
)
```

## 📖 Tài liệu tham khảo

- [Microsoft Agent Framework Documentation](https://github.com/microsoft/agent-framework)
- [Python Samples - Getting Started](https://github.com/microsoft/agent-framework/tree/main/python/samples/getting_started/agents)
- [OpenAI Chat Client Examples](https://github.com/microsoft/agent-framework/tree/main/python/samples/getting_started/agents/openai)
- [Ollama Documentation](https://ollama.com/docs)

## 🐛 Troubleshooting

### Lỗi kết nối Ollama
```bash
# Kiểm tra Ollama đang chạy
curl http://localhost:11434/api/version

# Khởi động lại Ollama
ollama serve
```

### Model không tồn tại
```bash
# Pull model
ollama pull qwen3:30b

# Kiểm tra các model có sẵn
ollama list
```

### DevUI không tìm thấy agent
```bash
# Đảm bảo __init__.py export agent
# File: agents/ollama/__init__.py
from .agent import agent
__all__ = ["agent"]
```

## 📝 License

MIT License - See LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
