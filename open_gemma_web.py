import webbrowser
import time
import requests

def check_server():
    """Kiểm tra server có đang chạy không"""
    try:
        response = requests.get("http://127.0.0.1:8080", timeout=5)
        return True
    except:
        return False

def open_web_interface():
    """Mở web interface của Gemma"""
    url = "http://127.0.0.1:8080"
    
    print("🔍 Kiểm tra server...")
    if check_server():
        print("✅ Server đang chạy!")
        print(f"🌐 Mở web interface: {url}")
        webbrowser.open(url)
    else:
        print("❌ Server chưa chạy!")
        print("\n📝 Hướng dẫn:")
        print("1. Mở Command Prompt/PowerShell mới")
        print("2. Chuyển đến thư mục: cd \"E:\\ALL COURSE DOCUMENT\\LLMOPs LAP\\llamafile-main\"")
        print("3. Chạy: .\\gemma-3-1b-it.llamafile --server --host 0.0.0.0 --port 8080")
        print("4. Đợi server khởi động (1-2 phút)")
        print("5. Chạy lại script này")

if __name__ == "__main__":
    open_web_interface()