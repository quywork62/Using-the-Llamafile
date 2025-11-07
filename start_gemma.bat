@echo off
echo 🚀 Starting Gemma Server...
echo.
echo Server will be available at: http://127.0.0.1:8080
echo Press Ctrl+C to stop the server
echo.
.\gemma-3-1b-it.llamafile --server --host 0.0.0.0 --port 8080
pause