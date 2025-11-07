# Llamafile Setup Guide

This guide provides step-by-step instructions for running Gemma model locally using Llamafile on Windows and Linux.

## Table of Contents
- [English Version](#english-version)
- [Vietnamese Version](#phiên-bản-tiếng-việt)

---

# English Version

## Overview

This project uses the **Gemma 3-1B-IT** model - a text-based language model for general conversation, text generation, and coding assistance.

## Prerequisites

### Windows
- Windows 10 or later
- Python 3.8 or higher
- At least 4GB RAM (8GB recommended)
- 2GB free disk space

### Linux
- Ubuntu 20.04 or later (or equivalent)
- Python 3.8 or higher
- At least 4GB RAM (8GB recommended)
- 2GB free disk space

## Installation Steps

### Step 1: Download Model

Download the Gemma model file from HuggingFace:

**Option 1: Direct Download**
```bash
# Using wget (Linux/Mac)
wget https://huggingface.co/Mozilla/gemma-3-1b-it-llamafile/resolve/main/gemma-3-1b-it.llamafile

# Using curl (Linux/Mac/Windows)
curl -L -o gemma-3-1b-it.llamafile https://huggingface.co/Mozilla/gemma-3-1b-it-llamafile/resolve/main/gemma-3-1b-it.llamafile
```

**Option 2: Manual Download**
- Visit: https://huggingface.co/Mozilla/gemma-3-1b-it-llamafile
- Download `gemma-3-1b-it.llamafile` (1.3GB)
- Place it in your project directory

Note: The model file is NOT included in this repository due to GitHub's 100MB file size limit.

### Step 2: Setup Python Environment

#### Windows

```cmd
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

If you encounter PowerShell execution policy error:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Step 3: Make File Executable (Linux Only)

```bash
chmod +x gemma-3-1b-it.llamafile
```

Note: Windows does not require this step.

## Running the Model

### Option 1: Using Batch File (Windows)

1. Double-click `start_gemma.bat`
2. Wait 1-2 minutes for the server to start
3. Run `python open_gemma_web.py` to open web interface
4. Access at: http://127.0.0.1:8080

### Option 2: Manual Command Line

#### Windows

```cmd
.\gemma-3-1b-it.llamafile --server --host 0.0.0.0 --port 8080
```

#### Linux

```bash
./gemma-3-1b-it.llamafile --server --host 0.0.0.0 --port 8080
```

## Testing the Setup

### Test Connection

```bash
python simple_test.py
```

### Interactive Chat

```bash
python test_gemma.py
```

## Using the API

### Python Example

```python
from openai import OpenAI

# Connect to Gemma
client = OpenAI(
    base_url="http://127.0.0.1:8080/v1",
    api_key="sk-no-key-required"
)

# Send a message
completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "Hello!"}
    ]
)

print(completion.choices[0].message.content)
```

## Expected Results

### Gemma Server (Port 8080)

When successfully started, you will see:
- Server listening on http://0.0.0.0:8080
- Web interface accessible at http://127.0.0.1:8080
- Chat interface with text input
- Response time: 1-3 seconds per message
- Suitable for: General conversation, coding help, text generation

### Web Interface Features

The web interface provides:
- Clean chat interface
- Message history
- Real-time responses
- API endpoint documentation
- Model information
- System prompt customization

## Troubleshooting

### Server Won't Start

**Windows:**
- Check if port is already in use
- Run as Administrator if needed
- Disable antivirus temporarily

**Linux:**
- Ensure file has execute permissions
- Check if port is available: `netstat -tuln | grep 8080`
- Try different port if needed

### Out of Memory

- Close other applications
- Reduce context length in API calls
- Restart the server

### Slow Performance

- Ensure no other heavy processes are running
- Check CPU/RAM usage
- Close unnecessary browser tabs
- Consider using GPU-accelerated version if available

## File Structure

```
.
├── gemma-3-1b-it.llamafile          # Gemma model file
├── requirements.txt                  # Python dependencies
├── start_gemma.bat                   # Windows batch file for Gemma
├── open_gemma_web.py                 # Open Gemma web interface
├── simple_test.py                    # Test Gemma connection
├── test_gemma.py                     # Interactive Gemma chat
└── README.md                         # This file
```

## Model Specifications

| Feature | Gemma 3-1B-IT |
|---------|---------------|
| Size | 1.3GB |
| Capabilities | Text generation, conversation, coding |
| Speed | Fast (1-3 seconds per response) |
| RAM Usage | 2-3GB |
| Startup Time | 1-2 minutes |
| Context Window | 8K tokens |
| Best For | Chat, coding assistance, text generation |

## Additional Resources

- Llamafile Documentation: https://github.com/Mozilla-Ocho/llamafile
- OpenAI API Reference: https://platform.openai.com/docs/api-reference
- Model Cards: Check respective model repositories for capabilities

---

# Phiên Bản Tiếng Việt

## Tổng Quan

Dự án này sử dụng mô hình **Gemma 3-1B-IT** - một mô hình ngôn ngữ văn bản cho hội thoại chung, tạo văn bản và hỗ trợ lập trình.

## Yêu Cầu Hệ Thống

### Windows
- Windows 10 trở lên
- Python 3.8 trở lên
- Tối thiểu 4GB RAM (khuyến nghị 8GB)
- 2GB dung lượng trống

### Linux
- Ubuntu 20.04 trở lên (hoặc tương đương)
- Python 3.8 trở lên
- Tối thiểu 4GB RAM (khuyến nghị 8GB)
- 2GB dung lượng trống

## Các Bước Cài Đặt

### Bước 1: Tải Model

Tải file model Gemma từ HuggingFace:

**Phương án 1: Tải trực tiếp**
```bash
# Dùng wget (Linux/Mac)
wget https://huggingface.co/Mozilla/gemma-3-1b-it-llamafile/resolve/main/gemma-3-1b-it.llamafile

