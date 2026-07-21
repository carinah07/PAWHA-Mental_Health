@echo off
start /min "Django" C:\Users\Hp\AppData\Local\Python\pythoncore-3.14-64\python.exe C:\Users\Hp\Desktop\Mental_health-2-main\backend\manage.py runserver 0.0.0.0:8000
timeout /t 5 /nobreak > nul
start /min "Vite" C:\Program Files\nodejs\node.exe C:\Users\Hp\Desktop\Mental_health-2-main\frontend\node_modules\vite\bin\vite.js --port 5173 --host
echo.
echo Backend: http://127.0.0.1:8000
echo Frontend: http://localhost:5173
echo.
pause