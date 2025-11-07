@echo off
echo 🚀 Starting LLaVA Vision Server...
echo.
echo 📸 LLaVA can process both text and images!
echo Server will be available at: http://127.0.0.1:8081
echo Press Ctrl+C to stop the server
echo.
.\llava-v1.5-7b-q4.llamafile.exe --server --host 0.0.0.0 --port 8081
pause