# Dùng curl (Linux/Mac/Windows)
curl -L -o gemma-3-1b-it.llamafile https://huggingface.co/Mozilla/gemma-3-1b-it-llamafile/resolve/main/gemma-3-1b-it.llamafile
```

**Phương án 2: Tải thủ công**
- Truy cập: https://huggingface.co/Mozilla/gemma-3-1b-it-llamafile
- Tải `gemma-3-1b-it.llamafile` (1.3GB)
- Đặt file vào thư mục dự án

Lưu ý: File model KHÔNG được bao gồm trong repository này do giới hạn 100MB của GitHub.

### Bước 2: Thiết Lập Môi Trường Python

#### Windows

```cmd
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Nếu gặp lỗi PowerShell execution policy:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Bước 3: Cấp Quyền Thực Thi (Chỉ Linux)

```bash
chmod +x gemma-3-1b-it.llamafile
```

Lưu ý: Windows không cần bước này.

## Chạy Model

### Phương Án 1: Sử Dụng File Batch (Windows)

1. Double-click vào `start_gemma.bat`
2. Đợi 1-2 phút để server khởi động
3. Chạy `python open_gemma_web.py` để mở giao diện web
4. Truy cập tại: http://127.0.0.1:8080

### Phương Án 2: Dòng Lệnh Thủ Công

#### Windows

```cmd
.\gemma-3-1b-it.llamafile --server --host 0.0.0.0 --port 8080
```

#### Linux

```bash
./gemma-3-1b-it.llamafile --server --host 0.0.0.0 --port 8080
```

## Kiểm Tra Cài Đặt

### Kiểm Tra Kết Nối

```bash
python simple_test.py
```

### Chat Tương Tác

```bash
python test_gemma.py
```

## Sử Dụng API

### Ví Dụ Python

```python
from openai import OpenAI

# Kết nối với Gemma
client = OpenAI(
    base_url="http://127.0.0.1:8080/v1",
    api_key="sk-no-key-required"
)

# Gửi tin nhắn
completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "Xin chào!"}
    ]
)

print(completion.choices[0].message.content)
```

## Kết Quả Mong Đợi

### Gemma Server (Cổng 8080)

Khi khởi động thành công, bạn sẽ thấy:
- Server lắng nghe tại http://0.0.0.0:8080
- Giao diện web truy cập tại http://127.0.0.1:8080
- Giao diện chat với ô nhập văn bản
- Thời gian phản hồi: 1-3 giây mỗi tin nhắn
- Phù hợp cho: Hội thoại chung, hỗ trợ lập trình, tạo văn bản

### Tính Năng Giao Diện Web

Giao diện web cung cấp:
- Giao diện chat gọn gàng
- Lịch sử tin nhắn
- Phản hồi thời gian thực
- Tài liệu API endpoint
- Thông tin model
- Tùy chỉnh system prompt

## Xử Lý Sự Cố

### Server Không Khởi Động

**Windows:**
- Kiểm tra xem cổng đã được sử dụng chưa
- Chạy với quyền Administrator nếu cần
- Tạm thời tắt antivirus

**Linux:**
- Đảm bảo file có quyền thực thi
- Kiểm tra cổng có sẵn: `netstat -tuln | grep 8080`
- Thử cổng khác nếu cần

### Hết Bộ Nhớ

- Đóng các ứng dụng khác
- Giảm độ dài ngữ cảnh trong API calls
- Khởi động lại server

### Hiệu Suất Chậm

- Đảm bảo không có tiến trình nặng khác đang chạy
- Kiểm tra CPU/RAM usage
- Đóng các tab trình duyệt không cần thiết
- Cân nhắc sử dụng phiên bản GPU nếu có

## Cấu Trúc File

```
.
├── gemma-3-1b-it.llamafile          # File model Gemma
├── requirements.txt                  # Thư viện Python
├── start_gemma.bat                   # File batch Windows cho Gemma
├── open_gemma_web.py                 # Mở giao diện web Gemma
├── simple_test.py                    # Kiểm tra kết nối Gemma
├── test_gemma.py                     # Chat tương tác Gemma
└── README.md                         # File này
```

## Thông Số Kỹ Thuật Model

| Tính Năng | Gemma 3-1B-IT |
|-----------|---------------|
| Kích thước | 1.3GB |
| Khả năng | Tạo văn bản, hội thoại, lập trình |
| Tốc độ | Nhanh (1-3 giây mỗi phản hồi) |
| Sử dụng RAM | 2-3GB |
| Thời gian khởi động | 1-2 phút |
| Context Window | 8K tokens |
| Tốt nhất cho | Chat, hỗ trợ lập trình, tạo văn bản |



## Tài Nguyên Bổ Sung

- Tài liệu Llamafile: https://github.com/Mozilla-Ocho/llamafile
- Tham khảo OpenAI API: https://platform.openai.com/docs/api-reference
- Model Cards: Kiểm tra repository của từng model để biết khả năng

---

## License

This project uses models and tools from various sources. Please refer to individual model licenses for usage terms.

## Support

For issues and questions:
- Check the Troubleshooting section
- Review Llamafile documentation
- Open an issue in the project repository