from openai import OpenAI
import requests

# Test kết nối server
def test_server():
    try:
        response = requests.get("http://127.0.0.1:8080/v1/models")
        print("✅ Server đang chạy!")
        print(f"Models available: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Server chưa chạy: {e}")
        return False

# Test chat
def test_chat():
    client = OpenAI(
        base_url="http://127.0.0.1:8080/v1",
        api_key="sk-no-key-required"
    )
    
    try:
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "Xin chào! Bạn là ai?"}
            ]
        )
        print("✅ Chat thành công!")
        print(f"Phản hồi: {completion.choices[0].message.content}")
    except Exception as e:
        print(f"❌ Lỗi chat: {e}")

if __name__ == "__main__":
    print("🧪 Test Gemma API Connection")
    print("=" * 40)
    
    if test_server():
        test_chat()
    else:
        print("\n📝 Hướng dẫn:")
        print("1. Mở terminal mới")
        print("2. Chạy: .\\gemma-3-1b-it.llamafile --server --host 0.0.0.0 --port 8080")
        print("3. Đợi server khởi động (có thể mất vài phút)")
        print("4. Chạy lại script này")