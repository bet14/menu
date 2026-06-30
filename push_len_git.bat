@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo === Chuan bi day code len GitHub ===

if not exist ".git" (
    echo Khoi tao git repository moi...
    git init
    git branch -M main
)

git remote get-url origin >nul 2>nul
if errorlevel 1 (
    echo Them remote origin...
    git remote add origin git@github.com:bet14/menu.git
) else (
    echo Remote origin da co san, bo qua.
)

git add .

set "commit_msg=Cap nhat thuc don"
set /p commit_msg=Nhap noi dung commit (Enter de dung mac dinh "Cap nhat thuc don"):

git commit -m "%commit_msg%"

git push -u origin main
if errorlevel 1 (
    echo.
    echo Push khong thanh cong. Neu repo tren GitHub da co commit san ^(vi du README tu dong tao^),
    echo hay chay: git pull origin main --allow-unrelated-histories
    echo roi chay lai file nay.
) else (
    echo.
    echo Da day code len git@github.com:bet14/menu.git thanh cong.
)

pause
