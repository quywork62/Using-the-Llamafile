# Llamafile
# Now time to connect to the local large language model
from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:8080/v1",  # "http://<Your api-server IP>:port"
    api_key="sk-no-key-required"
)

def chat_with_gemma(message):
    try:
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",  # Tên model có thể khác, nhưng API sẽ dùng model đã load
            messages=[
                {"role": "user", "content": message}
            ]
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Lỗi: {e}"

if __name__ == "__main__":
    print("🤖 Gemma AI Chat - Nhấn Ctrl+C để thoát")
    print("Đảm bảo server đã chạy: ./gemma-3-1b-it.llamafile --server --host 0.0.0.0 --port 8080")
    print("-" * 50)
    
    while True:
        try:
            user_input = input("\n👤 Bạn: ")
            if user_input.lower() in ['quit', 'exit', 'thoát']:
                break
                
            print("🤖 Gemma: ", end="")
            response = chat_with_gemma(user_input)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\nTạm biệt! 👋")
            break